#!/usr/bin/env python3
r"""Report the British spellings in the lines a commit adds, or in named files, and rewrite them on request.

The repository's English text uses American spelling (ASD-STE100 rule 1.14). WORD_FAMILIES names
each British form with its American form by hand: whole words with their inflections, and only
where Merriam-Webster gives the American form first. A pair whose British form is also the first
American form ("dialogue", "analogue", "glamour") stays out, and so does a word that only looks
British ("programmer", "analyses" as the plural of "analysis", "cancellation"). The check matches a
British form as a whole word in lower case, with a capital first letter, or in capitals. --fix
writes the American form in the same case. A form in any other mix of cases is an identifier.

Usage:
  python3 check-spelling.py --staged [--root <repository>] [--kept]
  python3 check-spelling.py [--fix] [--kept] <file>...

--staged reports the British forms that the lines of the staged diff bring in. A form that a
removed line of the same hunk carries passes, so a commit that touches a line keeps the forms the
line already had, and it adds no new one. The check reads each staged file whole from the index
and the file it replaces whole from HEAD, so a fence or a string around a changed line counts. File
arguments report every British form of each file, and --fix rewrites each reported form in place.
--kept also prints each British form that the check leaves alone, with the reason. --root names
the repository whose index --staged reads, and it defaults to the directory of this script.

Prose. A Markdown or plain-text file is prose outside its fenced code blocks. In Python the
comments and the string literals are prose. In JavaScript, TypeScript, Go, Java and the other
C-like languages the // and /* */ comments and the string literals are prose, and in a shell,
YAML or TOML file the # comments and the quoted strings. In JSON the string values are prose and
the keys are not. In HTML the text outside tags is prose, with the comments and strings of its
script and style blocks. A string literal or a JSON value without white space is an identifier,
a key, a path or a slug. A file whose extension names none of these kinds is plain text.

Kept forms. Inside prose a British form keeps its spelling in these places:
  quoted      text inside quotation marks: straight ("…", '…'), curly (“…”, ‘…’) or angle («…»),
              and a cell of a Markdown table column headed Quote, Quotation, Excerpt or Verbatim
  code        an inline code span, an HTML tag, and every part of a source file that is not prose
  identifier  a URL, the target of a Markdown link, a path, a file name, a dotted name, a
              command-line option, a rule id such as R-11, a slug of four parts or more, the
              bold id that opens a rule line of a provenance map or a list of hypotheses, and a
              word of a comment or docstring that is also a name in the code of its file
  name        a form with a capital first letter that does not open a sentence, a line, a list
              item or a table cell: a proper name or a title ("Behavioural Insights Team")
  source      every form of a citations.json, which quotes its sources, and of a file under an
              evals/ directory: the cases, fixtures, prompts, graders and recorded runs of an
              evaluation reproduce a measured result together, so a change to one of them is a
              new evaluation

Output. One line per finding goes to stdout, `<path>:<line>:<column>: <British> -> <American>`,
then a count line. Under --fix each finding line ends with ` (fixed)`. Under --kept a kept form
prints as `<path>:<line>:<column>: <British> kept: <reason>`. Errors go to stderr. The check reads
the named files and, under --staged, the index and the staged diff of git. It writes only the
named files under --fix, opens no network connection and uses the standard library alone.

Exit status: 0 when no British form is reported or --fix rewrote every one, 1 with one line per
finding, 2 when the check cannot run. It cannot run when git fails, when a file cannot be read or
written, or when the arguments give neither --staged nor a file, or both.
"""
from __future__ import annotations

import argparse
import bisect
import io
import re
import subprocess
import sys
import tokenize
from collections import Counter
from pathlib import Path, PurePosixPath
from typing import Iterator, NamedTuple

PROG = "check-spelling"

