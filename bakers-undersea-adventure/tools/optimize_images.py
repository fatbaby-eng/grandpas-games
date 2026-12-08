"""Shrink the painted assets for the web: PNG cut-outs become lossy WebP with
alpha, capped in size per folder. The engine looks for .webp as well as .png.
    python tools/optimize_images.py
"""
from pathlib import Path
from PIL import Image

IMG = Path(__file__).resolve().parents[1] / "web" / "assets" / "images"
CAPS = {"characters": 900, "props": 700, "items": 400, "ui": 500}


def main():
    before = after = 0
    for folder, cap in CAPS.items():
        for p in sorted((IMG / folder).glob("*.png")):
            before += p.stat().st_size
            im = Image.open(p).convert("RGBA")
            s = min(1.0, cap / max(im.size))
            if s < 1:
                im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
            out = p.with_suffix(".webp")
            im.save(out, "WEBP", quality=86, method=6)
            p.unlink()
            after += out.stat().st_size
    for p in sorted((IMG / "backgrounds").glob("*.jpg")) + [IMG / "title.jpg"]:
        before += p.stat().st_size
        im = Image.open(p).convert("RGB"); im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
        after += p.stat().st_size
    print(f"{before / 1e6:.1f} MB -> {after / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
