"""Dictation on a built page: the page asks its own server for /transcribe once, adds a microphone button under every
field for the reader's words only where the server answers as references/page.md § Dictation says, sends a recording
as a WAV, and puts the recognized text into the field at the caret.

Each class builds the example page with voice, its cues at a tenth of their times, serves it, a silent audio and a
stand-in for /transcribe from a server of its own on 127.0.0.1, adds the scripted reader fixtures/page/dictation.js with
the name of the scenario it plays, and runs the page once in headless Chrome in real time, with Chrome's fake microphone
allowed and every host name but the one the class names left unresolved. The page reports what the reader saw by a
POST to that server, which also keeps every recording it was sent; each test checks one thing of either. Without a
Chrome binary the tests are skipped with the reason.
"""
import contextlib
import importlib.util
import io
import json
import os
import queue
import struct
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import wave
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import MappingProxyType, ModuleType
from typing import Any, NamedTuple, TypeVar, final
from unittest import mock
from urllib.parse import parse_qs, urlsplit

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
CHROME = cp.find_browser(None, os.environ)

SHORTENING = 10    # the fixture cues are spoken this many times as fast
CUES = tuple(MappingProxyType({**cue, "start": cue["start"] / SHORTENING, "end": cue["end"] / SHORTENING})
             for cue in json.loads((FIXTURES / "cues.json").read_text(encoding="utf-8")))
BEFORE = 0.05      # seconds before a sentence's start at which the page lands a jump to it
AUDIO_NAME = "story.wav"
REPORT_WAIT = 90   # seconds a class waits for its page's report
NOWHERE = "MAP * ~NOTFOUND, EXCLUDE 127.0.0.1"    # resolver rules that leave the browser no address to reach but 127.0.0.1
OTHER_HOST = "dictation.test"  # a host name that is not this machine's to the browser, so its plain http is no secure context
TYPES = MappingProxyType({".html": "text/html; charset=utf-8", ".wav": "audio/wav"})
DEFAULT_ANSWER = MappingProxyType({"label": "", "status": 200, "text": "dictated words", "delay": 0.0})

# The known samples of the stand-in microphone at 48000 Hz: two buffers of 4096 frames whose left channel repeats 0.9,
# 0.3, 0.3 over a right channel of -0.1, then one buffer at 1.5 and one at -1.5 on both channels. The mean of the
# channels repeats 0.4, 0.1, 0.1, and three frames make one frame at 16000 Hz, so the first part becomes 0.2.
KNOWN_FRAMES = 4 * 4096 * 16000 // 48000   # 5461: the input's frames at the new rate, rounded down
PATTERN_SAMPLE = round(0.2 * 32767)        # 6553
LAST_PATTERN_FRAME = 8190 // 3 - 1         # 2729: the last frame whose three input frames all lie in the pattern
FIRST_HIGH_FRAME, LAST_HIGH_FRAME = 8193 // 3, 12288 // 3 - 1    # 2731 and 4095: the frames of the buffer at 1.5
FIRST_LOW_FRAME = 12288 // 3               # 4096: the first frame of the buffer at -1.5


def setUpModule():
    """Every run of a script in this module, in process or as a child, journals into a temporary directory, never the user's own."""
    feedback = tempfile.TemporaryDirectory(prefix="handover-feedback-")
    unittest.addModuleCleanup(feedback.cleanup)
    environment = mock.patch.dict(os.environ, {"HANDOVER_FEEDBACK_DIR": feedback.name})
    environment.start()
    unittest.addModuleCleanup(environment.stop)


class Offer(NamedTuple):
    """The answer of the server to GET /transcribe."""
    status: int
    content_type: str
    body: bytes


SERVICE = Offer(200, "application/json", b'{"langs": ["ru", "en"]}')


class Recording(NamedTuple):
    """A POST to /transcribe as the server received it: the label the reader gave it, the query's lang, the
    Content-Type and the body."""
    label: str
    lang: str
    content_type: str
    body: bytes