# One family a tuple: the British stem, the American stem and the suffixes that make whole words
# of both ("-" stands for the stem alone). Merriam-Webster gives the American form first. A suffix
# that would make another word of the British stem stays out: "analys" takes no "es", since
# "analyses" is also the plural of "analysis", and "emphasis" takes no "-". Each stem is a string
# without white space, which this check reads as an identifier, so the list keeps its own spelling.
# check_record.py and check_coverage.py of the scientific-method skill parse this tuple as a literal,
# without running this file, and count a line respelled by it as unchanged: it stays a literal of
# three strings per family.
WORD_FAMILIES = (
    # -our -> -or
    ("behaviour", "behavior", "- s al ally"),
    ("misbehaviour", "misbehavior", "- s"),
    ("colour", "color", "- s ed ing ful less ation"),
    ("discolour", "discolor", "- s ed ing"),
    ("favour", "favor", "- s ed ing able ably ite ites itism"),
    ("unfavourable", "unfavorable", "-"),
    ("unfavourably", "unfavorably", "-"),
    ("disfavour", "disfavor", "-"),
    ("flavour", "flavor", "- s ed ing less"),
    ("honour", "honor", "- s ed ing able ably"),
    ("dishonour", "dishonor", "- s ed ing"),
    ("humour", "humor", "- s ed ing"),
    ("labour", "labor", "- s ed ing er ers"),
    ("neighbour", "neighbor", "- s ing hood hoods ly"),
    ("rigour", "rigor", "-"),
    ("vigour", "vigor", "-"),
    ("endeavour", "endeavor", "- s ed ing"),
    ("harbour", "harbor", "- s ed ing"),
    ("rumour", "rumor", "- s ed"),
    ("vapour", "vapor", "- s"),
    ("armour", "armor", "- ed"),
    ("odour", "odor", "- s less"),
    ("savour", "savor", "- s ed ing y"),
    ("tumour", "tumor", "- s"),
    ("candour", "candor", "-"),
    ("clamour", "clamor", "- s ed ing"),
    ("fervour", "fervor", "-"),
    ("splendour", "splendor", "-"),
    ("valour", "valor", "-"),
    ("saviour", "savior", "- s"),
    ("demeanour", "demeanor", "-"),
    ("ardour", "ardor", "-"),
    ("rancour", "rancor", "-"),
    ("parlour", "parlor", "- s"),

    # -ise -> -ize
    ("amortis", "amortiz", "e es ed ing ation"),
    ("analogis", "analogiz", "e es ed ing er"),
    ("anonymis", "anonymiz", "e es ed ing ation"),
    ("apologis", "apologiz", "e es ed ing"),
    ("authoris", "authoriz", "e es ed ing ation ations"),
    ("unauthoris", "unauthoriz", "ed"),
    ("capitalis", "capitaliz", "e es ed ing ation"),
    ("categoris", "categoriz", "e es ed ing er ers ation ations"),
    ("centralis", "centraliz", "e es ed ing ation"),
    ("decentralis", "decentraliz", "e es ed ing ation"),
    ("characteris", "characteriz", "e es ed ing ation ations"),
    ("civilis", "civiliz", "e ed ation ations ational"),
    ("commercialis", "commercializ", "e es ed ing ation"),
    ("conceptualis", "conceptualiz", "e es ed ing ation ations"),
    ("containeris", "containeriz", "e es ed ing ation"),
    ("contextualis", "contextualiz", "e es ed ing ation"),
    ("criticis", "criticiz", "e es ed ing"),
    ("customis", "customiz", "e es ed ing able ation ations"),
    ("delocalis", "delocaliz", "e es ed ing ation"),
    ("deserialis", "deserializ", "e es ed ing er ers ation"),
    ("destabilis", "destabiliz", "e es ed ing ation"),
    ("desynchronis", "desynchroniz", "e es ed ing ation"),
    ("digitis", "digitiz", "e es ed ing ation"),
    ("emphasis", "emphasiz", "e es ed ing"),
    ("externalis", "externaliz", "e es ed ing ation"),
    ("finalis", "finaliz", "e es ed ing ation"),
    ("formalis", "formaliz", "e es ed ing ation ations"),
    ("autoformalis", "autoformaliz", "ation"),
    ("generalis", "generaliz", "e es ed ing able ation ations"),
    ("globalis", "globaliz", "e es ed ing ation"),
    ("harmonis", "harmoniz", "e es ed ing ation"),
    ("homogenis", "homogeniz", "e es ed ing ation"),
    ("hypothesis", "hypothesiz", "e es ed ing"),
    ("idealis", "idealiz", "e es ed ing ation"),
    ("industrialis", "industrializ", "e es ed ing ation"),
    ("initialis", "initializ", "e es ed ing er ers ation ations"),
    ("institutionalis", "institutionaliz", "e es ed ing ation"),
    ("internalis", "internaliz", "e es ed ing ation"),
    ("itemis", "itemiz", "e es ed ing"),
    ("jeopardis", "jeopardiz", "e es ed ing"),
    ("legitimis", "legitimiz", "e es ed ing"),
    ("linearis", "lineariz", "e es ed ing ation"),
    ("localis", "localiz", "e es ed ing ation ations"),
    ("marginalis", "marginaliz", "e es ed ing ation"),
    ("materialis", "materializ", "e es ed ing"),
    ("maximis", "maximiz", "e es ed ing ation"),
    ("mechanis", "mechaniz", "e es ed ing ation"),
    ("memois", "memoiz", "e es ed ing ation"),
    ("memoris", "memoriz", "e es ed ing ation"),
    ("minimis", "minimiz", "e es ed ing ation"),
    ("unminimis", "unminimiz", "ed"),
    ("mobilis", "mobiliz", "e es ed ing ation"),
    ("modernis", "moderniz", "e es ed ing ation"),
    ("modularis", "modulariz", "e es ed ing ation"),
    ("remodularis", "remodulariz", "ation"),
    ("moralis", "moraliz", "e es ed ing"),
    ("neutralis", "neutraliz", "e es ed ing ation"),
    ("nominalis", "nominaliz", "e es ed ing ation ations"),
    ("normalis", "normaliz", "e es ed ing er ers ation ations"),
    ("operationalis", "operationaliz", "e es ed ing ation"),
    ("optimis", "optimiz", "e es ed ing er ers able ation ations"),
    ("organis", "organiz", "e es ed ing er ers ation ations ational ationally"),
    ("disorganis", "disorganiz", "ed"),
    ("reorganis", "reorganiz", "e es ed ing ation"),
    ("parallelis", "paralleliz", "e es ed ing ation"),
    ("parameteris", "parameteriz", "e es ed ing ation"),
    ("parenthesis", "parenthesiz", "e ed"),
    ("unparenthesis", "unparenthesiz", "ed"),
    ("penalis", "penaliz", "e es ed ing"),
    ("personalis", "personaliz", "e es ed ing ation"),
    ("plagiaris", "plagiariz", "e es ed ing"),
    ("polaris", "polariz", "e es ed ing ation"),
    ("prioritis", "prioritiz", "e es ed ing ation"),
    ("publicis", "publiciz", "e es ed ing"),
    ("randomis", "randomiz", "e es ed ing er ation ations"),
    ("rationalis", "rationaliz", "e es ed ing ation"),
    ("realis", "realiz", "e es ed ing able ation"),
    ("recognis", "recogniz", "e es ed ing able ably"),
    ("unrecognis", "unrecogniz", "ed able"),
    ("regionalis", "regionaliz", "ation"),
    ("sanitis", "sanitiz", "e es ed ing er ation"),
    ("scrutinis", "scrutiniz", "e es ed ing"),
    ("sensitis", "sensitiz", "e es ed ing ation"),
    ("serialis", "serializ", "e es ed ing er ers able ation ations"),
    ("specialis", "specializ", "e es ed ing ation ations"),
    ("stabilis", "stabiliz", "e es ed ing er ers ation"),
    ("standardis", "standardiz", "e es ed ing ation ations"),
    ("unstandardis", "unstandardiz", "ed"),
    ("summaris", "summariz", "e es ed ing er ers ation ations"),
    ("symbolis", "symboliz", "e es ed ing"),
    ("sympathis", "sympathiz", "e es ed ing"),
    ("synchronis", "synchroniz", "e es ed ing ation"),
    ("unsynchronis", "unsynchroniz", "ed"),
    ("synthesis", "synthesiz", "e es ed ing er ers"),
    ("theoris", "theoriz", "e es ed ing"),
    ("tokenis", "tokeniz", "e es ed ing er ers ation"),
    ("trivialis", "trivializ", "e es ed ing"),
    ("utilis", "utiliz", "e es ed ing ation"),
    ("verbalis", "verbaliz", "e es ed ing ation"),
    ("virtualis", "virtualiz", "e es ed ing ation"),
    ("visualis", "visualiz", "e es ed ing er ation ations"),
    ("vectoris", "vectoriz", "e es ed ing ation"),

    # -yse -> -yze
    ("analys", "analyz", "e ed ing er ers"),
    ("reanalys", "reanalyz", "e ed ing"),
    ("unanalys", "unanalyz", "ed"),
    ("paralys", "paralyz", "e ed ing"),
    ("catalys", "catalyz", "e ed ing"),

    # a doubled l before -ed, -ing, -er -> one l (the ASD-STE100 dictionary: CANCELED, REFUELED)
    ("labell", "label", "ed ing er ers"),
    ("unlabell", "unlabel", "ed"),
    ("mislabell", "mislabel", "ed ing"),
    ("relabell", "relabel", "ed ing"),
    ("cancell", "cancel", "ed ing"),
    ("signall", "signal", "ed ing"),
    ("modell", "model", "ed ing er ers"),
    ("remodell", "remodel", "ed ing"),
    ("levell", "level", "ed ing"),
    ("totall", "total", "ed ing"),
    ("equall", "equal", "ed ing"),
    ("travell", "travel", "ed ing er ers"),
    ("channell", "channel", "ed ing"),
    ("fuell", "fuel", "ed ing"),
    ("refuell", "refuel", "ed ing"),
    ("diall", "dial", "ed ing"),
    ("marshall", "marshal", "ed ing"),
    ("unravell", "unravel", "ed ing"),
    ("tunnell", "tunnel", "ed ing"),
    ("panell", "panel", "ed ing"),
    ("rivall", "rival", "ed ing"),
    ("counsell", "counsel", "ed ing or ors"),

    # one l -> a doubled l
    ("fulfil", "fulfill", "- s"),
    ("fulfilment", "fulfillment", "- s"),
    ("enrol", "enroll", "- s"),
    ("enrolment", "enrollment", "- s"),
    ("instil", "instill", "- s"),
    ("distil", "distill", "- s"),
    ("skilful", "skillful", "- ly"),
    ("wilful", "willful", "- ly"),
    ("instalment", "installment", "- s"),

    # -re -> -er
    ("centre", "center", "- s"),
    ("centred", "centered", "-"),
    ("centring", "centering", "-"),
    ("metre", "meter", "- s"),
    ("kilometre", "kilometer", "- s"),
    ("centimetre", "centimeter", "- s"),
    ("millimetre", "millimeter", "- s"),
    ("litre", "liter", "- s"),
    ("fibre", "fiber", "- s"),
    ("theatre", "theater", "- s"),
    ("calibre", "caliber", "-"),
    ("sombre", "somber", "-"),
    ("spectre", "specter", "- s"),
    ("lustre", "luster", "-"),
    ("meagre", "meager", "-"),
    ("sabre", "saber", "- s"),
    ("manoeuvre", "maneuver", "- s"),
    ("manoeuvred", "maneuvered", "-"),
    ("manoeuvring", "maneuvering", "-"),
    ("manoeuvrable", "maneuverable", "-"),

    # -ence -> -ense. "licence" is the British noun, "license" the American noun and verb.
    ("defence", "defense", "- s less"),
    ("offence", "offense", "- s"),
    ("pretence", "pretense", "- s"),
    ("licence", "license", "- s"),

    # -ogue -> -og
    ("catalogue", "catalog", "- s"),
    ("catalogued", "cataloged", "-"),
    ("cataloguing", "cataloging", "-"),

    # single words
    ("judgement", "judgment", "- s al ally"),
    ("acknowledgement", "acknowledgment", "- s"),
    ("ageing", "aging", "-"),
    ("artefact", "artifact", "- s"),
    ("sceptic", "skeptic", "- s al ally ism"),
    ("grey", "gray", "- s ed ing ish ness"),
    ("programme", "program", "- s"),
    ("focussed", "focused", "-"),
    ("focussing", "focusing", "-"),
    ("focusses", "focuses", "-"),
    ("benefitted", "benefited", "-"),
    ("benefitting", "benefiting", "-"),
    ("practis", "practic", "e es ed ing"),
    ("mould", "mold", "- s ed ing y"),
    ("plough", "plow", "- s ed ing"),
    ("aluminium", "aluminum", "-"),
    ("tyre", "tire", "- s"),
    ("enqui", "inqui", "re res red ring ry ries"),
    ("despatch", "dispatch", "- es ed ing"),
    ("paediatric", "pediatric", "- s"),
    ("paediatrician", "pediatrician", "- s"),
    ("speciality", "specialty", "-"),
    ("specialities", "specialties", "-"),
)

