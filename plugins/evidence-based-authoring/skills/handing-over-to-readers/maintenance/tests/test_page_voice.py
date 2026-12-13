"""The voice of a built page on real audio: a part's button starts the voice at that part's start from a server that
ignores byte ranges, from one that serves them and from a file, also while another part is spoken; a press before the
audio is ready waits for it; and an audio that cannot be played is said in words on the pressed button.

Each class builds the example page with cues at a tenth of their times, so a part lasts about two seconds, writes a
silent audio of that length, serves both from a server of its own on 127.0.0.1, adds the scripted reader
fixtures/page/voice.js with the name of the scenario it plays, and runs the page once in headless Chrome in real
time, where audio advances. The page reports what the reader saw by a request to that server; each test checks one
thing of it. Without a Chrome binary the tests are skipped with the reason.
"""
import contextlib
import importlib.util
import io
import json
import os
import queue
import re
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import MappingProxyType, ModuleType
from typing import Any, NamedTuple, TypeVar, final
from unittest import mock
from urllib.parse import unquote, urlsplit

try:
    from typing import override
except ImportError:  # Python before 3.12 has no marker in the standard library: there it marks and checks nothing
    Method = TypeVar("Method")

    def override(method: Method, /) -> Method:
        return method

SKILL = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).resolve().parent / "fixtures/page"
EXAMPLE_BODY = SKILL / "assets/page-body-example.html"


