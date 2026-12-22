#!/usr/bin/env python3
"""Make the two versions of the chapter from the common text.

common/*.tex    the chapter in Devanagari; \\hiur{Hindi}{Urdu} is text that differs in the two versions
words.tsv       every word of the chapter with its Urdu spelling (for five words another word)
../devanagari   everyday Hindi, langid hi-bolchal
../urdu         everyday Urdu, langid ur-bolchal

Written by Claude Opus 5.6 (Anthropic, effort max), 22 December 2026. CC0 1.0.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
WORD = re.compile(r"[\u0900-\u0963\u0970-\u097f]+(?:-[\u0900-\u0963\u0970-\u097f]+)*")
SKIP = re.compile(   # formulas and the arguments of commands, where the punctuation stays
    r"(\\begin\{(?:align\*|multline\*)\}.*?\\end\{(?:align\*|multline\*)\}|\\\[.*?\\\]|(?<!\\)\$.*?(?<!\\)\$"
    r"|\\(?:olfileid|olref|ollabel|olasset|olimport|oliflabeldef|verb|documentclass)(?:\[[^\]]*\])*(?:\{[^{}]*\}|\|[^|]*\|)*|%[^\n]*)",
    re.S)
TEXT = re.compile(r"\\text\{((?:[^{}$]|\$[^$]*\$|\{[^{}]*\})*)\}")


def group(s, i):
    """The group that opens at s[i] and the place after it."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{" and s[j - 1] != "\\":
            depth += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
    raise ValueError("a group is not closed: " + s[i:i + 60])


def pick(s, k):
    """The Hindi (k=0) or the Urdu (k=1) of every \\hiur."""
    out, i = "", 0
    while (j := s.find("\\hiur{", i)) >= 0:
        a, e = group(s, j + 5)
        b, e2 = group(s, e)
        out, i = out + s[i:j] + pick((a, b)[k], k), e2
    return out + s[i:]


def one_piece(s):
    """The words and formulas of the condition of a set in one \\text, so that the sentence runs from right to left."""
    out, i = "", 0
    while (j := s.find("\\Setabs{", i)) >= 0:
        a, e = group(s, j + 7)
        b, e2 = group(s, e)
        parts, k = [], 0
        while (q := b.find("\\text{", k)) >= 0:
            parts.append(("formula", b[k:q]))
            c, k = group(b, q + 5)
            parts.append(("words", c))
        parts = [p for p in parts + [("formula", b[k:])] if p[1].strip()]
        if sum(len(WORD.findall(p[1])) for p in parts if p[0] == "words") > 1 and len(parts) > 1:
            b = "".join(p[1] if p[0] == "words" else " $" + p[1].strip() + "$ " for p in parts)
            b = "\\text{" + re.sub(r"\s+", " ", b).strip() + "}"
            if b.startswith("\\text{$"):   # without the mark LuaLaTeX sets the formulas after the first one mirrored
                b = "\\text{\\char\"200F " + b[6:]
        out, i = out + s[i:j] + "\\Setabs{" + a + "}{" + b + "}", e2
    return out + s[i:]


def urdu(s, words):
    s = one_piece(s).replace("}ों", "}s")   # !!{element}ों, the oblique plural
    s = WORD.sub(lambda m: words[m[0]], s).replace("।", "۔").replace("[hi-bolchal]", "[ur-bolchal]")
    p = SKIP.split(s)
    for i in range(0, len(p), 2):
        p[i] = p[i].replace(",", "،").replace("?", "؟").replace(";", "؛")
    for i in range(1, len(p), 2):
        p[i] = TEXT.sub(lambda m: "\\text{" + "".join(x if x.startswith("$") else x.replace(",", "،") for x in re.split(r"(\$[^$]*\$)", m[1])) + "}", p[i])
    return "".join(p)


def main():
    lines = (HERE / "words.tsv").read_text(encoding="utf-8").splitlines()
    words = dict(line.split("\t") for line in lines if line and not line.startswith("#"))
    for f in sorted(HERE.glob("*.tex")):
        s = f.read_text(encoding="utf-8")
        for folder, text in (("devanagari", pick(s, 0)), ("urdu", urdu(pick(s, 1), words))):
            (HERE.parent / folder).mkdir(exist_ok=True)
            (HERE.parent / folder / f.name).write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