# The provenance maps and lists of hypotheses, and the id that opens a rule line of one: the
# pattern check_record.py reads rule lines by.
MAP_NAMES = re.compile(r"(?:.*provenance.*|pending-evidence.*)\.md")
RULE_ID = re.compile(r"- \*\*[^*]+\*\*")

PYTHON = {".py", ".pyi"}
JSON = {".json"}
HTML = {".html", ".htm"}
C_LIKE = {".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".go", ".java", ".kt", ".kts", ".rs", ".swift",
          ".c", ".h", ".cc", ".cpp", ".hpp", ".cs", ".scala", ".gradle", ".css", ".scss"}
HASH = {".sh", ".bash", ".zsh", ".yml", ".yaml", ".toml", ".conf", ".cfg", ".ini", ".properties"}

QUOTED, CODE, IDENTIFIER, NAME, SOURCE = "quoted", "code", "identifier", "name", "source"

FENCE = re.compile(r"[ \t>]*(`{3,}|~{3,})")
CODE_SPAN = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1(?!`)")
HTML_TAG = re.compile(r"</?[A-Za-z][A-Za-z0-9:-]*(?:\s[^<>]*)?/?>")
URL = re.compile(r"(?:\b(?:https?|ftp|file)://|\bwww\.|\bmailto:)[^\s<>\"'`)\]]*")
LINK_TARGET = re.compile(r"\]\([^)\s]*(?:\s+\"[^\"]*\")?\)|^\s*\[[^\]]+\]:\s+\S+")
TOKEN = re.compile(r"\S+")
TOKEN_EDGE = ".,;:!?()[]{}<>\"'“”‘’«»*_|"
# A token is a path, a file name, a dotted name, an option or another identifier when it starts
# with one of these, holds one of these inside, or is a slash path of the shapes below.
TOKEN_START = re.compile(r"(?:\.{0,2}/|~|\$|%|@|#|-{1,2}[A-Za-z])")
TOKEN_INSIDE = re.compile(r"\w\.\w|--|=|::|[{}<>*\\]|\w:\w")
# A call such as normalise() names a function, also when the token ends in its parentheses.
CALL = re.compile(r"\w\(")
# A record or rule id such as H-held-colour-one-marking or R-11, and a slug of four parts or more.
ID_SHAPE = re.compile(r"[A-Z]{1,6}-|(?:[^-]+-){3}[^-]")
SLASH_PATH = re.compile(r".*/.*/|.*\w\.\w|.*/[^/]*[-_.]|[^/]*[-_.][^/]*/")
SENTENCE_END = ".!?:;|)]"
SENTENCE_LEAD = " \t*_#>+-–—([{\"'“‘«"


