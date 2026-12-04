"""STAP 2B (aardrijkskunde): render maps from the kaartenkatern (-K.pdf) to WebP.

A kaartenkatern page is an A3 sheet with one or more atlas maps. Every map
chosen in STAP 1B becomes ONE .webp (never per vraag), so a map that two
opgaven use is rendered and uploaded once.

  - clip: page rectangle in points; default = the whole sheet minus the
    footer line ("VW-0131-a-21-1-k  17 / 17", y > 805);
  - white margins are trimmed (the page often has a large empty half);
  - rotate: many atlas maps are printed sideways on the landscape sheet
    (north to the right, text reading top-to-bottom). rotate=90 turns the
    image counter-clockwise so the map text is upright on a phone. The page
    title strip (y < 75) is then left out of the clip, since it would end up
    vertical along the left edge; the title is in the block label anyway.
  - rendered at 200 dpi (lower if the long side would exceed 4000 px),
    saved as WebP quality 80 method 6; quality 70 if the file is > 1.5 MB.

Usage (as a module):
    from ak_kaart import render_kaart
    info = render_kaart("pdfs/VWO-AK-21-I-K.pdf", 11, "out.webp")
    info = render_kaart(pdf, 15, "out.webp", rotate=90)
    info = render_kaart(pdf, 12, "out.webp", clip=(40, 80, 600, 400))
Returns dict(path, size_bytes, width, height, dpi, quality).

Command line:
    python3 tools/ak_kaart.py <K.pdf> <page index> <out.webp> [--rotate 90] [--clip x0,y0,x1,y1]
"""

import argparse
import io
import os

import fitz
from PIL import Image, ImageChops

MAX_SIDE = 4000
DPI = 200
_DOCS = {}


def _doc(path):
    # the kaartenkatern is heavy (tens of MB): open it once per process
    if path not in _DOCS:
        _DOCS[path] = fitz.open(path)
    return _DOCS[path]


def _trim(im, margin=16):
    bg = Image.new(im.mode, im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 12 else 0)
    box = diff.getbbox()
    if not box:
        return im
    x0, y0, x1, y1 = box
    return im.crop((max(0, x0 - margin), max(0, y0 - margin),
                    min(im.width, x1 + margin), min(im.height, y1 + margin)))


def render_kaart(pdf, page_index, out_path, clip=None, rotate=0, dpi=DPI, quality=80):
    page = _doc(pdf)[page_index]
    W, H = page.rect.width, page.rect.height
    if clip is None:
        clip = (0, 75 if rotate else 0, W, min(H, 805))
    r = fitz.Rect(*clip)
    long_pt = max(r.width, r.height)
    if long_pt * dpi / 72 > MAX_SIDE:
        dpi = int(MAX_SIDE * 72 / long_pt)
    pix = page.get_pixmap(clip=r, dpi=dpi, alpha=False)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    im = _trim(im)
    if rotate:
        im = im.rotate(rotate, expand=True)
    for q in (quality, 70):
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= 1_500_000:
            break
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(buf.getvalue())
    return dict(path=out_path, size_bytes=buf.tell(), width=im.width, height=im.height,
                dpi=dpi, quality=q)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("page", type=int)
    ap.add_argument("out")
    ap.add_argument("--rotate", type=int, default=0)
    ap.add_argument("--clip")
    a = ap.parse_args()
    clip = tuple(float(x) for x in a.clip.split(",")) if a.clip else None
    print(render_kaart(a.pdf, a.page, a.out, clip=clip, rotate=a.rotate))


if __name__ == "__main__":
    main()
