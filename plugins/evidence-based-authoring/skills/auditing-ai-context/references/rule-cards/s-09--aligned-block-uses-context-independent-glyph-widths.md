---
title: Inside an aligned block every glyph is one cell wide under the documented defaults of four terminals
rule_id: S-09
applies_to_target: [answer, doc]
check_kind: mechanical
severity_default: low
---

# Inside an aligned block every glyph is one cell wide under the documented defaults of four terminals

## Thesis
In a block whose columns are meant to line up — a table drawn with spaces, a tree, a box diagram, a bar row — use ASCII and the glyphs that the defaults of xterm, GNOME Terminal, WezTerm and Windows Terminal draw one cell wide, the box-drawing and block glyphs among them, and no emoji, no character followed by the emoji variation selector, and no wide or fullwidth character.

## Rationale
The width of a rendered column depends on the context the character is drawn in as well as on the character. The standard that classifies characters by width resolves them to two abstract widths, narrow and wide. It treats a neutral character as narrow, and leaves a large ambiguous class — most box-drawing and block glyphs, many arrows and dashes, and the Cyrillic alphabet among it — to context: "Ambiguous characters require additional information not contained in the character code to further resolve their width", and "If the context cannot be established reliably, they should be treated as narrow characters by default." The standard adds that its property "is not intended for use by modern terminal emulators without appropriate tailoring", so the terminal decides. xterm, GNOME Terminal, WezTerm and Windows Terminal document one cell as their default for an ambiguous character, two only under a setting meant for East Asian text. Wide and fullwidth characters resolve to the wide width, and emoji keep it: their "treatment as wide characters has been retained, and extended for consistency with emoji characters that lack a legacy encoding". A variation sequence can specify a width that differs from its base character's, so a one-cell symbol followed by the emoji selector may turn wide. None of the four terminals documents one cell for a wide character or an emoji. A block built from ASCII, box and block glyphs therefore lines up under the four documented defaults, while an emoji, a selector sequence or a wide or fullwidth character has no documented default that keeps it to one cell.

## Example
```
bad:  | done ✅ | 12 |    the emoji is wide (W), and no documented default gives it one cell
good: | done ✓  | 12 |    a one-cell glyph, or the word alone, holds the column
```

## Limits
Covers a block whose columns are meant to align; prose that reflows, and the same character outside an aligned block, are out of scope. The rule holds for the defaults that xterm, GNOME Terminal, WezTerm and Windows Terminal document; the defaults of other terminals were not opened. A terminal set to draw ambiguous characters wide — an opt-in meant for East Asian text, also reached through an East Asian font or a width library that follows an East Asian locale — widens the ambiguous box glyphs, arrows and dashes and the Cyrillic letters alike, and the rule does not cover that setting.

## Validator
For each aligned block, look for the characters that no documented default draws one cell wide: an emoji, a character followed by the emoji variation selector (U+FE0F), and a character of the class W or F in EastAsianWidth-18.0.0.txt, such as an ideograph, a Hangul letter or syllable (U+1100–U+115F, U+3131–U+318E, U+AC00–U+D7A3), the wavy dash U+3030 or a fullwidth Latin letter (U+FF21–U+FF3A). Flag each, and propose a one-cell glyph or the word it stands for. ASCII, the box-drawing and block glyphs (U+2500–U+259F), and the arrows, dashes and letters the file classes Na, N or A stay. Validator question: is every glyph in this block of the class Na, N or A, with no emoji and no emoji selector among them?

## Patch output
When auditing an aligned block that contains an emoji, an emoji-selector sequence or a wide or fullwidth character, emit one patch (`rule_id: S-09`, `location` set to the block and line hint, `current` = the offending line, `proposed` = the line with a one-cell glyph or the spelled-out word, severity low). Membership in the classes W and F and in the emoji set and the presence of the selector are decidable from the characters, so no `needs_human` flag.