class InputError(Exception):
    """The check cannot run on its input. The message names that input and goes to stderr."""


class Hit(NamedTuple):
    label: str
    line: int
    column: int
    start: int
    word: str
    american: str
    kept: str | None


def word_list(families: tuple[tuple[str, str, str], ...] = WORD_FAMILIES) -> dict[str, str]:
    """Every British form in lower case with its American form, expanded from the families."""
    words = {}
    for british, american, suffixes in families:
        for suffix in suffixes.split():
            suffix = "" if suffix == "-" else suffix
            words[british + suffix] = american + suffix
    return words


WORDS = word_list()
# A word of letters alone, looked up in WORDS: one pass of this pattern is far faster than one
# pattern of every British form.
LETTERS = re.compile(r"\b[A-Za-z]{3,}\b")


def british_words(text: str) -> list[re.Match]:
    return [match for match in LETTERS.finditer(text) if match.group().lower() in WORDS]


def american(word: str) -> str | None:
    """The American form of a British form in its case, or None for a mix of cases, an identifier."""
    form = WORDS[word.lower()]
    if word.islower():
        return form
    if word.isupper():
        return form.upper()
    if word[0].isupper() and word[1:].islower():
        return form[0].upper() + form[1:]
    return None


# ---- the prose of a file: fragments of one line each, everything else is code ------------------

class Fragment(NamedTuple):
    """A piece of prose on one line: [start, end) of the file's text. A note is a comment or a
    docstring, which may name an identifier of its file. A string literal is output, not a note."""
    start: int
    end: int
    note: bool = False


def line_fragments(text: str, start: int, end: int, note: bool = False) -> Iterator[Fragment]:
    """The part of [start, end) on each line, split at every newline."""
    while start < end:
        newline = text.find("\n", start, end)
        stop = end if newline < 0 else newline
        if stop > start:
            yield Fragment(start, stop, note)
        start = stop + 1