def load(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


cp = load("check_page", SKILL / "scripts/check_page.py")
bp = load("build_page", SKILL / "scripts/build_page.py")
silence = load("page_silence", FIXTURES / "silence.py")
markup = load("page_voice_markup", FIXTURES / "voice_markup.py")
CHROME = cp.find_browser(None, os.environ)

SHORTENING = 10    # the fixture cues are spoken this many times as fast
CUES = tuple(MappingProxyType({**cue, "start": cue["start"] / SHORTENING, "end": cue["end"] / SHORTENING})
             for cue in json.loads((FIXTURES / "cues.json").read_text(encoding="utf-8")))
BEFORE = 0.05      # seconds before a sentence's start at which the page lands a jump to it
SECOND_PART, THIRD_PART, FOURTH_PART = 2.25, 4.245, 6.45    # the starts of sentences 2.1, 3.1 and 4.1
SENTENCE_3_6 = 5.7
NEAR = 0.1         # seconds between a position the page set and the one read at the play event that follows
AUDIO_NAME = "story.wav"
RANGE = re.compile(r"bytes=(\d*)-(\d*)")
REPORT_WAIT = 60   # seconds a class waits for its page's report
TYPES = MappingProxyType({".html": "text/html; charset=utf-8", ".wav": "audio/wav"})


def setUpModule():
    """Every run of a script in this module, in process or as a child, journals into a temporary directory, never the user's own."""
    feedback = tempfile.TemporaryDirectory(prefix="handover-feedback-")
    unittest.addModuleCleanup(feedback.cleanup)
    environment = mock.patch.dict(os.environ, {"HANDOVER_FEEDBACK_DIR": feedback.name})
    environment.start()
    unittest.addModuleCleanup(environment.stop)


def build(work: Path, site: Path, voice: str) -> Path:
    """The standalone page of the example body with the shortened cues and the audio address `voice`, built as
    `site`/page.html with an empty configuration, so the strings are the defaults."""
    (work / "config").mkdir()
    (work / "cues.json").write_text(json.dumps([dict(cue) for cue in CUES]), encoding="utf-8")
    page = site / "page.html"
    err = io.StringIO()
    with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
        code = bp.main(["--body", str(EXAMPLE_BODY), "--out", str(page), "--standalone", "--cues", str(work / "cues.json"), "--voice", voice],
                       {"XDG_CONFIG_HOME": str(work / "config"), "HOME": str(work)})
    if code != 0:
        raise AssertionError(f"build_page exit {code}: {err.getvalue()}")
    return page


class PageHandler(BaseHTTPRequestHandler):
    """Answers a request as its PageServer says. A file's bytes go out in one write: a browser that has heard enough of
    an answer closes the connection, which ends that answer and nothing else."""

    def do_GET(self):
        server, asked = self.server, urlsplit(self.path)
        if asked.path == "/seen":
            server.reports.put(json.loads(unquote(asked.query)))
            self.answer(204, b"")
            return
        name = asked.path.lstrip("/")
        server.requests.append((name, self.headers.get("Range")))
        file = server.folder / name
        if "/" in name or not file.is_file():
            self.answer(404, b"")
            return
        content = file.read_bytes()
        if file.suffix == ".wav" and server.delay:
            time.sleep(server.delay)
        span = RANGE.fullmatch(self.headers.get("Range") or "") if server.ranges else None
        if span is None:
            self.answer(200, content, file.suffix)
            return
        first, last = span.groups()
        if first:
            start, end = int(first), min(int(last), len(content) - 1) if last else len(content) - 1
        else:
            start, end = max(0, len(content) - int(last or 0)), len(content) - 1
        if start > end:
            self.answer(416, b"", headers={"Content-Range": f"bytes */{len(content)}"})
            return
        self.answer(206, content[start:end + 1], file.suffix, {"Content-Range": f"bytes {start}-{end}/{len(content)}"})

    def answer(self, status: int, content: bytes, suffix: str = "", headers: dict[str, str] | None = None) -> None:
        self.send_response(status)
        if suffix:
            self.send_header("Content-Type", TYPES[suffix])
        if self.server.ranges:
            self.send_header("Accept-Ranges", "bytes")
        if self.server.readable:
            self.send_header("Access-Control-Allow-Origin", "*")
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        try:
            self.wfile.write(content)
        except (BrokenPipeError, ConnectionResetError):
            pass  # the browser closed the connection on an answer it had heard enough of

    @override
    def log_message(self, format, *args):
        """The requests are kept in the server's list; nothing is printed."""


@final
class PageServer(ThreadingHTTPServer):
    """Serves the files of `folder` on a free port of 127.0.0.1 from a thread of its own until close().
    ranges True: a Range header is answered with 206 and Content-Range; False: with 200 and the whole file.
    delay: seconds an audio answer is held. readable True: every answer lets a page of another origin read it
    (Access-Control-Allow-Origin); False: none does.
    requests holds the (file name, Range header or None) of every file request in the order of arrival; reports
    receives the JSON of each request to /seen?<json>."""

    def __init__(self, folder: Path, *, ranges: bool, delay: float = 0, readable: bool = False):
        super().__init__(("127.0.0.1", 0), PageHandler)
        self.folder, self.ranges, self.delay, self.readable = folder, ranges, delay, readable
        self.requests: list[tuple[str, str | None]] = []
        self.reports: queue.Queue[dict[str, Any]] = queue.Queue()
        self.address = f"http://127.0.0.1:{self.server_address[1]}"
        self.thread = threading.Thread(target=self.serve_forever, daemon=True)
        self.thread.start()

    def close(self) -> None:
        self.shutdown()
        self.server_close()
        self.thread.join()


class Store(NamedTuple):
    """How a second server on another port holds the audio of a page. ranges: its answer to a Range header, as
    PageServer's; readable: whether it lets the page, which is of another origin, read the file."""
    ranges: bool
    readable: bool


@unittest.skipIf(CHROME is None, "no browser: set $CHROME or install Google Chrome, google-chrome, chromium or chromium-browser")
class Listener(unittest.TestCase):
    """Builds the example page, serves it as RANGES says, runs the SCENARIO of voice.js on it once in real time and keeps
    what the reader saw in `seen` and the audio requests of the page's server in `audio_requests`.
    RANGES True: the server answers a Range header with 206; False: with 200 and the whole file; None: the page is
    opened by its file address and the server takes its report alone.
    DELAY: seconds the page's server holds an audio answer. AUDIO False: the address of the audio has no file.
    STORE None: the audio stands beside the page; a Store: a second server on another port holds it as the Store says.
    PRELOAD: the value the page's audio element carries in place of its preload="metadata"; "none" stands for a browser
    that puts the load off until the reader acts."""
    RANGES: bool | None = True
    DELAY = 0.0
    AUDIO = True
    STORE: Store | None = None
    PRELOAD = "metadata"
    SCENARIO = ""

    @classmethod
    @override
    def setUpClass(cls):
        work = tempfile.TemporaryDirectory(prefix="page-voice-", ignore_cleanup_errors=True)
        cls.addClassCleanup(work.cleanup)
        folder = Path(work.name)
        site = folder / "site"
        site.mkdir()
        server = PageServer(site, ranges=bool(cls.RANGES), delay=cls.DELAY)
        cls.addClassCleanup(server.close)
        page = build(folder, site, cls.place_audio(folder, site))
        cls.add_reader(page, f"{server.address}/seen")
        address = page.as_uri() if cls.RANGES is None else f"{server.address}/{page.name}"
        cls.seen = cls.listen(address, folder / "profile", server)
        cls.audio_requests = [asked for name, asked in server.requests if name == AUDIO_NAME]
        cls.strings = bp.STRINGS

    @classmethod
    def place_audio(cls, folder: Path, site: Path) -> str:
        """Writes the silent audio where the class has it; returns the address the page is built with."""
        if cls.STORE is None:
            if cls.AUDIO:
                silence.write_silence(site / AUDIO_NAME, silence.length_of(CUES))
            return AUDIO_NAME
        shelf = folder / "store"
        shelf.mkdir()
        silence.write_silence(shelf / AUDIO_NAME, silence.length_of(CUES))
        store = PageServer(shelf, ranges=cls.STORE.ranges, readable=cls.STORE.readable)
        cls.addClassCleanup(store.close)
        return f"{store.address}/{AUDIO_NAME}"

    @classmethod
    def add_reader(cls, page: Path, report: str) -> None:
        """Gives the page's audio element the PRELOAD of the class and adds voice.js with the scenario and the address
        the reader reports to."""
        text = markup.with_preload(page.read_text(encoding="utf-8"), cls.PRELOAD)
        harness = (FIXTURES / "voice.js").read_text(encoding="utf-8")
        names = f"window.voiceScenario = {json.dumps(cls.SCENARIO)}; window.voiceReport = {json.dumps(report)};"
        reader = f"<script>{names}</script>\n<script>{markup.SEEN_SCRIPT}</script>\n<script>{harness}</script>\n</body>"
        page.write_text(text.replace("</body>", reader), encoding="utf-8")

    @classmethod
    def listen(cls, address: str, profile: Path, server: PageServer) -> dict[str, Any]:
        """The report of the page at `address`, run in Chrome until it reports or REPORT_WAIT seconds have passed."""
        chrome = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check", "--mute-audio",
                                   "--autoplay-policy=no-user-gesture-required", f"--user-data-dir={profile}", "--window-size=1000,1400",
                                   address], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            return server.reports.get(timeout=REPORT_WAIT)
        except queue.Empty:
            raise AssertionError(f"the page sent no report within {REPORT_WAIT} s; Chrome exit status {chrome.poll()}; "
                                 f"the server saw {server.requests}") from None
        finally:
            chrome.terminate()
            try:
                chrome.wait(timeout=10)
            except subprocess.TimeoutExpired:
                chrome.kill()
                chrome.wait()

    @override
    def setUp(self):
        self.assertNotIn("error", self.seen, self.seen.get("error"))

    button = staticmethod(markup.button)

    def assert_started_at(self, expected: float, key: str) -> None:
        """The start of the voice the reader kept under `key` happened, and within NEAR seconds of `expected`."""
        self.assertIsNotNone(self.seen[key], f"{key}: the voice did not start")
        self.assertAlmostEqual(expected, self.seen[key], delta=NEAR)


