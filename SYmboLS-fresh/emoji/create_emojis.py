#!/usr/bin/env python3
"""SYmboLS - Create custom emoji as PNG/SVG files."""

import os
import sys
from pathlib import Path

try:
    import cairosvg
except ImportError:
    cairosvg = None

def make_emoji_svg(name: str, char: str, size: int = 128) -> str:
    """Generate an SVG file for a custom emoji."""
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  <rect width="{size}" height="{size}" rx="20" fill="#1a1a2e"/>
  <text x="{size/2}" y="{size/2}" text-anchor="middle" dominant-baseline="central"
        font-size="{size*0.7}" font-family="sans-serif">{char}</text>
</svg>'''
    return svg

def save_emoji(name: str, char: str, size: int = 128, out_dir: str = "emoji") -> Path:
    """Save a custom emoji as SVG and optionally PNG."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    svg_content = make_emoji_svg(name, char, size)
    svg_path = out / f"{name}.svg"
    svg_path.write_text(svg_content)

    if cairosvg:
        png_path = out / f"{name}.png"
        cairosvg.svg2png(bytestring=svg_content.encode(), write_to=str(png_path), output_width=size, output_height=size)

    print(f"Created: {svg_path}")
    if cairosvg:
        print(f"Created: {png_path}")
    return svg_path


if __name__ == "__main__":
    # Garden hoe emoji
    save_emoji("hoe", "🧹", size=128)
    # Boat/yacht emoji
    save_emoji("boat", "🚤", size=128)
    # Garden sprout
    save_emoji("sprout", "🌱", size=128)
    print("\nAll emoji created in ./emoji/")