def markdown_fragments(text: str) -> Iterator[Fragment]:
    """Every line outside a fenced code block."""
    fence = None
    offset = 0
    for number, line in enumerate(text.split("\n"), 1):
        opening = FENCE.match(line)
        if fence is not None:
            if opening and opening.group(1)[0] == fence[0] and len(opening.group(1)) >= len(fence) \
                    and not line[opening.end():].strip():
                fence = None
        elif opening and not (opening.group(1)[0] == "`" and "`" in line[opening.end():]):
            fence = opening.group(1)
        elif line:
            yield Fragment(offset, offset + len(line))
        offset += len(line) + 1


# A Markdown table column of this name holds the words of a source, as the Quote column of a research
# note's table does.
QUOTE_COLUMN = re.compile(r"(?i)quotes?|quotation|excerpt|.*\bverbatim\b.*")
TABLE_SEPARATOR = re.compile(r"\s*\|?(\s*:?-+:?\s*\|)+\s*(:?-+:?\s*)?$")
CELL_BORDER = re.compile(r"(?<!\\)\|")


def cell_spans(line: str) -> list[tuple[int, int]]:
    """The spans of the cells of a table row, between its unescaped pipes."""
    borders = [match.start() for match in CELL_BORDER.finditer(line)]
    if not line.lstrip().startswith("|"):
        borders.insert(0, -1)
    if not line.rstrip().endswith("|"):
        borders.append(len(line))
    return [(start + 1, end) for start, end in zip(borders, borders[1:])]


def table_quotes(text: str) -> list[tuple[int, int]]:
    """The spans of the cells under a table header named Quote, Excerpt or Verbatim."""
    spans, offset, columns = [], 0, None
    lines = text.split("\n")
    for index, line in enumerate(lines):
        if columns is not None and not line.lstrip().startswith("|"):
            columns = None
        if columns is not None:
            cells = cell_spans(line)
            spans += [(offset + cells[k][0], offset + cells[k][1]) for k in columns if k < len(cells)]
        elif line.lstrip().startswith("|") and index + 1 < len(lines) and TABLE_SEPARATOR.match(lines[index + 1]):
            named = [k for k, (a, b) in enumerate(cell_spans(line)) if QUOTE_COLUMN.fullmatch(line[a:b].strip())]
            columns = named or None
        offset += len(line) + 1
    return spans


def python_fragments(text: str) -> list[Fragment] | None:
    """The comments, the docstrings and the strings that hold white space, or None when Python cannot
    read the text. A docstring is a string that stands alone as a statement."""
    starts = [0]
    for line in text.split("\n"):
        starts.append(starts[-1] + len(line) + 1)

    def at(position: tuple[int, int]) -> int:
        return starts[position[0] - 1] + position[1]

    try:
        tokens = [token for token in tokenize.generate_tokens(io.StringIO(text).readline)
                  if token.type != tokenize.NL]
    except (tokenize.TokenError, SyntaxError, IndentationError):
        return None
    significant = [token for token in tokens if token.type != tokenize.COMMENT]
    following = {id(token): significant[index + 1].type if index + 1 < len(significant) else None
                 for index, token in enumerate(significant)}
    statement_start = (None, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENCODING)
    fragments, previous = [], None
    for token in tokens:
        name = tokenize.tok_name[token.type]
        begin, end = at(token.start), at(token.end)
        if name == "COMMENT":
            fragments += line_fragments(text, begin + 1, end, note=True)
            continue
        if name == "STRING":
            body = re.match(r"(?is)[a-z]*('\'\'|\"\"\"|'|\")", token.string)
            inner_start, inner_end = begin + body.end(), end - len(body.group(1))
            docstring = previous in statement_start and following[id(token)] in (tokenize.NEWLINE, tokenize.ENDMARKER)
            if docstring or re.search(r"\s", text[inner_start:inner_end]):
                fragments += line_fragments(text, inner_start, inner_end, note=docstring)
        elif name in ("FSTRING_MIDDLE", "TSTRING_MIDDLE") and re.search(r"\s", token.string):
            fragments += line_fragments(text, begin, end)
        previous = token.type
    return fragments


def lexed_fragments(text: str, comments: tuple[str, ...], block: bool, quotes: str,
                    offset: int = 0) -> list[Fragment]:
    """The comments, and the strings that hold white space, of a C-like or #-comment language."""
    fragments = []
    i, size = 0, len(text)
    while i < size:
        char = text[i]
        if block and text.startswith("/*", i):
            end = text.find("*/", i + 2)
            end = size if end < 0 else end
            fragments += line_fragments(text, i + 2, end, note=True)
            i = end + 2
        elif any(text.startswith(mark, i) for mark in comments) and (
                comments != ("#",) or i == 0 or text[i - 1] in " \t\n"):
            end = text.find("\n", i)
            end = size if end < 0 else end
            fragments += line_fragments(text, i + 1, end, note=True)
            i = end
        elif char in quotes:
            j = i + 1
            while j < size and text[j] != char and (char == "`" or text[j] != "\n"):
                j += 2 if text[j] == "\\" else 1
            if re.search(r"\s", text[i + 1:j]):
                fragments += line_fragments(text, i + 1, min(j, size))
            i = j + 1
        else:
            i += 1
    return [Fragment(f.start + offset, f.end + offset, f.note) for f in fragments]


def json_fragments(text: str) -> list[Fragment]:
    """The string values that hold white space, without the keys."""
    fragments = []
    for match in re.finditer(r'"((?:[^"\\\n]|\\.)*)"(\s*:)?', text):
        if match.group(2) is None and re.search(r"\s|\\[nt]", match.group(1)):
            fragments += line_fragments(text, *match.span(1))
    return fragments


