/* The scripted reader of test_page_voice.py: it acts on a built page whose audio element plays a real, silent file, in
   headless Chrome in real time, and reports what it saw once, as JSON, by requesting window.voiceReport + "?" + the JSON.
   A timer of 10 ms takes several times as long there, so every wait re-tests its condition against a deadline of
   performance.now(). A wait that reaches its deadline lets the scenario go on: a page that behaves wrongly still
   reports what it did, and a test fails on its own assertion.
   The reader hears a start of the voice as the page does, by the play event of the audio element: starts holds the
   position of the voice at each of them, in order. unhandled holds the message of every error the page left to the
   browser as an unhandled rejection; every scenario reports it.
   window.partButtonSeen, read before this script, is what a part's button shows (fixtures/page/voice_markup.py).
   window.voiceScenario, set by the test before this script, names the scenario: "byPart", "whileSpeaking", "early",
   "refused", "defect" or "writing". */
(async function () {
  var out = {};
  /* Re-tests the condition every 10 ms until it holds or `limit` ms have passed. */
  function until(condition, limit) {
    var deadline = performance.now() + limit;
    return new Promise(function (resolve) {
      (function test() { if (condition() || performance.now() >= deadline) { resolve(); } else { setTimeout(test, 10); } })();
    });
  }
  function pressSpace() { document.body.dispatchEvent(new KeyboardEvent("keydown", { code: "Space", key: " ", bubbles: true, cancelable: true })); }
  try {
    var strings = JSON.parse(document.getElementById("page-data").textContent).strings;
    var article = document.getElementById("article"), voice = document.getElementById("voice");
    var buttons = article.querySelectorAll(".part-voice");
    var pop = document.querySelector(".note-pop"), area = pop.querySelector("textarea");
    var tools = document.querySelector(".sel-tools"), commentButton = tools.querySelectorAll("button")[1];
    var starts = [], unhandled = [], seen = window.partButtonSeen;
    voice.addEventListener("play", function () { starts.push(voice.currentTime); });
    window.addEventListener("unhandledrejection", function (e) { unhandled.push(String(e.reason && e.reason.message || e.reason)); });
    function sentence(id) { return article.querySelector('.s[data-lit="' + id + '"]'); }
    function pageLoaded() { return document.readyState === "complete"; }
    function stoppedAtRest() { return voice.paused && !voice.seeking; }
    /* True once the button of part 2 no longer says that the voice is loading: the page then knows what its audio can do. */
    function secondAnswered() { return buttons[1].getAttribute("data-label") !== strings.voiceLoading; }
    /* The position at start number n of the voice, counted from 0; null when the voice did not start that often in 5 s. */
    async function positionAtStart(n) {
      await until(function () { return starts.length > n; }, 5000);
      return starts.length > n ? starts[n] : null;
    }
    /* The position once the voice has spoken for a fifth of a second from `from`, or the position it stands at after 2 s. */
    async function aMomentAfter(from) {
      await until(function () { return voice.currentTime >= from + 0.2; }, 2000);
      return voice.currentTime;
    }
    /* Selects the text of a sentence as a mouse does and waits for the tools of the selection. */
    async function select(node) {
      var range = document.createRange(), selection = getSelection();
      range.selectNodeContents(node);
      selection.removeAllRanges();
      selection.addRange(range);
      node.dispatchEvent(new MouseEvent("mouseup", { bubbles: true }));
      await until(function () { return !tools.hidden; }, 2000);
    }

    /* The example page spoken part by part: a later part's button, the stop at its end, Space, a comment, another part. */
    async function byPart() {
      var inside36 = 5.8;  // seconds: the voice speaks sentence 3.6 from 5.7 to 6.365
      await until(pageLoaded, 5000);

      // 1. the button of the part "How it broke" starts the voice just before that part's first sentence
      buttons[1].click();
      out.timeAtStart = await positionAtStart(0);
      out.timeWhileSpeaking = await aMomentAfter(out.timeAtStart);
      out.secondWhileSpeaking = seen(buttons[1]);

      // 2. the voice stops at the end of its part and stands before the next one, and Space speaks that part
      await until(stoppedAtRest, 4000);
      out.pausedAtEnd = voice.paused;
      out.timeAtEnd = voice.currentTime;
      out.thirdAfterEnd = seen(buttons[2]);
      pressSpace();
      out.timeAfterSpace = await positionAtStart(1);
      out.timeWhileThird = await aMomentAfter(out.timeAfterSpace);
      out.thirdWhileSpeaking = seen(buttons[2]);

      // 3. a comment on sentence 3.3, made while sentence 3.6 is spoken, pauses the voice; after Enter the voice goes on
      //    from the start of sentence 3.6
      await select(sentence("3.3"));
      await until(function () { return voice.currentTime >= inside36; }, 4000);
      commentButton.click();
      out.pausedForNote = voice.paused;
      area.value = "a comment while the voice ran";
      area.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", bubbles: true }));
      out.timeAfterNote = await positionAtStart(2);

      // 4. Space pauses; the button of another part moves the voice to its part
      pressSpace();
      out.pausedBySpace = voice.paused;
      buttons[1].click();
      out.timeAfterOther = await positionAtStart(3);
      out.timeWhileOther = await aMomentAfter(out.timeAfterOther);
      out.secondAfterOther = seen(buttons[1]);
      out.thirdAfterOther = seen(buttons[2]);
    }

    /* Another part's button pressed while the voice speaks: the voice and the words move to that part inside the press,
       whether the part lies before the one being spoken or after it. */
    async function whileSpeaking() {
      await until(pageLoaded, 5000);

      // 1. while part 3 is spoken, the button of part 2 moves the voice and the words to part 2
      buttons[2].click();
      await aMomentAfter(await positionAtStart(0));
      out.speakingBeforeEarlier = !voice.paused;
      buttons[1].click();
      out.timeAfterEarlier = voice.currentTime;
      out.timeWhileEarlier = await aMomentAfter(out.timeAfterEarlier);
      out.secondAfterEarlier = seen(buttons[1]);
      out.thirdAfterEarlier = seen(buttons[2]);

      // 2. the voice then stops where part 2 ends
      await until(stoppedAtRest, 4000);
      out.pausedAtEnd = voice.paused;
      out.timeAtEnd = voice.currentTime;
      out.thirdAtEnd = seen(buttons[2]);

      // 3. while part 2 is spoken, the button of part 4 moves the voice there, and it keeps speaking
      if (!voice.paused) { voice.pause(); }  // a page that did not stop the voice still shows what its next press does
      buttons[1].click();
      await aMomentAfter(await positionAtStart(1));
      out.speakingBeforeLater = !voice.paused;
      buttons[3].click();
      out.timeAfterLater = voice.currentTime;
      out.timeWhileLater = await aMomentAfter(out.timeAfterLater);
      out.pausedWhileLater = voice.paused;
      out.fourthAfterLater = seen(buttons[3]);
      out.secondAfterLater = seen(buttons[1]);
    }

    /* A press as soon as the page stands, before its audio is read: the button says that the voice is loading, and the
       part starts when the audio is ready. */
    async function early() {
      out.heldBeforePress = { readyState: voice.readyState, loading: voice.networkState === voice.NETWORK_LOADING };
      buttons[1].click();
      out.secondAtPress = seen(buttons[1]);
      out.pausedAtPress = voice.paused;
      out.startsAtPress = starts.length;
      out.timeAtStart = await positionAtStart(0);
      out.secondWhileSpeaking = seen(buttons[1]);
    }

    /* An audio the page cannot move to a part from any source: the pressed button says so, and nothing starts. */
    async function refused() {
      buttons[1].click();
      await until(secondAnswered, 5000);
      out.secondAfterPress = seen(buttons[1]);
      out.pausedAfterPress = voice.paused;
      out.startsAfterPress = starts.length;
      out.othersAfterPress = [seen(buttons[0]), seen(buttons[2]), seen(buttons[3])];
      await until(function () { return unhandled.length > 0; }, 300);  // an error the page left would have reached the browser by now
    }

    /* An error the page does not expect of its whole-file request, planted in the step that assigns the copy: the pressed
       button says that the voice cannot be played, and the browser gets the error to report. */
    async function defect() {
      URL.createObjectURL = function () { throw new Error("planted in the copy step"); };
      buttons[1].click();
      await until(secondAnswered, 5000);
      out.secondAfterPress = seen(buttons[1]);
      await until(function () { return unhandled.length > 0; }, 2000);
    }

    /* The audio becomes ready while the cursor stands in a field: the asked part does not start, and the next press
       starts it. */
    async function writing() {
      var field = document.getElementById("part-words-1");
      buttons[1].click();
      out.secondAtPress = seen(buttons[1]);
      field.focus();
      await until(secondAnswered, 5000);
      out.secondWhenReady = seen(buttons[1]);
      out.pausedWhenReady = voice.paused;
      out.startsWhenReady = starts.length;
      field.blur();
      buttons[1].click();
      out.timeAfterNextPress = await positionAtStart(0);
      out.secondWhileSpeaking = seen(buttons[1]);
    }

    var scenarios = { byPart: byPart, whileSpeaking: whileSpeaking, early: early, refused: refused, defect: defect, writing: writing };
    await scenarios[window.voiceScenario]();
    out.sourceScheme = voice.currentSrc.split(":")[0];
    out.unhandled = unhandled;
  } catch (e) { out.error = String(e && e.stack || e); }
  new Image().src = window.voiceReport + "?" + encodeURIComponent(JSON.stringify(out));
})();
