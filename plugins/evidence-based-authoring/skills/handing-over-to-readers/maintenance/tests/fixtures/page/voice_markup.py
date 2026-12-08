"""The markup of a built page's voice as its tests read it: the preload of the audio element, and what a part's
button shows. Both scripted readers, behaviour.js and voice.js, and both of their test modules take it from here."""
from __future__ import annotations

BUILT_PRELOAD = 'preload="metadata"'    # the attribute of the audio element in a built page

# The page reads this script before a scripted reader. Its function reports what the button of a part shows, as the
# record that button below builds for a test.
SEEN_SCRIPT = """window.partButtonSeen = function (b) {
  return { label: b.getAttribute("data-label"), playing: b.classList.contains("is-playing"), next: b.classList.contains("is-next") };
};"""


def with_preload(page: str, preload: str) -> str:
    """The text of the built page `page` with `preload` on its audio element; "none" stands for a browser that puts
    the load off until the reader acts. The built page carries its own preload exactly once."""
    found = page.count(BUILT_PRELOAD)
    if found != 1:
        raise ValueError(f"the built page holds {BUILT_PRELOAD} {found} times, not once")
    return page.replace(BUILT_PRELOAD, f'preload="{preload}"')


def button(label: str, *, playing: bool = False, marked_next: bool = False) -> dict[str, str | bool]:
    """What window.partButtonSeen reports of a button that shows `label`, drawn as playing or marked as the way on."""
    return {"label": label, "playing": playing, "next": marked_next}