def html_fragments(text: str) -> list[Fragment]:
    """The text outside pre and code, with the comments and strings of script and style blocks."""
    fragments, offset = [], 0
    for block in re.finditer(r"(?is)<(script|style|pre|code)\b[^>]*>(.*?)</\1\s*>", text):
        fragments += line_fragments(text, offset, block.start())
        if block.group(1).lower() in ("script", "style"):
            fragments += lexed_fragments(block.group(2), ("//",), True, "'\"`", offset=block.start(2))
        offset = block.end()
    fragments += line_fragments(text, offset, len(text))
    return fragments


def kind_of(path: str, text: str) -> str:
    suffix = PurePosixPath(path).suffix.lower()
    if suffix in PYTHON or (not suffix and re.match(r"#!.*python", text)):
        return "python"
    if suffix in JSON:
        return "json"
    if suffix in HTML:
        return "html"
    if suffix in C_LIKE:
        return "c"
    if suffix in HASH or (not suffix and text.startswith("#!")):
        return "hash"
    return "text"


def fragments_of(kind: str, text: str) -> list[Fragment]:
    if kind == "python":
        found = python_fragments(text)
        return found if found is not None else lexed_fragments(text, ("#",), False, "'\"")
    if kind == "json":
        return json_fragments(text)
    if kind == "html":
        return html_fragments(text)
    if kind == "c":
        return lexed_fragments(text, ("//",), True, "'\"`")
    if kind == "hash":
        return lexed_fragments(text, ("#",), False, "'\"")
    return list(markdown_fragments(text))


# ---- what keeps its spelling inside one fragment ------------------------------------------------

def unescaped(fragment: str) -> str:
    """The fragment with each backslash escape blanked out, of the same length, so that a quote
    escaped inside a string literal reads as a quote and a word after \\n starts a word."""
    return re.sub(r"\\(.)", lambda m: " " + (m.group(1) if m.group(1) in "\"'`" else " "), fragment)


def quote_spans(text: str) -> list[tuple[int, int]]:
    """The spans inside quotation marks, marks included: straight, curly and angle quotes.

    A straight opening mark follows the line start, white space or an opening bracket and precedes
    a character that is no space. A straight closing mark follows a character that is no space and
    precedes the end, white space or punctuation. An apostrophe inside a word opens and closes
    nothing. A double or angle quote left open runs to the end of the fragment, and a closing one
    with no opening mark before it closes a quote that began on an earlier line.
    """
    spans, i, size = [], 0, len(text)
    opener_before = " \t([{<—–-/\0"

    def opens(k: int) -> bool:
        return (k == 0 or text[k - 1] in opener_before) and k + 1 < size and not text[k + 1].isspace()

    def closes(k: int) -> bool:
        return k > 0 and not text[k - 1].isspace() and (k + 1 == size or not text[k + 1].isalnum())

    open_at, closer = None, None
    while i < size:
        char = text[i]
        if open_at is None:
            if char == "“" or char == "«" or char == "‘" or (char in "\"'" and opens(i)):
                open_at, closer = i, {"“": "”", "«": "»", "‘": "’"}.get(char, char)
            elif char in "”»" or (char == '"' and closes(i)):
                spans = [(0, i + 1)]
        elif char == closer and (closer not in "'’\"" or closes(i)):
            spans.append((open_at, i + 1))
            open_at = None
        i += 1
    if open_at is not None and closer not in "'’":
        spans.append((open_at, size))
    return spans


def token_spans(text: str) -> list[tuple[int, int]]:
    """The spans of the paths, file names, dotted names, options and other identifiers."""
    spans = []
    for token in TOKEN.finditer(text):
        word = token.group()
        core = word.strip(TOKEN_EDGE)
        if not core:
            continue
        if TOKEN_START.match(core) or TOKEN_INSIDE.search(core) or CALL.search(word) or ID_SHAPE.match(core) \
                or ("/" in core and SLASH_PATH.match(core)):
            spans.append(token.span())
    return spans


def fragment_mask(fragment: str, escapes: bool) -> list[tuple[int, int, str]]:
    """The spans of a prose fragment that keep their spelling, each with its reason. escapes says
    that the fragment lies in a string literal or a comment of code, where a backslash escapes."""
    text = unescaped(fragment) if escapes else fragment
    spans = [(m.start(), m.end(), CODE) for m in CODE_SPAN.finditer(text)]
    spans += [(m.start(), m.end(), CODE) for m in HTML_TAG.finditer(text)]
    spans += [(m.start(), m.end(), IDENTIFIER) for m in URL.finditer(text)]
    spans += [(m.start(), m.end(), IDENTIFIER) for m in LINK_TARGET.finditer(text)]
    blanked = list(text)
    for start, end, _ in spans:
        blanked[start:end] = "\0" * (end - start)
    blanked = "".join(blanked)
    spans += [(start, end, QUOTED) for start, end in quote_spans(blanked)]
    spans += [(start, end, IDENTIFIER) for start, end in token_spans(blanked)]
    return spans


def opens_sentence(before: str) -> bool:
    """Whether a word after this text of its fragment opens a sentence, a line, an item or a cell."""
    rest = before.rstrip(SENTENCE_LEAD)
    return not rest or rest[-1] in SENTENCE_END


# ---- scanning -----------------------------------------------------------------------------------

# A name of the code: an identifier, or a string without white space such as a key, an id or a
# slug. A part of a dotted name or a path is no name of its own.
CODE_NAME = re.compile(r"(?<![\w./-])[A-Za-z_][\w-]*\w(?![\w-]|/|\.\w)")
NAME_CHARS = re.compile(r"[\w-]*")


