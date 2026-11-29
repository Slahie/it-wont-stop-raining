"""Compare two same-size PNGs in RGB; retain the difference image for visual review."""
import argparse
from pathlib import Path

from PIL import Image, ImageChops


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--diff", type=Path, required=True)
    parser.add_argument("--channel-tolerance", type=int, default=8)
    parser.add_argument("--max-changed-percent", type=float, default=1.0)
    args = parser.parse_args()
    if not 0 <= args.channel_tolerance <= 255 or not 0 <= args.max_changed_percent <= 100:
        parser.error("Expected channel tolerance 0..255 and percent 0..100")
    if args.diff.resolve() in (args.baseline.resolve(), args.candidate.resolve()):
        parser.error("The difference image needs a distinct output path")
    with Image.open(args.baseline) as a, Image.open(args.candidate) as b:
        if a.size != b.size:
            parser.error(f"Dimensions differ: {a.size} vs {b.size}")
        delta = ImageChops.difference(a.convert("RGB"), b.convert("RGB"))
        bands = delta.split()
        peak = ImageChops.lighter(ImageChops.lighter(bands[0], bands[1]), bands[2])
        changed = sum(peak.histogram()[args.channel_tolerance + 1:])
        percent = 100 * changed / (a.width * a.height)
        args.diff.parent.mkdir(parents=True, exist_ok=True)
        delta.point(lambda x: min(255, 4*x)).save(args.diff, format="PNG")
        print(f"{changed} pixels changed ({percent:.4f}%); diff amplified 4x")
        return int(percent > args.max_changed_percent)


if __name__ == "__main__":
    raise SystemExit(main())
