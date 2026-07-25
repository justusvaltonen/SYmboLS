#!/usr/bin/env python3
"""SYmboLS - Bitmap art generator: create low-res pixel art sprites."""

from pathlib import Path

def make_pixel_art(width: int, height: int, pixels: list, out_path: Path):
    """Write a PPM bitmap file from a flat list of (r,g,b) tuples."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(f"P3\n{width} {height}\n255\n")
        for r, g, b in pixels:
            f.write(f"{r} {g} {b} ")
        f.write("\n")

# Example: a 16x16 boat sprite (simplified)
boat_pixels = []
for y in range(16):
    for x in range(16):
        # Simple boat hull shape
        hull_top = 8
        hull_bot = 14
        hull_left = 2 + abs(y - 8) // 2
        hull_right = 14 - abs(y - 8) // 2
        if hull_left <= x <= hull_right and hull_top <= y <= hull_bot:
            boat_pixels.append((200, 80, 20))  # Red hull
        elif y == 6 and 4 <= x <= 12:
            boat_pixels.append((255, 255, 200))  # White deck
        else:
            boat_pixels.append((0, 0, 0))  # Transparent/black bg

make_pixel_art(16, 16, boat_pixels, Path("bitmap/boat.ppm"))

# Example: a 16x16 hoe sprite
hoe_pixels = []
for y in range(16):
    for x in range(16):
        # Handle
        if x == 7 and y < 12:
            hoe_pixels.append((139, 90, 43))  # Brown handle
        # Head
        elif y == 11 and 4 <= x <= 11:
            hoe_pixels.append((169, 169, 169))  # Gray metal head
        elif y == 12 and 5 <= x <= 10:
            hoe_pixels.append((169, 169, 169))
        else:
            hoe_pixels.append((0, 0, 0))

make_pixel_art(16, 16, hoe_pixels, Path("bitmap/hoe.ppm"))

print("Bitmap art created in ./bitmap/")