class ByPart(Listener):
    """The scenario byPart: the button of part 2, the stop at its end, Space, a comment on sentence 3.6, part 2 again."""
    SCENARIO = "byPart"

    def test_a_later_parts_button_starts_the_voice_just_before_that_parts_first_sentence(self):
        self.assert_started_at(SECOND_PART - BEFORE, "timeAtStart")
        self.assertTrue(SECOND_PART - BEFORE < self.seen["timeWhileSpeaking"] < THIRD_PART, self.seen["timeWhileSpeaking"])
        self.assertEqual(self.button(self.strings["pause"], playing=True), self.seen["secondWhileSpeaking"])

    def test_the_voice_stops_at_the_end_of_its_part_and_space_speaks_the_next_one(self):
        self.assertTrue(self.seen["pausedAtEnd"])
        self.assertAlmostEqual(THIRD_PART - BEFORE, self.seen["timeAtEnd"], places=3)
        self.assertEqual(self.button(self.strings["playNext"], marked_next=True), self.seen["thirdAfterEnd"])
        self.assert_started_at(THIRD_PART - BEFORE, "timeAfterSpace")
        self.assertTrue(THIRD_PART < self.seen["timeWhileThird"] < FOURTH_PART, self.seen["timeWhileThird"])
        self.assertEqual(self.button(self.strings["pause"], playing=True), self.seen["thirdWhileSpeaking"])

    def test_after_a_comment_the_voice_goes_on_from_the_start_of_the_interrupted_sentence(self):
        self.assertTrue(self.seen["pausedForNote"])
        self.assert_started_at(SENTENCE_3_6 - BEFORE, "timeAfterNote")

    def test_another_parts_button_moves_the_voice_to_its_part(self):
        self.assertTrue(self.seen["pausedBySpace"])
        self.assert_started_at(SECOND_PART - BEFORE, "timeAfterOther")
        self.assertTrue(SECOND_PART - BEFORE < self.seen["timeWhileOther"] < THIRD_PART, self.seen["timeWhileOther"])
        self.assertEqual((self.button(self.strings["pause"], playing=True), self.button(self.strings["playPart"])),
                         (self.seen["secondAfterOther"], self.seen["thirdAfterOther"]))