def build(work: Path, site: Path, args: tuple[str, ...]) -> Path:
    """The standalone page of the example body with the shortened cues and the audio beside it, built as `site`/page.html
    with an empty configuration, so the strings are the defaults."""
    (work / "config").mkdir()
    (work / "cues.json").write_text(json.dumps([dict(cue) for cue in CUES]), encoding="utf-8")
    page = site / "page.html"
    err = io.StringIO()
    with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
        code = bp.main(["--body", str(EXAMPLE_BODY), "--out", str(page), "--standalone", "--cues", str(work / "cues.json"),
                        "--voice", AUDIO_NAME, *args], {"XDG_CONFIG_HOME": str(work / "config"), "HOME": str(work)})
    if code != 0:
        raise AssertionError(f"build_page exit {code}: {err.getvalue()}")
    silence.write_silence(site / AUDIO_NAME, silence.length_of(CUES))
    return page


class DictationHandler(BaseHTTPRequestHandler):
    """Answers a request as its DictationServer says."""

    def do_GET(self):
        server, path = self.server, urlsplit(self.path).path
        server.requests.append(("GET", path))
        if path == "/transcribe":
            offer = server.offer
            self.answer(offer.status, offer.body, offer.content_type)
            return
        file = server.folder / path.lstrip("/")
        if "/" in path.lstrip("/") or not file.is_file():
            self.answer(404, b"", "text/plain")
            return
        self.answer(200, file.read_bytes(), TYPES[file.suffix])

    def do_POST(self):
        server, asked = self.server, urlsplit(self.path)
        server.requests.append(("POST", asked.path))
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        if asked.path == "/seen":
            server.reports.put(json.loads(body))
            self.answer(204, b"", "text/plain")
        elif asked.path == "/next":
            server.next = {**DEFAULT_ANSWER, **json.loads(body)}
            self.answer(204, b"", "text/plain")
        elif asked.path == "/transcribe":
            answer, server.next = server.next, dict(DEFAULT_ANSWER)
            lang = parse_qs(asked.query).get("lang", [""])[0]
            server.recordings.append(Recording(answer["label"], lang, self.headers.get("Content-Type") or "", body))
            time.sleep(answer["delay"])
            content = {"text": answer["text"]} if answer["status"] == 200 else {"error": answer.get("error", "")}
            self.answer(answer["status"], json.dumps(content).encode(), "application/json")
        else:
            self.answer(404, b"", "text/plain")

    def answer(self, status: int, content: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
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
class DictationServer(ThreadingHTTPServer):
    """Serves the files of `folder` and a stand-in for /transcribe on a free port of 127.0.0.1 from a thread of its own
    until close(). GET /transcribe answers `offer`. POST /next sets the label and the answer of the next POST to
    /transcribe, which keeps the recording in `recordings`; the answer after that is DEFAULT_ANSWER again. POST /seen
    puts its JSON into `reports`. `requests` holds the (method, path) of every request in the order of arrival."""

    def __init__(self, folder: Path, offer: Offer):
        super().__init__(("127.0.0.1", 0), DictationHandler)
        self.folder, self.offer = folder, offer
        self.next: dict[str, Any] = dict(DEFAULT_ANSWER)
        self.requests: list[tuple[str, str]] = []
        self.recordings: list[Recording] = []
        self.reports: queue.Queue[dict[str, Any]] = queue.Queue()
        self.port = self.server_address[1]
        self.thread = threading.Thread(target=self.serve_forever, daemon=True)
        self.thread.start()

    def close(self) -> None:
        self.shutdown()
        self.server_close()
        self.thread.join()


@unittest.skipIf(CHROME is None, "no browser: set $CHROME or install Google Chrome, google-chrome, chromium or chromium-browser")
class Reader(unittest.TestCase):
    """Builds the example page with ARGS, serves it with OFFER as the answer to GET /transcribe, runs the SCENARIO of
    dictation.js on it once in real time and keeps what the reader saw in `seen` and what the server received in
    `server`. HOST: the host name of the page's address, 127.0.0.1 or OTHER_HOST; None opens the page by its file
    address."""
    ARGS: tuple[str, ...] = ()
    OFFER = SERVICE
    HOST: str | None = "127.0.0.1"
    SCENARIO = ""

    @classmethod
    @override
    def setUpClass(cls):
        work = tempfile.TemporaryDirectory(prefix="page-dictation-", ignore_cleanup_errors=True)
        cls.addClassCleanup(work.cleanup)
        folder = Path(work.name)
        site = folder / "site"
        site.mkdir()
        server = DictationServer(site, cls.OFFER)
        cls.addClassCleanup(server.close)
        page = build(folder, site, cls.ARGS)
        base = f"http://127.0.0.1:{server.port}"
        names = (f"window.dictationScenario = {json.dumps(cls.SCENARIO)}; window.dictationReport = {json.dumps(base + '/seen')}; "
                 f"window.dictationNext = {json.dumps(base + '/next')};")
        harness = (FIXTURES / "dictation.js").read_text(encoding="utf-8")
        page.write_text(page.read_text(encoding="utf-8").replace("</body>", f"<script>{names}</script>\n<script>{harness}</script>\n</body>"),
                        encoding="utf-8")
        address = page.as_uri() if cls.HOST is None else f"http://{cls.HOST}:{server.port}/{page.name}"
        rules = NOWHERE if cls.HOST != OTHER_HOST else f"MAP {OTHER_HOST} 127.0.0.1, {NOWHERE}"
        cls.seen = cls.listen(address, rules, folder / "profile", server)
        cls.server = server
        cls.strings = bp.STRINGS

    @classmethod
    def listen(cls, address: str, rules: str, profile: Path, server: DictationServer) -> dict[str, Any]:
        """The report of the page at `address`, run in Chrome until it reports or REPORT_WAIT seconds have passed."""
        chrome = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check", "--mute-audio",
                                   "--autoplay-policy=no-user-gesture-required", "--use-fake-ui-for-media-stream",
                                   "--use-fake-device-for-media-stream", "--disable-background-networking", "--disable-component-update",
                                   f"--host-resolver-rules={rules}", f"--user-data-dir={profile}", "--window-size=1000,1400", address],
                                  stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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
        self.assertEqual([], self.seen["unhandled"])

    def recording(self, label: str) -> Recording:
        found = [r for r in self.server.recordings if r.label == label]
        self.assertEqual(1, len(found), f"recordings labeled {label!r}: {[r.label for r in self.server.recordings]}")
        return found[0]

    def mic(self, label: str, name: str, *, pressed: bool = False, disabled: bool = False, said: str = "") -> dict[str, Any]:
        """What the reader sees of a microphone button that shows `label` for the field named `name`."""
        return {"label": label, "name": f"{label}: {name}", "pressed": "true" if pressed else "false", "disabled": disabled, "said": said}


