#!/usr/bin/env python3
"""Generate a small, deterministic nebula texture for the starter project."""

import argparse
import random
from pathlib import Path

from PIL import Image, ImageDraw


def generate_texture(output: Path, size: int = 256) -> Path:
    if not 16 <= size <= 4096:
        raise ValueError("size must be between 16 and 4096 pixels")

    randomizer = random.Random(42)
    image = Image.new("RGBA", (size, size), (6, 10, 30, 255))
    glow = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(glow)
    colors = [(65, 75, 190, 24), (135, 55, 170, 20), (35, 135, 180, 18)]

    for _ in range(max(8, size // 8)):
        x = randomizer.randrange(size)
        y = randomizer.randrange(size)
        radius = randomizer.randrange(max(4, size // 18), max(5, size // 5))
        color = randomizer.choice(colors)
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=color)

    image = Image.alpha_composite(image, glow)
    draw = ImageDraw.Draw(image)
    for _ in range(size // 3):
        x = randomizer.randrange(size)
        y = randomizer.randrange(size)
        radius = randomizer.choice((0, 0, 1))
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=(220, 235, 255, 220))

    output.parent.mkdir(parents=True, exist_ok=True)
    image.convert("RGB").save(output, format="PNG", optimize=True)
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("assets/generated/nebula.png"),
        help="PNG output path (default: assets/generated/nebula.png)",
    )
    parser.add_argument("--size", type=int, default=256, help="square texture size (16–4096)")
    args = parser.parse_args()
    generate_texture(args.output, args.size)
    print(f"Generated {args.output} ({args.size}x{args.size})")


if __name__ == "__main__":
    main()
