#!/usr/bin/env python3
"""Rename earing<id>.jpg -> <slug>.jpg using a hardcoded id -> slug map.

Usage:
    python rename_earrings.py [folder] [--dry-run]

folder defaults to the current directory.
"""

import argparse
import re
from pathlib import Path

BRACELET_SLUGS: dict[int, str] = {
    1: "bracelet-gold-cream-discs",
    2: "bracelet-gold-graphite-discs",
    3: "bracelet-gold-amber-stones",
    4: "bracelet-gold-amber-baguettes",
    5: "bracelet-gold-champagne-crystals",
    6: "bracelet-silver-knot-cuff",
    7: "bracelet-gold-knot-cuff",
    8: "bracelet-gold-openwork-cuff",
    9: "bracelet-silver-crystal-tennis",
    10: "bracelet-silver-large-crystal-tennis",
}

NECKLACE_SLUGS: dict[int, str] = {
    1: "necklace-gold-bead-lariat",
    2: "necklace-silver-tassel-lariat",
    3: "necklace-gold-brushed-discs",
    4: "necklace-silver-hammered-discs",
    5: "necklace-burgundy-bead-collar",
    6: "necklace-olive-bead-collar",
    7: "necklace-garnet-beads",
    8: "necklace-gold-chain-discs",
    9: "necklace-gold-brushed-petals",
    10: "necklace-silver-mini-discs",
    11: "necklace-gold-chain-pendant",
}

RING_SLUGS: dict[int, str] = {
    1: "ring-gold-wavy-double-ring",
    2: "ring-gold-disc-wrap-ring",
    3: "ring-gold-signet-ring",
    4: "ring-gold-loop-wrap-ring",
    5: "ring-gold-ribbed-dome-ring",
    6: "ring-gold-open-curve-ring",
    7: "ring-gold-crescent-band-ring",
    8: "ring-gold-pearl-halo-ring",
}

SLUGS: dict[int, str] = {
    0: "earring-silver-ripples",
    1: "earring-golden-ripples",
    2: "earring-midnight-jewels",
    3: "earring-pearl-clover",
    4: "earring-white-swirls",
    5: "earring-milk-blossoms",
    6: "earring-black-blossoms",
    7: "earring-ivory-petals",
    8: "earring-woven-amber",
    9: "earring-pearl-hooks",
    10: "earring-ivory-pods",
    11: "earring-rose-petals",
    12: "earring-emerald-tassels",
    13: "earring-burgundy-tassels",
    14: "earring-golden-links",
    15: "earring-silver-loops",
    16: "earring-golden-loops",
    17: "earring-river-stones",
    18: "earring-golden-crescents",
    19: "earring-graphite-crescents",
    20: "earring-molten-gold",
    21: "earring-silver-waves",
    22: "earring-golden-waves",
    23: "earring-golden-drops",
    # id 24 is absent in the catalog JSON
    25: "earring-frosted-ferns",
    26: "earring-midnight-ferns",
    27: "earring-blush-ferns",
    28: "earring-golden-fishbones",
    29: "earring-silver-lace",
    30: "earring-golden-lace",
    31: "earring-silver-mesh",
    32: "earring-crystal-coral",
    33: "earring-red-poppies",
    34: "earring-white-poppies",
    35: "earring-antique-halos",
    36: "earring-sea-glass",
    37: "earring-golden-garden",
    38: "earring-turquoise-cuffs",
    39: "earring-silver-jellyfish",
    40: "earring-golden-coils",
    41: "earring-silver-coils",
    42: "earring-twin-pearls",
    43: "earring-turquoise-relics",
    44: "earring-emerald-trio",
    45: "earring-hammered-pearls",
    46: "earring-berry-clusters",
    47: "earring-silver-moons",
    48: "earring-golden-moons",
    49: "earring-midnight-ovals",
}

PATTERN = re.compile(r"^bracelet(\d+)\.jpg$", re.IGNORECASE)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", default=".", type=Path)
    parser.add_argument(
        "--dry-run", action="store_true", help="show changes without renaming"
    )
    args = parser.parse_args()

    folder: Path = args.folder
    if not folder.is_dir():
        raise SystemExit(f"Not a folder: {folder}")

    renamed = skipped = 0

    for path in sorted(folder.iterdir()):
        match = PATTERN.match(path.name)
        if not match:
            continue

        earring_id = int(match.group(1))
        slug = BRACELET_SLUGS.get(earring_id)
        if slug is None:
            print(f"SKIP   {path.name}: no slug for id {earring_id}")
            skipped += 1
            continue

        target = path.with_name(f"{slug}.jpg")
        if target.exists():
            print(f"SKIP   {path.name}: {target.name} already exists")
            skipped += 1
            continue

        print(f"RENAME {path.name} -> {target.name}")
        if not args.dry_run:
            path.rename(target)
        renamed += 1

    mode = " (dry run)" if args.dry_run else ""
    print(f"\nDone{mode}: renamed {renamed}, skipped {skipped}")


if __name__ == "__main__":
    main()