class FromAServerThatIgnoresRanges(ByPart):
    RANGES = False

    def test_the_page_plays_a_copy_it_requested_whole(self):
        self.assertEqual("blob", self.seen["sourceScheme"])
        self.assertEqual(1, self.audio_requests.count(None), self.audio_requests)


class FromAServerThatServesRanges(ByPart):
    RANGES = True

    def test_the_page_plays_from_its_address_and_requests_nothing_whole(self):
        self.assertEqual("http", self.seen["sourceScheme"])
        self.assertGreater(len(self.audio_requests), 0)
        self.assertEqual(0, self.audio_requests.count(None), self.audio_requests)


class FromAFile(ByPart):
    RANGES = None

    def test_the_page_plays_from_the_file(self):
        self.assertEqual("file", self.seen["sourceScheme"])


class AnotherPartsButtonWhileTheVoiceSpeaks(Listener):
    """The scenario whileSpeaking: part 3 is spoken and the reader presses part 2; then part 2 is spoken and he
    presses part 4. A voice that speaks starts nothing anew at such a press, so the page sets its part in the press."""
    SCENARIO = "whileSpeaking"

    def test_an_earlier_parts_button_moves_the_voice_and_the_words_to_its_part(self):
        self.assertTrue(self.seen["speakingBeforeEarlier"])
        self.assertAlmostEqual(SECOND_PART - BEFORE, self.seen["timeAfterEarlier"], delta=NEAR)
        self.assertTrue(SECOND_PART - BEFORE < self.seen["timeWhileEarlier"] < THIRD_PART, self.seen["timeWhileEarlier"])
        self.assertEqual((self.button(self.strings["pause"], playing=True), self.button(self.strings["playPart"])),
                         (self.seen["secondAfterEarlier"], self.seen["thirdAfterEarlier"]))

    def test_the_voice_then_stops_at_the_end_of_the_part_it_was_moved_to(self):
        self.assertTrue(self.seen["pausedAtEnd"])
        self.assertAlmostEqual(THIRD_PART - BEFORE, self.seen["timeAtEnd"], places=3)
        self.assertEqual(self.button(self.strings["playNext"], marked_next=True), self.seen["thirdAtEnd"])

    def test_a_later_parts_button_keeps_the_voice_speaking_in_its_part(self):
        self.assertTrue(self.seen["speakingBeforeLater"])
        self.assertAlmostEqual(FOURTH_PART - BEFORE, self.seen["timeAfterLater"], delta=NEAR)
        self.assertFalse(self.seen["pausedWhileLater"])
        self.assertGreater(self.seen["timeWhileLater"], FOURTH_PART - BEFORE)
        self.assertEqual((self.button(self.strings["pause"], playing=True), self.button(self.strings["playPart"])),
                         (self.seen["fourthAfterLater"], self.seen["secondAfterLater"]))