def samples(body: bytes) -> tuple[int, ...]:
    """The 16-bit samples of a WAV's data, which starts after the header of 44 bytes."""
    return struct.unpack(f"<{(len(body) - 44) // 2}h", body[44:])


class ServiceAnswers(Reader):
    """The server offers Russian and English; the page declares no language, so it dictates in Russian, the first offered."""
    SCENARIO = "service"
    DECISION = "Old thumbnails in the cache"

    def test_the_page_asks_for_the_service_once(self):
        self.assertEqual(1, self.server.requests.count(("GET", "/transcribe")))

    def test_a_button_stands_under_every_field_for_the_readers_words_and_the_comment_windows(self):
        self.assertEqual({"decision": [True], "part": [True, True, True], "note": [True]}, self.seen["fields"])
        self.assertEqual(5, self.seen["micCount"])

    def test_the_button_names_its_state_and_its_field(self):
        self.assertEqual(self.mic(self.strings["micStart"], self.DECISION), self.seen["idle"])
        self.assertEqual(self.mic(self.strings["micStop"], self.DECISION, pressed=True), self.seen["recording"])
        self.assertEqual(self.mic(self.strings["micBusy"], self.DECISION, disabled=True), self.seen["sending"])
        self.assertEqual(self.mic(self.strings["micStart"], self.DECISION), self.seen["known"]["after"])

    def test_every_other_button_waits_while_one_records(self):
        self.assertEqual([True] * 4, self.seen["othersWhileRecording"])

    def test_the_recording_goes_to_the_service_as_a_wav_of_the_pages_language(self):
        known = self.recording("known")
        self.assertEqual(("ru", "audio/wav"), (known.lang, known.content_type))

    def test_the_wav_is_pcm_16_bit_mono_16000_hz_behind_a_header_of_44_bytes(self):
        body = self.recording("known").body
        with wave.open(io.BytesIO(body)) as audio:
            self.assertEqual((1, 2, 16000, KNOWN_FRAMES, "NONE"), (audio.getnchannels(), audio.getsampwidth(), audio.getframerate(),
                                                                   audio.getnframes(), audio.getcomptype()))
        self.assertEqual((b"RIFF", len(body) - 8, b"WAVE", b"fmt ", 16, 1, 1, 16000, 32000, 2, 16, b"data", 2 * KNOWN_FRAMES),
                         struct.unpack("<4sI4s4sIHHIIHH4sI", body[:44]))
        self.assertEqual(44 + 2 * KNOWN_FRAMES, len(body))

    def test_the_samples_are_the_mean_of_the_channels_at_16000_hz_clipped_to_16_bits(self):
        found = samples(self.recording("known").body)
        self.assertEqual({PATTERN_SAMPLE}, set(found[:LAST_PATTERN_FRAME + 1]))
        self.assertEqual({32767}, set(found[FIRST_HIGH_FRAME:LAST_HIGH_FRAME + 1]))
        self.assertEqual({-32768}, set(found[FIRST_LOW_FRAME:]))

    def test_the_text_enters_the_field_the_cursor_stays_there_and_the_page_keeps_it(self):
        known = self.seen["known"]
        self.assertEqual(("dictated words", [14, 14], True, "dictated words"), (known["value"], known["caret"], known["focused"], known["kept"]))

    def test_the_microphone_and_the_audio_context_are_let_go_after_a_recording(self):
        self.assertEqual((True, True), (self.seen["known"]["trackStopped"], self.seen["known"]["contextClosed"]))

    def test_the_text_goes_to_the_caret_or_in_place_of_the_selection_one_space_apart_from_a_word(self):
        expected = {
            "empty": ("dictated words", 14),
            "between": ("before dictated words after", 21),
            "selection": ("keep dictated words keep", 19),
            "start": ("dictated words abc", 14),
            "newline": ("one dictated words\ntwo", 18),
            "spaced": ("one dictated words two", 18),
        }
        self.assertEqual(expected, {name: (case["value"], case["caret"]) for name, case in self.seen["cases"].items()})
        self.assertTrue(all(case["focused"] for case in self.seen["cases"].values()), self.seen["cases"])
        self.assertEqual("one dictated words two", self.seen["casesKept"])

    def test_enter_in_the_field_still_moves_the_cursor_to_the_next_field(self):
        self.assertEqual(1, self.seen["enterMovedTo"])

    def test_esc_while_recording_drops_the_recording_and_sends_nothing(self):
        self.assertEqual(self.mic(self.strings["micStop"], "How it broke", pressed=True), self.seen["escDuring"])
        self.assertEqual({"mic": self.mic(self.strings["micStart"], "How it broke"), "value": True, "trackStopped": True, "contextClosed": True},
                         self.seen["esc"])
        self.assertEqual([], [r for r in self.server.recordings if r.label in ("esc", "note-esc", "voice")])

    def test_esc_while_recording_a_comment_leaves_the_comment_window_open(self):
        self.assertEqual({"open": True, "mic": self.mic(self.strings["micStart"], self.strings["noteField"])}, self.seen["noteEsc"])

    def test_a_dictated_comment_saves_with_enter(self):
        self.assertEqual("dictated words", self.seen["noteValue"])
        self.assertEqual({"open": False, "notes": ["dictated words"]}, self.seen["noteSaved"])

    def test_the_voice_pauses_while_the_page_records_and_a_parts_button_does_not_start_it(self):
        self.assertTrue(self.seen["voiceBefore"])
        self.assertEqual((True, True, True), (self.seen["voicePausedWhileRecording"], self.seen["voicePausedAfterPartButton"],
                                              self.seen["voiceAfterRecording"]))

    def test_the_arrow_keys_still_move_the_voice_by_a_sentence(self):
        self.assertTrue(self.seen["arrow"]["handled"])
        landings = [cue["start"] - BEFORE for cue in CUES]
        self.assertTrue(any(abs(self.seen["arrow"]["time"] - t) < 0.01 for t in landings), self.seen["arrow"])

    def test_a_refused_microphone_says_so_beside_the_field(self):
        self.assertEqual(self.mic(self.strings["micStart"], "What is left", said=self.strings["micDenied"]), self.seen["denied"])

    def test_a_failed_request_says_so_and_leaves_the_field_as_it_was(self):
        self.assertEqual(("ru", "audio/wav"), (self.recording("failed").lang, self.recording("failed").content_type))
        self.assertEqual({"mic": self.mic(self.strings["micStart"], "What is left", said=self.strings["micFailed"]), "value": "kept"},
                         self.seen["failed"])

    def test_a_recording_from_the_browsers_own_microphone_reaches_the_service_and_the_field(self):
        real = self.recording("real")
        with wave.open(io.BytesIO(real.body)) as audio:
            self.assertEqual((1, 2, 16000), (audio.getnchannels(), audio.getsampwidth(), audio.getframerate()))
            self.assertGreater(audio.getnframes(), 0)
            self.assertEqual(len(real.body), 44 + 2 * audio.getnframes())
        self.assertEqual({"value": "real words", "mic": self.mic(self.strings["micStart"], self.DECISION)}, self.seen["real"])


