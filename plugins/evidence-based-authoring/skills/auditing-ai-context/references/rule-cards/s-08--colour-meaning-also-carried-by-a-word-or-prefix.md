---
title: Meaning that color carries is also carried by a word or a prefix
rule_id: S-08
applies_to_target: [answer, doc]
check_kind: mechanical
severity_default: medium
---

# Meaning that color carries is also carried by a word or a prefix

## Thesis
Where color marks a distinction — passing against failing, added against removed, one series against another — the same distinction is also available as text on the same row: a word, a prefix, or a symbol.

## Rationale
Color is not a channel every reader receives. The conformance criterion is normative and sits at the standard's lowest conformance level, Level A: "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element", with the associated technique "Ensuring that information conveyed by color differences is also available in text". A reader with a color-vision deficiency, a monochrome terminal, a transcript piped to a file, or a client that strips escape sequences receives the text and not the color, so a color-only distinction reaches that reader as no distinction at all. A second and weaker reason applies to shading and saturation alone: in a hypothesized ordering of elementary perceptual tasks by the accuracy with which quantities are extracted, shading and color saturation sit last of six.

## Example
```
bad:  a check list where only red and green separate the failing rows from the passing
good: "FAIL" and "PASS" printed on each row, with colour added on top
```

## Limits
Covers color used as the sole carrier of a distinction. Color layered on top of a word, prefix, or symbol is in scope to keep — the criterion governs information carried, not decoration. The second reason reaches shading and saturation only, and only as a hypothesis: color hue is excluded from that ordering as a categorical encoding, saturation was ranked but never shown to a subject, and neither may be cited for hue or as a measured result.

## Validator
Find every place a distinction rides on color alone: a diff-style block whose lines carry no `+`/`-` prefix, a status token that is colored but unlabeled — a colored dot or square standing for pass or fail in a table among them — a legend keyed by color name, a series identified only by its color. For each, check whether a word, prefix, or symbol repeats the distinction as text on the same row, and propose the missing token where it is absent.

## Patch output
When auditing an answer or a document where color is the only carrier of a distinction, emit one patch (`rule_id: S-08`, `location` set to the block and line hint, `current` = the color-only row, `proposed` = the same row with the word, prefix, or symbol added, severity medium). Presence or absence of a text token is decidable from the target itself, so no `needs_human` flag in the clear case.