class APressBeforeTheAudioIsRead(Listener):
    """The server ignores ranges and holds each audio answer for half a second; the reader presses at once."""
    RANGES = False
    DELAY = 0.5
    SCENARIO = "early"

    def test_the_pressed_button_says_that_the_voice_is_loading_and_nothing_plays(self):
        self.assertEqual((self.button(self.strings["voiceLoading"]), True, 0),
                         (self.seen["secondAtPress"], self.seen["pausedAtPress"], self.seen["startsAtPress"]))

    def test_the_part_starts_at_its_start_once_the_copy_is_ready(self):
        self.assert_started_at(SECOND_PART - BEFORE, "timeAtStart")
        self.assertEqual(("blob", self.button(self.strings["pause"], playing=True)),
                         (self.seen["sourceScheme"], self.seen["secondWhileSpeaking"]))


class ABrowserThatPutsTheLoadOff(Listener):
    """The audio element carries preload="none", so it holds nothing and loads nothing until the reader presses."""
    PRELOAD = "none"
    SCENARIO = "early"

    def test_the_press_starts_the_load_and_then_the_part_from_its_address(self):
        self.assertEqual({"readyState": 0, "loading": False}, self.seen["heldBeforePress"])
        self.assertEqual(self.button(self.strings["voiceLoading"]), self.seen["secondAtPress"])
        self.assert_started_at(SECOND_PART - BEFORE, "timeAtStart")
        self.assertEqual("http", self.seen["sourceScheme"])


class Refused(Listener):
    SCENARIO = "refused"

    def test_the_pressed_button_says_that_the_voice_cannot_be_played_and_nothing_starts(self):
        self.assertEqual((self.button(self.strings["voiceFailed"]), True, 0),
                         (self.seen["secondAfterPress"], self.seen["pausedAfterPress"], self.seen["startsAfterPress"]))

    def test_the_refusal_leaves_no_error_for_the_browser_to_report(self):
        self.assertEqual([], self.seen["unhandled"])


class AnAudioTheServerDoesNotHave(Refused):
    AUDIO = False

    def test_every_other_button_still_offers_its_part(self):
        self.assertEqual([self.button(self.strings["playPart"])] * 3, self.seen["othersAfterPress"])


class AnAudioOnAnotherOriginThatMayNotBeRead(Refused):
    """The audio stands on a second server that ignores ranges: the element plays it and cannot move it, and the browser
    refuses the page the whole file."""
    STORE = Store(ranges=False, readable=False)