class RussianPage(Reader):
    """A page built with --lang ru dictates in Russian where the server offers it."""
    ARGS = ("--lang", "ru")
    OFFER = Offer(200, "application/json", b'{"langs": ["en", "ru"]}')
    SCENARIO = "language"

    def test_the_page_asks_for_its_own_language(self):
        self.assertEqual("ru", self.recording("language").lang)
        self.assertEqual("dictated words", self.seen["value"])


class FirstOfferedLanguage(Reader):
    """A page that declares no language, whose server recognizes Russian alone, dictates in Russian."""
    OFFER = Offer(200, "application/json", b'{"langs": ["ru"]}')
    SCENARIO = "language"

    def test_the_page_asks_for_the_first_language_offered(self):
        self.assertEqual("ru", self.recording("language").lang)


class NoServiceAnswer(Reader):
    """A server without /transcribe, as a static server is."""
    OFFER = Offer(404, "text/html", b"<h1>Not found</h1>")
    SCENARIO = "none"

    def test_the_page_asks_once_and_adds_no_button(self):
        self.assertEqual((1, 0), (self.seen["probes"], self.seen["micCount"]))
        self.assertEqual([], self.server.recordings)


class NoLanguages(Reader):
    OFFER = Offer(200, "application/json", b'{"langs": []}')
    SCENARIO = "none"

    def test_an_empty_list_of_languages_adds_no_button(self):
        self.assertEqual((1, 0), (self.seen["probes"], self.seen["micCount"]))


