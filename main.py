#!/usr/bin/env python3
"""Write a short DIY perfume recipe entry (<=800 chars) to entry.txt."""
import os
from pathlib import Path

ENTRY = """Paris Morning, My Way (10ml spray)
Inspired by Coco Mademoiselle's public notes, not a copy: bright citrus, rose-jasmine heart, warm patchouli-musk base, with lychee for a fresher twist.

Need: 10ml glass spray bottle, funnel, 8ml perfumer's alcohol (or 95% vodka), 1ml distilled water, oils below.
Top: 6 drops Sicilian orange, 5 bergamot.
Heart: 5 May rose, 4 jasmine, 3 lychee fragrance oil.
Base: 3 patchouli, 2 vetiver, 3 vanilla, 4 white musk oil.

1) Add oils base-first, then heart, then top; swirl 30 seconds.
2) Add alcohol, then water; cap, shake gently.
3) Rest dark 7-14 days, shaking daily; citrus mellows, rose blooms.
4) Spray wrist/neck once; reapply after 4-6 hours.

Safety: patch-test 24h, avoid eyes/broken skin, keep from flame/heat/children. Stop if irritated."""


def main() -> None:
    # Gate guard first, before touching the filesystem.
    assert len(ENTRY) <= 800, len(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