class AnAudioOnAnotherOriginThatMayBeRead(Listener):
    """The same store, which now lets the page read the file: the one difference from the class above."""
    STORE = Store(ranges=False, readable=True)
    SCENARIO = "early"

    def test_the_part_starts_at_its_start_from_the_copy_the_store_let_the_page_read(self):
        self.assert_started_at(SECOND_PART - BEFORE, "timeAtStart")
        self.assertEqual(("blob", self.button(self.strings["pause"], playing=True)),
                         (self.seen["sourceScheme"], self.seen["secondWhileSpeaking"]))


class AnAudioOnAnotherOriginThatServesRanges(Listener):
    """The audio stands on a second server that answers byte ranges and lets no page of another origin read the file: the
    element moves it there, and the page asks for no copy."""
    STORE = Store(ranges=True, readable=False)
    SCENARIO = "early"

    def test_the_part_starts_at_its_start_from_the_address_of_the_audio(self):
        self.assert_started_at(SECOND_PART - BEFORE, "timeAtStart")
        self.assertEqual(("http", self.button(self.strings["pause"], playing=True)),
                         (self.seen["sourceScheme"], self.seen["secondWhileSpeaking"]))


class AnAudioOnAnotherOriginThatServesRangesToAPageFromAFile(AnAudioOnAnotherOriginThatServesRanges):
    RANGES = None


class AnAudioOnAnotherOriginThatServesRangesToAPageFromAServerThatIgnoresRanges(AnAudioOnAnotherOriginThatServesRanges):
    RANGES = False


class AnAudioOnAnotherOriginThatMayBeReadByAPageFromAFile(AnAudioOnAnotherOriginThatMayBeRead):
    RANGES = None


class AnAudioOnAnotherOriginThatMayBeReadByAPageFromAServerThatIgnoresRanges(AnAudioOnAnotherOriginThatMayBeRead):
    RANGES = False


class AnAudioOnAnotherOriginThatMayNotBeReadByAPageFromAFile(AnAudioOnAnotherOriginThatMayNotBeRead):
    RANGES = None


class AnAudioOnAnotherOriginThatMayNotBeReadByAPageFromAServerThatIgnoresRanges(AnAudioOnAnotherOriginThatMayNotBeRead):
    RANGES = False


class AnAudioAServerThatIgnoresRangesDoesNotHave(AnAudioTheServerDoesNotHave):
    RANGES = False


class AnAudioMissingBesideAPageFromAFile(AnAudioTheServerDoesNotHave):
    RANGES = None


class ADefectInTheCopyStep(Listener):
    """The server ignores ranges, and the scripted reader plants an error in the step that assigns the copy: an error
    the page does not expect of its whole-file request."""
    RANGES = False
    SCENARIO = "defect"

    def test_the_pressed_button_says_that_the_voice_cannot_be_played(self):
        self.assertEqual(self.button(self.strings["voiceFailed"]), self.seen["secondAfterPress"])

    def test_the_browser_gets_the_error_to_report(self):
        self.assertEqual(["planted in the copy step"], self.seen["unhandled"])


class AnAskedPartWhileTheReaderWrites(Listener):
    """The server holds the audio answer for half a second; the reader presses at once and puts the cursor into a field."""
    DELAY = 0.5
    SCENARIO = "writing"

    def test_the_asked_part_does_not_start_while_the_cursor_stands_in_a_field(self):
        self.assertEqual(self.button(self.strings["voiceLoading"]), self.seen["secondAtPress"])
        self.assertEqual((self.button(self.strings["playPart"]), True, 0),
                         (self.seen["secondWhenReady"], self.seen["pausedWhenReady"], self.seen["startsWhenReady"]))

    def test_the_next_press_starts_the_part(self):
        self.assert_started_at(SECOND_PART - BEFORE, "timeAfterNextPress")
        self.assertEqual(self.button(self.strings["pause"], playing=True), self.seen["secondWhileSpeaking"])


del Listener, ByPart, Refused  # the bases run no page of their own

if __name__ == "__main__":
    unittest.main()