class NoJson(Reader):
    """A server that answers every path with a page, as a site that routes every address to its index does."""
    OFFER = Offer(200, "text/html", b"<!doctype html><title>index</title>")
    SCENARIO = "none"

    def test_an_answer_that_is_no_json_adds_no_button(self):
        self.assertEqual((1, 0), (self.seen["probes"], self.seen["micCount"]))


class FromAFile(Reader):
    HOST = None
    SCENARIO = "none"

    def test_a_page_from_a_file_asks_nothing_and_adds_no_button(self):
        self.assertEqual((0, 0), (self.seen["probes"], self.seen["micCount"]))
        self.assertNotIn(("GET", "/transcribe"), self.server.requests)


class AnotherHostOverPlainHttp(Reader):
    """The page on a plain http address of a host name that is not the reader's machine, where the browser withholds
    the microphone."""
    HOST = OTHER_HOST
    SCENARIO = "insecure"

    def test_the_button_shows_and_a_press_says_that_the_microphone_is_withheld(self):
        self.assertEqual((False, False), (self.seen["secure"], self.seen["devices"]))
        self.assertEqual(self.mic(self.strings["micStart"], "Opening", said=self.strings["micInsecure"]), self.seen["pressed"])
        self.assertEqual([], self.server.recordings)


if __name__ == "__main__":
    unittest.main()
