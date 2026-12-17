/* The scripted reader of test_page_dictation.py: it acts on a built page served with a stand-in for /transcribe, in
   headless Chrome in real time, and reports what it saw once, as JSON, by a POST to window.dictationReport.
   Before a recording it tells the server, by a POST to window.dictationNext, the label under which the server keeps the
   next recording and the answer it gives to it.
   A stand-in microphone takes the place of the browser's where a recording needs known samples: getUserMedia gives a
   stream whose one track records that it was stopped, and the audio context gives a taker node that the reader feeds
   buffers of known samples at 48000 Hz. Elsewhere the page records from Chrome's own fake device.
   unhandled holds the message of every error the page left to the browser; every scenario reports it.
   window.dictationScenario, set by the test before this script, names the scenario: "service", "language", "none",
   "insecure". */
(async function () {
  var out = {}, unhandled = [];
  window.addEventListener("error", function (e) { unhandled.push(String(e.message)); });
  window.addEventListener("unhandledrejection", function (e) { unhandled.push(String(e.reason && e.reason.message || e.reason)); });
  /* Re-tests the condition every 10 ms until it holds or `limit` ms have passed. */
  function until(condition, limit) {
    var deadline = performance.now() + limit;
    return new Promise(function (resolve) {
      (function test() { if (condition() || performance.now() >= deadline) { resolve(); } else { setTimeout(test, 10); } })();
    });
  }
  function pause(ms) { return new Promise(function (resolve) { setTimeout(resolve, ms); }); }
  function post(address, value) { return fetch(address, { method: "POST", mode: "no-cors", body: JSON.stringify(value) }); }
  function key(target, name) {
    var e = new KeyboardEvent("keydown", { key: name, code: name, bubbles: true, cancelable: true });
    target.dispatchEvent(e);
    return e;
  }
  function all(selector) { return Array.prototype.slice.call(document.querySelectorAll(selector)); }

  /* ---------- the stand-in microphone ---------- */
  var fake = null, RealContext = window.AudioContext;
  function node() { return { connect: function () {}, disconnect: function () {} }; }
  function FakeContext() { this.sampleRate = 48000; this.state = "running"; this.destination = node(); this.taker = null; fake.context = this; }
  FakeContext.prototype.resume = function () { return Promise.resolve(); };
  FakeContext.prototype.close = function () { this.state = "closed"; return Promise.resolve(); };
  FakeContext.prototype.createMediaStreamSource = function () { return node(); };
  FakeContext.prototype.createGain = function () { var n = node(); n.gain = { value: 1 }; return n; };
  FakeContext.prototype.createScriptProcessor = function () { this.taker = node(); return this.taker; };
  function useFake() {
    fake = { context: null, track: { stopped: false, stop: function () { this.stopped = true; } } };
    var track = fake.track;
    navigator.mediaDevices.getUserMedia = function () { return Promise.resolve({ getTracks: function () { return [track]; } }); };
    window.AudioContext = FakeContext;
  }
  function useReal() { delete navigator.mediaDevices.getUserMedia; window.AudioContext = RealContext; }
  /* Feeds the taker one buffer: channels[c][i] is the sample of channel c at frame i. */
  function feed(channels) {
    fake.context.taker.onaudioprocess({ inputBuffer: { numberOfChannels: channels.length, length: channels[0].length,
      getChannelData: function (c) { return channels[c]; } } });
  }
  /* Two channels of 4096 frames, frame i of the left holding left(i) and of the right right(i). */
  function buffer(left, right) {
    var l = new Float32Array(4096), r = new Float32Array(4096);
    for (var i = 0; i < 4096; i++) { l[i] = left(i); r[i] = right(i); }
    return [l, r];
  }
  var QUIET = buffer(function () { return 0.1; }, function () { return 0.1; });

  /* ---------- the page ---------- */
  function micOf(area) { var row = area.nextElementSibling; return row && row.matches(".mic-row") ? row.querySelector("button.mic") : null; }
  function saidOf(area) { return area.nextElementSibling.querySelector(".mic-said").textContent; }
  function seen(area) {
    var b = micOf(area);
    return { label: b.textContent, name: b.getAttribute("aria-label"), pressed: b.getAttribute("aria-pressed"), disabled: b.disabled, said: saidOf(area) };
  }
  function stored() { try { return JSON.parse(localStorage.getItem(pageId)) || {}; } catch (e) { return {}; } }
  /* Records into `area` from the stand-in microphone: the server is told `answer`, the first press starts, the reader
     feeds `buffers`, and `end` ends the recording: "press" sends it, "escape" drops it. */
  async function record(area, answer, buffers, end) {
    await post(window.dictationNext, answer);
    fake.context = null;
    fake.track.stopped = false;
    micOf(area).click();
    await until(function () { return fake.context && fake.context.taker && fake.context.taker.onaudioprocess; }, 3000);
    var during = seen(area);
    buffers.forEach(feed);
    if (end === "escape") { key(document.activeElement || document.body, "Escape"); } else { micOf(area).click(); }
    return during;
  }
  function settled(area) { return function () { return !micOf(area).disabled && micOf(area).getAttribute("aria-pressed") === "false"; }; }

  var data = JSON.parse(document.getElementById("page-data").textContent), pageId = data.id;
  var article = document.getElementById("article"), voice = document.getElementById("voice");
  var pop = document.querySelector(".note-pop"), popArea = document.getElementById("note-text");
  var tools = document.querySelector(".sel-tools"), commentButton = tools.querySelectorAll("button")[1];

  /* A page whose server answers: the buttons, a recording of known samples, the rule of the caret, Enter, Esc, the voice,
     a refused microphone, a failed request, and a recording from Chrome's fake device. */
  async function service() {
    await until(function () { return document.querySelector("button.mic"); }, 5000);
    var areas = { decision: all(".decision textarea"), part: all(".part-words textarea"), note: [popArea] };
    out.fields = {};
    Object.keys(areas).forEach(function (kind) { out.fields[kind] = areas[kind].map(function (a) { return !!micOf(a); }); });
    out.micCount = all("button.mic").length;
    var decision = areas.decision[0], part = areas.part;
    out.idle = seen(decision);

    // 1. known samples into the empty decision field: two buffers of a pattern, one above the range, one below it
    useFake();
    function pattern(k) { return buffer(function (i) { return [0.9, 0.3, 0.3][(k * 4096 + i) % 3]; }, function () { return -0.1; }); }
    function level(v) { return buffer(function () { return v; }, function () { return v; }); }
    await post(window.dictationNext, { label: "known", text: "dictated words", delay: 0.5 });
    fake.context = null;
    micOf(decision).click();
    await until(function () { return fake.context && fake.context.taker && fake.context.taker.onaudioprocess; }, 3000);
    out.recording = seen(decision);
    out.othersWhileRecording = all("button.mic").filter(function (b) { return b !== micOf(decision); }).map(function (b) { return b.disabled; });
    [pattern(0), pattern(1), level(1.5), level(-1.5)].forEach(feed);
    micOf(decision).click();
    out.sending = seen(decision);
    await until(settled(decision), 5000);
    out.known = { value: decision.value, caret: [decision.selectionStart, decision.selectionEnd], focused: document.activeElement === decision,
                  trackStopped: fake.track.stopped, contextClosed: fake.context.state === "closed", after: seen(decision),
                  kept: (stored().words || {})["old-thumbnails"] };

    // 2. the rule of the caret, in the field of the opening
    var cases = [["empty", "", 0, 0], ["between", "before after", 6, 6], ["selection", "keep REPLACE keep", 5, 12],
                 ["start", "abc", 0, 0], ["newline", "one\ntwo", 3, 3], ["spaced", "one  two", 4, 4]];
    out.cases = {};
    for (var c = 0; c < cases.length; c++) {
      part[0].value = cases[c][1];
      part[0].setSelectionRange(cases[c][2], cases[c][3]);
      await record(part[0], { label: "case-" + cases[c][0], text: "  dictated words \n" }, [QUIET], "press");
      await until(settled(part[0]), 5000);
      out.cases[cases[c][0]] = { value: part[0].value, caret: part[0].selectionStart, focused: document.activeElement === part[0] };
    }
    out.casesKept = (stored().remarks || {})["1"];

    // 3. Enter in the field still moves the cursor to the next field
    key(part[0], "Enter");
    out.enterMovedTo = part.indexOf(document.activeElement);

    // 4. Esc while recording drops the recording
    var before = part[1].value;
    out.escDuring = await record(part[1], { label: "esc", text: "never" }, [QUIET], "escape");
    out.esc = { mic: seen(part[1]), value: part[1].value === before, trackStopped: fake.track.stopped, contextClosed: fake.context.state === "closed" };

    // 5. in the comment window: Esc drops the recording and leaves the window open; a dictated comment saves with Enter
    var piece = article.querySelector('.s[data-lit="2.2"]'), range = document.createRange(), selection = getSelection();
    range.selectNodeContents(piece);
    selection.removeAllRanges();
    selection.addRange(range);
    piece.dispatchEvent(new MouseEvent("mouseup", { bubbles: true }));
    await until(function () { return !tools.hidden; }, 2000);
    commentButton.click();
    await until(function () { return !pop.hidden; }, 2000);
    await record(popArea, { label: "note-esc", text: "never" }, [QUIET], "escape");
    out.noteEsc = { open: !pop.hidden, mic: seen(popArea) };
    await record(popArea, { label: "note", text: "dictated words" }, [QUIET], "press");
    await until(settled(popArea), 5000);
    out.noteValue = popArea.value;
    key(popArea, "Enter");
    out.noteSaved = { open: !pop.hidden, notes: (stored().notes || []).map(function (n) { return n.text; }) };

    // 6. the voice pauses while the page records and does not start at a part's button; the arrows still move it after
    var partButtons = article.querySelectorAll(".part-voice");
    partButtons[1].click();
    await until(function () { return !voice.paused && voice.currentTime > 2.3; }, 8000);
    out.voiceBefore = !voice.paused;
    await post(window.dictationNext, { label: "voice", text: "never" });
    fake.context = null;
    micOf(part[2]).click();
    await until(function () { return fake.context && fake.context.taker; }, 3000);
    out.voicePausedWhileRecording = voice.paused;
    partButtons[1].click();
    await pause(300);
    out.voicePausedAfterPartButton = voice.paused;
    key(document.body, "Escape");
    partButtons[1].click();
    await until(function () { return !voice.paused; }, 3000);
    out.voiceAfterRecording = !voice.paused;
    if (document.activeElement && document.activeElement.blur) { document.activeElement.blur(); }
    var step = key(document.body, "ArrowRight");
    out.arrow = { handled: step.defaultPrevented, time: voice.currentTime };
    voice.pause();

    // 7. a refused microphone
    navigator.mediaDevices.getUserMedia = function () { return Promise.reject(new DOMException("refused", "NotAllowedError")); };
    micOf(part[2]).click();
    await until(function () { return saidOf(part[2]) !== ""; }, 3000);
    out.denied = seen(part[2]);

    // 8. a failed request leaves the field as it was
    useFake();
    part[2].value = "kept";
    await record(part[2], { label: "failed", status: 502, error: "the recognizer failed" }, [QUIET], "press");
    await until(function () { return saidOf(part[2]) !== ""; }, 5000);
    out.failed = { mic: seen(part[2]), value: part[2].value };

    // 9. a recording from Chrome's fake device, through the browser's own capture
    useReal();
    await post(window.dictationNext, { label: "real", text: "real words" });
    decision.value = "";
    micOf(decision).click();
    await pause(1500);
    micOf(decision).click();
    await until(function () { return decision.value !== "" || saidOf(decision) !== ""; }, 10000);
    out.real = { value: decision.value, mic: seen(decision) };
  }

  /* A page whose server answers with other languages: one recording of the stand-in microphone. */
  async function language() {
    await until(function () { return document.querySelector("button.mic"); }, 5000);
    useFake();
    var area = document.querySelector(".part-words textarea");
    await record(area, { label: "language", text: "dictated words" }, [QUIET], "press");
    await until(settled(area), 5000);
    out.value = area.value;
  }

  /* A page whose server does not answer as the exchange says, or a page from a file: the page settles and shows no button. */
  async function none() {
    await until(function () { return document.readyState === "complete"; }, 5000);
    var probe = location.protocol === "file:" ? null : new URL("/transcribe", location.href).href;
    await until(function () { return probe && performance.getEntriesByName(probe).length; }, 3000);
    await pause(500);
    out.probes = probe ? performance.getEntriesByName(probe).length : 0;
    out.micCount = all("button.mic").length;
  }

  /* A page on a plain http address of another host: the button shows, and a press says that the microphone is withheld. */
  async function insecure() {
    await until(function () { return document.querySelector("button.mic"); }, 5000);
    var area = document.querySelector(".part-words textarea");
    await post(window.dictationNext, { label: "insecure", text: "never" });
    out.secure = window.isSecureContext;
    out.devices = !!navigator.mediaDevices;
    micOf(area).click();
    await pause(300);
    out.pressed = seen(area);
  }

  try {
    await { service: service, language: language, none: none, insecure: insecure }[window.dictationScenario]();
  } catch (e) {
    out.error = String(e && e.stack || e);
  }
  out.unhandled = unhandled;
  await post(window.dictationReport, out);
})();
