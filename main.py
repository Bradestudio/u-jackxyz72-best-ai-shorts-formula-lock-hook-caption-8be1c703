#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes a compact, repeatable AI Shorts formula (279 characters) to
/output/entry.txt. Stdlib only, no network, no input files, fully
deterministic.

Revision note: the entry text is frozen at 279 characters by design --
every word earns its place, so this revision only documents the
279-character budget and the beat map (hook 0-2s, beats 2-30s, next-loop
close) instead of changing the output. Repeated runs stay byte-identical.
"""

import os

TEXT = (
    "0-2s alarm 06:00, balance up\u2014'My AI farmed while I slept'; "
    "loop: how much? CAPS word-by-word bold white low, yellow $/time=proof. "
    "BEATS 2-8 02:00/8-14 03:30/14-20 05:00, 20-25 fail, 25-30 "
    "balance+'Beat it tomorrow?' TOOLS GPT/ElevenLabs/CapCut 1080x1920. "
    "NEXT same hook, new loop"
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    # No links or wallet addresses allowed in the entry text.
    assert "http" not in text and "://" not in text, "no links allowed"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
