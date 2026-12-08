import argparse
from pathlib import Path

from PIL import Image, ImageDraw

parser = argparse.ArgumentParser()
parser.add_argument("filename", type=Path)
parser.add_argument("grids", nargs="?", type=int, default=4)
args = parser.parse_args()
if args.grids < 1:
    parser.error("number of grids must be a positive integer")

source = args.filename
if not source.is_file():
    raise SystemExit(f"File not found: {source}")

output = source.with_name(f"{source.stem}-grid{source.suffix}")

with Image.open(source) as opened_image:
    image = opened_image.convert("RGB")

draw = ImageDraw.Draw(image)
width, height = image.size

# Draw the internal vertical and horizontal lines
for i in range(1, args.grids):
    x = round(width * i / args.grids)
    y = round(height * i / args.grids)
    draw.line((x, 0, x, height - 1), fill=(0, 0, 0), width=1)
    draw.line((0, y, width - 1, y), fill=(0, 0, 0), width=1)

image.save(output)
