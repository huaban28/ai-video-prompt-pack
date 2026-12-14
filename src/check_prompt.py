#!/usr/bin/env python3
"""Completeness checker for per-second AI-video prompt packs.

Flags Segment blocks missing required fields (age / camera / focal /
lighting / micro-expression / subtitle / negative) before you spend
generation points. Zero dependencies, stdlib only.

Usage: python3 src/check_prompt.py <prompt-pack.md> [...]
Exit 0 = complete, 1 = missing fields or no segments found.
"""
import re
import sys

REQUIRED = [
    ("age", ("年龄", "age")),
    ("camera", ("机位", "camera")),
    ("focal", ("焦段", "focal", "mm")),
    ("lighting", ("光线", "lighting")),
    ("micro-expression", ("微表情", "micro-expression")),
    ("subtitle", ("字幕", "subtitle")),
    ("negative", ("负面", "negative")),
]

SEGMENT_RE = re.compile(r"^#{2,4}\s+Segment\b.*$", re.MULTILINE)


def split_segments(text):
    starts = [m.start() for m in SEGMENT_RE.finditer(text)]
    if not starts:
        return []
    bounds = starts + [len(text)]
    return [text[bounds[i]:bounds[i + 1]] for i in range(len(starts))]


def check_text(text):
    """Return (segment_count, [(segment_index, [missing_fields]), ...])."""
    segments = split_segments(text)
    problems = []
    for i, seg in enumerate(segments, 1):
        low = seg.lower()
        missing = [name for name, keys in REQUIRED
                   if not any(k.lower() in low for k in keys)]
        if missing:
            problems.append((i, missing))
    return len(segments), problems


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    ok = True
    for path in argv:
        with open(path, encoding="utf-8") as fh:
            count, problems = check_text(fh.read())
        if count == 0:
            print(f"{path}: NO SEGMENTS FOUND — use '### Segment N' blocks")
            ok = False
            continue
        if problems:
            ok = False
            for idx, missing in problems:
                print(f"{path}: Segment {idx} missing: {', '.join(missing)}")
        else:
            print(f"{path}: COMPLETE — {count} segments, all fields present")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