def code_names(text: str, fragments: list[Fragment]) -> set[str]:
    """The names the code of a source file holds outside its comments and its prose strings."""
    names, offset = set(), 0
    for fragment in fragments + [Fragment(len(text), len(text))]:
        names.update(CODE_NAME.findall(text[offset:fragment.start]))
        offset = max(offset, fragment.end)
    return names


def enclosing_name(text: str, start: int, end: int) -> str:
    """The run of word characters and hyphens around [start, end)."""
    while start > 0 and (text[start - 1].isalnum() or text[start - 1] in "_-"):
        start -= 1
    return text[start:end] + NAME_CHARS.match(text, end).group()


def kept_path(path: str) -> bool:
    """Whether the file at path keeps its spelling whole: a citations.json or a file under evals/."""
    parts = PurePosixPath(path).parts
    return bool(parts) and (parts[-1] == "citations.json" or "evals" in parts[:-1])


def rule_ids(path: str, text: str) -> dict[int, int]:
    """The end column of the id that opens each rule line of a map, by line number from 1."""
    if not MAP_NAMES.fullmatch(PurePosixPath(path).name):
        return {}
    return {number: match.end() for number, line in enumerate(text.split("\n"), 1)
            if (match := RULE_ID.match(line))}


def scan(path: str, text: str, label: str | None = None) -> list[Hit]:
    """Every British form of the text with the reason it keeps its spelling, None when it is reported."""
    label = label if label is not None else path
    matches = british_words(text)
    if not matches:
        return []
    line_starts = [0] + [m.end() for m in re.finditer("\n", text)]
    ids = rule_ids(path, text)
    whole = SOURCE if kept_path(path) else None
    kind = kind_of(path, text)
    fragments = [] if whole else sorted(fragments_of(kind, text))
    starts = [fragment.start for fragment in fragments]
    masks: dict[int, list[tuple[int, int, str]]] = {}
    names = code_names(text, fragments) if kind in ("python", "c", "hash", "html") else set()
    quoted_cells = table_quotes(text) if kind == "text" else []
    hits = []
    for match in matches:
        word = match.group()
        line = bisect.bisect_right(line_starts, match.start())
        column = match.start() - line_starts[line - 1] + 1
        form = american(word)
        reason = whole
        if reason is None and form is None:
            reason = IDENTIFIER
        if reason is None and column <= ids.get(line, 0):
            reason = IDENTIFIER
        if reason is None and any(a <= match.start() < b for a, b in quoted_cells):
            reason = QUOTED
        if reason is None:
            index = bisect.bisect_right(starts, match.start()) - 1
            if index < 0 or match.end() > fragments[index].end:
                reason = CODE
            else:
                fragment = fragments[index]
                if index not in masks:
                    masks[index] = fragment_mask(text[fragment.start:fragment.end], kind != "text")
                local_start, local_end = match.start() - fragment.start, match.end() - fragment.start
                reason = next((why for s, e, why in masks[index] if s < local_end and local_start < e), None)
                if reason is None and fragment.note and enclosing_name(text, match.start(), match.end()) in names:
                    reason = IDENTIFIER
                if reason is None and word[0].isupper() and not word.isupper() \
                        and not opens_sentence(text[fragment.start:match.start()]):
                    reason = NAME
        hits.append(Hit(label, line, column, match.start(), word, form or WORDS[word.lower()], reason))
    return hits


def fix(text: str, hits: list[Hit]) -> str:
    """The text with each reported British form replaced by its American form."""
    for hit in sorted((h for h in hits if h.kept is None), key=lambda h: h.start, reverse=True):
        text = text[:hit.start] + hit.american + text[hit.start + len(hit.word):]
    return text


# ---- input --------------------------------------------------------------------------------------

def read_text(path: str) -> str | None:
    """The text of the file at path, None for a binary file. Raises InputError when it cannot be read."""
    try:
        data = Path(path).read_bytes()
    except OSError as err:
        raise InputError(f"{path}: cannot read: {err.strerror or err}") from err
    if b"\0" in data:
        return None
    return data.decode("utf-8", errors="replace")


def git(root: Path, *args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["git", "--no-pager", "-C", str(root), *args], capture_output=True)
    except OSError as err:
        raise InputError(f"cannot run git: {err.strerror or err}") from err


def git_out(root: Path, *args: str) -> bytes:
    run = git(root, *args)
    if run.returncode != 0:
        detail = run.stderr.decode("utf-8", errors="replace").strip()
        raise InputError(f"git {' '.join(args)} failed" + (f": {detail}" if detail else ""))
    return run.stdout


STAGED_DIFF = ("-c", "core.quotePath=false", "diff", "--cached", "-U0", "--no-color", "--no-ext-diff",
               "--no-textconv", "--src-prefix=a/", "--dst-prefix=b/", "--diff-filter=ACMR")
