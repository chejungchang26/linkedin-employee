#!/usr/bin/env python3
"""Mechanical checks for LinkedIn text. Exit codes: 0 = no errors, 1 = errors, 2 = bad usage."""
import re
import sys

LIMITS = {"post": 3000, "headline": 220, "about": 2600, "note": 200}
ERRORS = [
    (r"\[ADD:[^\]]*\]", "unfilled placeholder"),
    (r"\b(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})", "possible API key"),
]
WARNINGS = [
    (r"(?i)\b(?:confidential|internal only|under NDA|unannounced|not yet public)\b"
     r"|保密|机密|機密|内部资料|內部資料|未公开|未公開|尚未发布|尚未發布", "possible confidential information"),
    (r"[\w.+-]+@[\w-]+\.[\w.-]*\w", "email address"),
    (r"https?://(?:localhost|10\.|192\.168\.|[^\s/]*\.(?:internal|corp|local)\b)\S*", "internal link"),
    (r"\*\*[^*\n]+\*\*|(?m:^#{1,6} )|\[[^\]\n]+\]\(https?://[^)]+\)", "Markdown will show as plain symbols"),
]


def length(text):
    """Count UTF-16 units, so an emoji counts as two or more: the cautious reading of the limit."""
    return len(text.encode("utf-16-le")) // 2


def check(kind, text):
    text = text.strip()
    errors, warnings = [], []
    size, limit = length(text), LIMITS[kind]
    if not text:
        errors.append("text is empty")
    if size > limit:
        errors.append(f"{size - limit} characters over the {limit} limit")
    for rules, found in ((ERRORS, errors), (WARNINGS, warnings)):
        for pattern, label in rules:
            for match in re.finditer(pattern, text):
                line = text.count("\n", 0, match.start()) + 1
                # Do not echo a key back into the transcript.
                shown = "" if "key" in label else f": {match.group().strip()[:60]}"
                found.append(f"line {line}: {label}{shown}")
    if kind == "post":
        tags = re.findall(r"(?<![\w/&])#\w+", text)
        if len(tags) > 3:
            warnings.append(f"{len(tags)} hashtags; three or fewer reads better")
    return size, errors, warnings


def main(args):
    if len(args) != 2 or args[0] not in LIMITS:
        print(f"usage: check_text.py {{{'|'.join(LIMITS)}}} FILE   (FILE may be - for stdin)", file=sys.stderr)
        return 2
    try:
        if args[1] == "-":
            text = sys.stdin.buffer.read().decode("utf-8-sig")
        else:
            with open(args[1], encoding="utf-8-sig") as handle:
                text = handle.read()
    except (OSError, UnicodeDecodeError) as error:
        print(f"cannot read text: {error}", file=sys.stderr)
        return 2
    size, errors, warnings = check(args[0], text)
    print(f"{args[0]}: {size}/{LIMITS[args[0]]} characters")
    for label, items in (("ERROR", errors), ("WARNING", warnings)):
        for item in items:
            print(f"{label}: {item}")
    if not errors and not warnings:
        print("No mechanical problems found. This is not a policy review.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