HUNK = re.compile(rb"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def staged_path(name: bytes, prefix: bytes = b"b/") -> str | None:
    """The path a +++ or --- header names, as git prints it: the prefix and the tab git appends to a
    path with a space removed. A path git quotes keeps its quotes. /dev/null names no path."""
    name = name.removesuffix(b"\t")
    if name == b"/dev/null":
        return None
    quoted = b'"' + prefix
    name = b'"' + name.removeprefix(quoted) if name.startswith(quoted) else name.removeprefix(prefix)
    return name.decode("utf-8", errors="replace")


class Hunk(NamedTuple):
    removed: range
    added: range


class Change(NamedTuple):
    old_path: str | None
    hunks: list[Hunk]


def staged_changes(root: Path) -> dict[str, Change]:
    """The hunks of the staged diff by root-relative path, with the path the file had in HEAD. A
    file git reports as binary has no hunk and adds no line."""
    # Outside a repository git diff falls back to comparing two paths, and rev-parse fails first.
    git_out(root, "rev-parse", "--git-dir")
    changes: dict[str, Change] = {}
    old_path = path = None
    for raw in git_out(root, *STAGED_DIFF).split(b"\n"):
        if raw.startswith(b"--- "):
            old_path = staged_path(raw[4:], b"a/")
        elif raw.startswith(b"+++ "):
            path = staged_path(raw[4:])
        elif raw.startswith(b"diff --git "):
            old_path = path = None
        else:
            hunk = HUNK.match(raw)
            if hunk and path is not None:
                old, old_count, new, new_count = (int(hunk.group(1)), int(hunk.group(2) or 1),
                                                  int(hunk.group(3)), int(hunk.group(4) or 1))
                change = changes.setdefault(path, Change(old_path, []))
                change.hunks.append(Hunk(range(old, old + old_count), range(new, new + new_count)))
    return changes


def head_text(root: Path, path: str | None) -> str | None:
    """The text of the file at path in HEAD; None for no path, no HEAD or a binary file."""
    if path is None:
        return None
    run = git(root, "show", f"HEAD:{path}")
    if run.returncode != 0 or b"\0" in run.stdout:
        return None
    return run.stdout.decode("utf-8", errors="replace")


def brought_in(new_hits: list[Hit], old_hits: list[Hit], hunk: Hunk) -> list[Hit]:
    """The hits on the added lines of the hunk beyond the forms its removed lines carry, word by
    word: the first added occurrences of a word pass as many times as removed lines carry it. A
    kept hit stays in the list, for --kept to print."""
    inherited = Counter(hit.word.lower() for hit in old_hits if hit.line in hunk.removed)
    found = []
    for hit in new_hits:
        if hit.line not in hunk.added:
            continue
        if hit.kept is None and inherited[hit.word.lower()]:
            inherited[hit.word.lower()] -= 1
        else:
            found.append(hit)
    return found


def staged_hits(root: Path) -> tuple[list[Hit], int]:
    hits, lines = [], 0
    for path, change in sorted(staged_changes(root).items()):
        data = git_out(root, "show", f":{path}")
        if b"\0" in data:
            continue
        new_hits = scan(path, data.decode("utf-8", errors="replace"))
        old = head_text(root, change.old_path)
        old_hits = [] if old is None else [hit for hit in scan(change.old_path, old) if hit.kept is None]
        for hunk in change.hunks:
            lines += len(hunk.added)
            hits += brought_in(new_hits, old_hits, hunk)
    return hits, lines


# ---- output -------------------------------------------------------------------------------------

def plural(count: int, noun: str) -> str:
    return f"{count} {noun}{'' if count == 1 else 's'}"


def report(hits: list[Hit], show_kept: bool, suffix: str = "") -> int:
    found = [hit for hit in hits if hit.kept is None]
    for hit in hits:
        if hit.kept is None:
            print(f"{hit.label}:{hit.line}:{hit.column}: {hit.word} -> {hit.american}{suffix}")
        elif show_kept:
            print(f"{hit.label}:{hit.line}:{hit.column}: {hit.word} kept: {hit.kept}")
    return len(found)


def relative(root: Path, path: str) -> str:
    """The path from the repository root, which the kept paths and the map names are read against.
    A path outside the root stays as given."""
    try:
        return Path(path).resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return Path(path).as_posix()


def check(args: argparse.Namespace) -> int:
    if args.staged:
        hits, lines = staged_hits(args.root)
        found = report(hits, args.kept)
        print(f"{PROG}: {plural(found, 'British form')} in {plural(lines, 'added line')}")
        return 1 if found else 0
    texts = {}
    for path in args.files:
        text = read_text(path)
        if text is not None:
            texts[path] = text
    total, files = 0, 0
    for path, text in texts.items():
        hits = scan(relative(args.root, path), text, label=path)
        found = report(hits, args.kept, " (fixed)" if args.fix else "")
        if args.fix and found:
            try:
                Path(path).write_text(fix(text, hits), encoding="utf-8")
            except OSError as err:
                raise InputError(f"{path}: cannot write: {err.strerror or err}") from err
            files += 1
        total += found
    if args.fix:
        print(f"{PROG}: {plural(total, 'British form')} rewritten in {plural(files, 'file')}")
        return 0
    print(f"{PROG}: {plural(total, 'British form')} in {plural(len(texts), 'file')}")
    return 1 if total else 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog=f"{PROG}.py", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--staged", action="store_true", help="scan the lines the staged diff adds")
    parser.add_argument("--fix", action="store_true", help="rewrite each reported form of the named files")
    parser.add_argument("--kept", action="store_true", help="also print each British form left alone")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent,
                        help="the repository, by default the directory of this script")
    parser.add_argument("files", nargs="*", help="files to scan whole")
    args = parser.parse_args(argv)
    if args.staged == bool(args.files):
        parser.error("give --staged or file arguments")
    if args.fix and args.staged:
        parser.error("--fix rewrites named files and takes no --staged")
    try:
        return check(args)
    except InputError as err:
        print(f"{PROG}: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
