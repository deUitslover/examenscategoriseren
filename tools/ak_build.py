"""STAP 1-2A for one VWO Aardrijkskunde exam (-O.pdf) from ExamenCentraal.

Derived from gs_build.py (Geschiedenis): the aardrijkskunde layout is the
same "title page numbered 1 -> vragen -> bron pages" structure. Differences
handled here:
  - opgave title: 14pt bold line on a page whose footer number is 1;
  - the line "Bij deze opgave hoort/horen ..." under the title is part of the
    page head (it never goes into any image);
  - bron headings can carry a letter ("bron 12a"); bron tags are strings;
  - a vraagblok is also cut at "Gebruik de bronnen ..."/"Gebruik het
    kaartenkatern."/"Gebruik in het kaartenkatern ...";
  - a bron whose figure (raster image) runs a few points into the footer band
    (VWO-AK-21-I-O.pdf bron 4, bron 12b, bron 19) is extended to the bottom of
    that figure; the footer graphics are painted white.
The kaartenkatern (-K.pdf) is handled by ak_kaart.py; ak_emit.py builds the SQL.

Original gs_build.py docstring follows.

STAP 1-2A for one VWO or HAVO Geschiedenis exam (-O.pdf) from ExamenCentraal.

Geschiedenis exams are not organised in opgaven with a grey title bar per
opgave like the beta/economie exams (build_exam.py), but in THEMABLOKKEN:
  - a block starts on a page with a 14pt bold title ("Door de tijd heen",
    "China 1842 – 2001", ...) and footer page number 1;
  - the block's vraag pages come first, its bron pages ("bron 5" in 12pt
    bold) after them; vraagnummers are NOT consecutive.
This script segments every block into
  - vraagblokken: everything between the previous element and the end of the
    vraag (inleiding, "Gebruik bron N.", the vraag itself, "Let op: ...");
    an inleiding at the bottom of a page is carried over to the vraag on the
    next page and the two parts are stacked;
  - bron crops: from a "bron N" heading down to the last content before the
    next heading (text, kader, raster image), stacked across a page break
    when a bron continues on the next page;
  - context blocks split off with --ctx (uitzondering 1/2 of the prompt):
    "--ctx 16" makes the whole inleiding of vraag 16 a separate context block,
    "--ctx 16@450" only the inleiding lines that start above y=450,
    "--ctx 20@>200" only those that start at/below y=200 (e.g. to keep a
    "Gebruik bron 12."-line in the vraagblok, VWO-GS-23-I-O.pdf vraag 20/21).
Every image is rendered with crop_frame.render() at the ONE exam-wide window
(get_exam_window) and crop_frame.ZOOM, so every image has the same width.

Output: output/<slug>/images/*.png and output/<slug>/draft.json, which
tools/gs_emit.py combines with an annotation file into insert.sql,
manifest.json and payload.json.

Usage:
    python3 tools/gs_build.py pdfs/VWO-GS-22-I-O.pdf vwo-geschiedenis-2022-i \
        [--ctx 1 --ctx 16] [--cut N@y] [--skip-page P ...]
"""

import argparse
import json
import os
import re
import sys

import fitz

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crop_frame import (ZOOM, display_width, find_vraag_lines, format_block_text,  # noqa: E402
                        get_exam_window, render, stack, vraag_wipe_boxes,
                        wipe_all_except, window_for, _footer_limit, _header_limit, POINTS_RE,
                        content_boxes, _width_bucket)
from crop_check import check_crop, get_blocks  # noqa: E402
from footer import footer_hashes  # noqa: E402

BRON_RE = re.compile(r"^bron\s+(\d+)([a-z]?)$", re.I)
START_RE = re.compile(r"^Gebruik (de |het |in het )?(bron|kaartenkatern)", re.I)
BIJ_RE = re.compile(r"^Bij deze opgave (hoort|horen)", re.I)
# 2026 layout (VWO-AK-26-I-O.pdf): opgave heading "Opgave 2 − Het leefgebied van
# de Sami" (11.6pt TrebuchetMS-Bold) and a domain bar ("Wereld en Aarde") above it.
OPGAVE_RE = re.compile(r"^Opgave\s+\d+\s*[‐‑‒–—−-]\s*(.+)$")
_DOM = r"(Wereld|Aarde|Gebieden|Brazilië|Leefomgeving)"  # Brazilië: HAVO 2026
DOMAIN_RE = re.compile(rf"^{_DOM}(\s+en\s+{_DOM})?$")
END_RE = re.compile(r"Noteer alleen (de nummers|letters en cijfers|de letters?)[^.]*\.\s*$", re.I)
TAIL_RE = re.compile(r"^(Let op|Gebruik ongeveer|Noteer|Gebruik maximaal)", re.I)


def slugify(s):
    # accents folded to the base letter ("Calabrië" -> "calabrie"); before this
    # the "ë" was dropped (VWO-AK-22-I: "natuurgeweld-in-calabri", kept as is)
    import unicodedata
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))
    s = s.lower().replace("–", "-").replace("—", "-")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def side_strips(page):
    """Landscape pages (VWO-AK-22-I-O.pdf p3, bron 2) carry the running
    header/footer ROTATED in the side margins: "www.examenstick.nl", page
    number and "www.havovwo.nl" left of a tall vertical hairline, the exam
    name and havovwo logo right of another one. Returns (xl, xr): content
    with x1 <= xl or x0 >= xr is page furniture. (0, page width) if the page
    has no such rules (every portrait page)."""
    W = page.rect.width
    xl, xr = 0.0, W
    if page.rect.width <= page.rect.height:
        return xl, xr
    for d in page.get_drawings():
        r = d["rect"]
        if r.width < 2 and r.height > 0.6 * page.rect.height:
            if r.x1 < 80:
                xl = max(xl, r.x1 + 0.5)
            elif r.x0 > W - 80:
                xr = min(xr, r.x0 - 0.5)
    return xl, xr


def ak_block_text(page, y0, y1):
    """crop_frame.format_block_text() limited to the area between the side
    strips (side_strips()), so the rotated running header/footer of a
    landscape page never ends up in the text."""
    xl, xr = side_strips(page)
    if (xl, xr) == (0.0, page.rect.width):
        return format_block_text(page, y0, y1)
    return format_block_text(page, y0, y1, x0=xl, x1=xr)


def ak_exam_window(doc, margin=6.0):
    """crop_frame.get_exam_window(), but for landscape pages the content in
    the rotated side strips (side_strips()) does not stretch the window."""
    windows = get_exam_window(doc, margin=margin)
    hashes = footer_hashes(doc)
    acc = {}
    for page in doc:
        xl, xr = side_strips(page)
        if (xl, xr) == (0.0, page.rect.width):
            continue
        limit, head = _footer_limit(page, hashes), _header_limit(page)
        key = _width_bucket(page.rect.width)
        for x0, y0, x1, y1 in content_boxes(page):
            if y0 >= limit or y1 <= head or x1 <= xl or x0 >= xr:
                continue
            a = acc.setdefault(key, [x0, x1])
            a[0], a[1] = min(a[0], x0), max(a[1], x1)
    for key, (x0, x1) in acc.items():
        windows[key] = (max(0.0, x0 - margin), x1 + margin)
    return windows


def page_lines(page):
    """(x0, y0, x1, y1, text, size, bold) per text line."""
    out = []
    xl, xr = side_strips(page)
    for b in page.get_text("dict")["blocks"]:
        if b.get("type") == 1:
            continue
        for line in b["lines"]:
            spans = [s for s in line["spans"] if s["text"].strip()]
            if not spans:
                continue
            text = "".join(s["text"] for s in line["spans"]).strip()
            size = max(s["size"] for s in spans)
            bold = all("Bold" in s["font"] for s in spans)
            x0, y0, x1, y1 = line["bbox"]
            if x1 <= xl or x0 >= xr:
                continue
            out.append((x0, y0, x1, y1, text, size, bold))
    return out


def analyse_page(doc, pno, hashes):
    page = doc[pno]
    limit = _footer_limit(page, hashes)
    lines = page_lines(page)
    pagenum = None
    for l in lines:
        if l[1] >= limit and re.fullmatch(r"\d+", l[4]):
            pagenum = int(l[4])
    title, head = None, 0.0
    # domain bar at the top of a 2026 page: never content, never a title
    dom = [l for l in lines if l[1] < 80 and l[6] and DOMAIN_RE.match(l[4])]
    lines = [l for l in lines if l not in dom]
    for l in dom:
        head = max(head, l[3] + 0.5)
    opg = [l for l in lines if l[1] < 160 and l[6] and OPGAVE_RE.match(l[4])]
    if opg:
        # the title is the name without "Opgave N − " (the same in every year)
        l = opg[0]
        title = (l[0], l[1], l[2], l[3], OPGAVE_RE.match(l[4]).group(1).strip(), l[5], l[6])
        head = max(head, l[3])
    for l in ([] if opg else lines):
        # a "bron 11" heading printed at 14pt (HAVO-GS-23-I-O.pdf p17) is not a title
        if l[1] < 130 and l[5] >= 13.5 and l[6] and not BRON_RE.match(l[4]):
            title, head = l, l[3]
    if title is None and pagenum == 1 and not opg:
        # Some block titles are printed at 12pt instead of 14pt
        # (HAVO-GS-24-II-O.pdf "Ontdekkers en Hervormers", "Tijd van
        # Wereldoorlogen"): on a page numbered 1, accept the topmost line
        # if it is bold, >= 11.5pt, not a "bron N" heading and not digits.
        top = sorted((l for l in lines if l[1] < limit), key=lambda l: l[1])
        if top:
            l = top[0]
            if (l[1] < 100 and l[5] >= 11.5 and l[6] and not BRON_RE.match(l[4])
                    and not re.fullmatch(r"[\d\s]+", l[4])):
                title, head = l, l[3]
    if title is not None:
        for d in page.get_drawings():
            r = d["rect"]
            if r.width > 300 and r.height < 8 and title[3] - 2 < r.y0 < title[3] + 30:
                head = max(head, r.y1)
    if title is None:
        # running page header ("aardrijkskunde vwo 2021-I" + logo above a
        # wide hairline, VWO-AK-21-I-O.pdf p23): everything above the rule
        # is not content, and the rule itself must not show in a bron crop
        head = max(head, _header_limit(page))
    if title is not None:
        for l in lines:
            if BIJ_RE.match(l[4]) and l[1] < title[3] + 60:
                head = max(head, l[3] + 0.5)
    body = [l for l in lines if l[1] >= head - 0.5 and l[1] < limit and l is not title
            and l not in opg]
    xl, xr = side_strips(page)
    images = [tuple(x[:4]) for x in get_blocks(page)
              if x[4] == "image" and x[1] < limit and x[3] > head and x[2] > xl and x[0] < xr]
    draws = []
    for d in page.get_drawings():
        r = d["rect"]
        if r.y0 >= limit or r.y1 <= head:
            continue
        if r.x1 <= xl + 1 or r.x0 >= xr - 1:
            continue
        if r.width * r.height > 0.8 * page.rect.width * page.rect.height:
            continue
        draws.append((r.x0, r.y0, r.x1, r.y1))
    heads = [l for l in body if l[6] and BRON_RE.match(l[4])]
    return dict(pno=pno, page=page, limit=limit, pagenum=pagenum, title=title, head=head,
                lines=body, images=images, draws=draws, heads=heads)


def vraag_number(vl, v):
    """Vraagnummer: bold digits at the start of the leftmost member line after
    the points ("2p") line, or "2p 12" merged into one line."""
    # A bold pure-digit line is the vraagnummer (list numbers in an inleiding
    # are not bold). Checked first because a "Let op:"-line printed further
    # left than the vraag text (HAVO-GS-23-II-O.pdf vraag 8) would otherwise
    # stop the leftmost-line scan below.
    if v.get("number"):  # 2026 layout: crop_frame read it from "Vraag 13"
        return v["number"]
    bold = [l for l in vl if l[6] and re.fullmatch(r"\d{1,2}", l[4])]
    if bold:
        return int(min(bold, key=lambda l: l[0])[4])
    for l in sorted(vl, key=lambda l: (l[0], l[1])):
        if POINTS_RE.match(l[4]):
            mm = re.match(r"^\s*\d+\s*p\s+(\d{1,2})\b", l[4])
            if mm:  # "2p 12" merged into one line
                return int(mm.group(1))
            continue
        mm = re.match(r"^(\d{1,2})\b", l[4])
        if mm:
            return int(mm.group(1))
        break
    mm = re.match(r"^\s*\d+\s*p\s+(\d{1,2})\b", v["text"])
    return int(mm.group(1)) if mm else None


def group_heads(heads):
    """Heads at the same height (side-by-side bronnen) form one region."""
    groups = []
    for h in sorted(heads, key=lambda h: h[1]):
        if groups and abs(groups[-1][0][1] - h[1]) < 5:
            groups[-1].append(h)
        else:
            groups.append([h])
    return groups


def pad_range(lines_all, y0, y1, members, maxpad=4.0):
    """y0/y1 padded by up to maxpad, but never into a non-member line."""
    top, bot = y0 - maxpad, y1 + maxpad
    for l in lines_all:
        if l in members:
            continue
        if l[3] <= y0 + 0.5:
            top = max(top, (l[3] + y0) / 2)
        if l[1] >= y1 - 0.5:
            bot = min(bot, (l[1] + y1) / 2)
    return top, bot


def clamp_wipe(wipe, keep):
    """wipe_all_except() pads every wiped box by 2pt. When the next vraag's
    inleiding starts directly under the last kept line (no blank line, e.g.
    VWO-GS-25-II-O.pdf vraag 23/24 cut with --cut), that padding paints over
    the descenders ("j", "p") of the kept line; likewise a wiped line directly
    above eats the ascenders of the first kept line. Clamp wipe boxes lying
    below / above the kept band so they never reach into it."""
    if not keep:
        return wipe
    kt = min(k[1] for k in keep)
    kb = max(k[3] for k in keep)
    out = []
    for x0, y0, x1, y1 in wipe:
        if y0 >= kb - 3.0 and y0 < kb:
            y0 = kb
        if y1 <= kt + 3.0 and y1 > kt:
            y1 = kt
        if y1 > y0:
            out.append((x0, y0, x1, y1))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("slug")
    ap.add_argument("--ctx", action="append", default=[])
    ap.add_argument("--cut", action="append", default=[],
                    help="N@y: vraag N ends above y (rest becomes the next inleiding)")
    ap.add_argument("--skip-page", action="append", type=int, default=[],
                    help="0-based page index to ignore entirely (e.g. a stray page that "
                         "ExamenCentraal copied in from another exam, VWO-GS-22-III-O.pdf p3-4)")
    ap.add_argument("--drop", action="append", default=[],
                    help="N@P: drop vraag N on 0-based page P together with its inleiding "
                         "(a vraag ExamenCentraal copied in from another exam, "
                         "HAVO-GS-21-I-O.pdf p14 'vraag 20' comes from HAVO-GS-24-II)")
    ap.add_argument("--carry", action="append", type=int, default=[],
                    help="N: an inleiding left without vraag at the end of a block "
                         "(before its bron pages) is the inleiding of vraag N in a LATER "
                         "block (HAVO-GS-21-I-O.pdf vraag 19)")
    ap.add_argument("--move", action="append", default=[],
                    help="N:Title: move vraag N to the block with this exact title "
                         "(the block the correctievoorschrift names, e.g. a vraag "
                         "printed under the wrong block)")
    ap.add_argument("--drop-bron", action="append", default=[],
                    help="N@P: drop the bron with heading N on 0-based page P (and its "
                         "continuation): the copy of a bron that only belongs to a vraag "
                         "removed with --drop (HAVO-GS-24-I-O.pdf bron 11 on p17)")
    ap.add_argument("--renum", action="append", default=[],
                    help="P:OLD:NEW: the bron heading 'bron OLD' on 0-based page P is really "
                         "bron NEW (HAVO-GS-24-II-O.pdf p6: the Punch-prent that vraag 11 "
                         "uses as bron 6 is headed 'bron 1')")
    ap.add_argument("--bron-at", action="append", default=[],
                    help="P:N: page P (0-based) is bron N although it has no 'bron N' heading "
                         "(VWO-AK-26-I-O.pdf p1: bron 1 is a kader without heading); a "
                         "synthetic heading is placed just above the page's first content")
    ap.add_argument("--tail", action="append", default=[],
                    help="N@y: everything between the end of vraag N and y belongs to vraag N "
                         "(an answer table under the vraag, VWO-AK-21-II-O.pdf vraag 8)")
    args = ap.parse_args()
    tails = {int(t.split("@")[0]): float(t.split("@")[1]) for t in args.tail}
    bron_at = {int(b.split(":")[0]): b.split(":")[1] for b in args.bron_at}
    drop_bron = {(d.split("@")[0], int(d.split("@")[1])) for d in args.drop_bron}
    renum = {(int(r.split(":")[0]), r.split(":")[1]): r.split(":")[2] for r in args.renum}
    drops = {(int(d.split("@")[0]), int(d.split("@")[1])) for d in args.drop}
    orphan = []
    warnings_pre = []
    cuts = {int(c.split("@")[0]): float(c.split("@")[1]) for c in args.cut}

    m = re.match(r"(vwo|havo)-aardrijkskunde-(\d{4})-([ivx]+)$", args.slug)
    prefix = f"aardrijkskunde-{m.group(1)}-{m.group(2)}-{m.group(3)}"
    ctx_split = {}
    for c in args.ctx:
        if "@>" in c:   # only the inleiding lines that start at/below y
            n, y = c.split("@>")
            ctx_split[int(n)] = (">", float(y))
        elif "@" in c:
            n, y = c.split("@")
            ctx_split[int(n)] = ("<", float(y))
        else:
            ctx_split[int(c)] = None

    outdir = os.path.join("output", args.slug)
    imgdir = os.path.join(outdir, "images")
    os.makedirs(imgdir, exist_ok=True)
    for f in os.listdir(imgdir):
        os.remove(os.path.join(imgdir, f))

    doc = fitz.open(args.pdf)
    hashes = footer_hashes(doc)
    windows = ak_exam_window(doc)
    pages = [analyse_page(doc, i, hashes) for i in range(len(doc)) if i not in args.skip_page]
    for p in pages:
        if p["pno"] in bron_at and not p["heads"]:
            ys = [l[1] for l in p["lines"]] + [b[1] for b in p["images"]] + [d[1] for d in p["draws"]]
            y = max(min(ys) - 2, p["head"] + 0.5)
            h = (p["page"].rect.width / 2, y, p["page"].rect.width / 2, y,
                 f"bron {bron_at[p['pno']]}", 12.0, True)
            p["heads"] = [h]
            warnings_pre.append(f"p{p['pno']}: geen bronkop, behandeld als bron {bron_at[p['pno']]} (--bron-at)")
        elif p["pno"] in bron_at:
            # the page HAS a heading lower down, but the content above it is a
            # bron without heading (HAVO-AK-23-I-O.pdf p6: "Bruto regionaal
            # product, Nigeria" is bron 5, "bron 6" follows below it)
            first_head = min(h[1] for h in p["heads"])
            ys = ([l[1] for l in p["lines"] if l[1] < first_head - 2]
                  + [b[1] for b in p["images"] if b[1] < first_head - 2]
                  + [d[1] for d in p["draws"] if d[1] < first_head - 2])
            if ys:
                y = max(min(ys) - 2, p["head"] + 0.5)
                h = (p["page"].rect.width / 2, y, p["page"].rect.width / 2, y,
                     f"bron {bron_at[p['pno']]}", 12.0, True)
                p["heads"] = [h] + p["heads"]
                warnings_pre.append(f"p{p['pno']}: inhoud boven de eerste bronkop behandeld als "
                                    f"bron {bron_at[p['pno']]} (--bron-at)")
    # Remove the footer graphics (logo, badge, QR code) from the IN-MEMORY
    # document once every page has been analysed: a bron kader that runs into
    # the footer band can then be rendered whole without a QR code on top of
    # its left edge. The PDF on disk is untouched.
    import hashlib
    for p in pages:
        for img in p["page"].get_images(full=True):
            try:
                if hashlib.md5(doc.extract_image(img[0])["image"]).hexdigest() in hashes:
                    p["page"].delete_image(img[0])
            except Exception:
                pass

    # ---- split into themablokken
    blocks = []

    def _norm_title(s):
        # all kinds of dashes equal, whitespace collapsed
        return re.sub(r"\s+", " ", re.sub(r"[‐‑‒–—−-]", "-", s)).strip().lower()
    for p in pages:
        # A bron page that repeats the opgave title at the top (VWO-AK-25-II-O.pdf
        # p15 "De Andes in Chili en Argentinië" above bron 11, page number 1)
        # is NOT a new opgave: same name -> continuation of the current block.
        if (p["title"] is not None and blocks
                and _norm_title(p["title"][4]) == _norm_title(blocks[-1]["title"])):
            blocks[-1]["pages"].append(p)
            continue
        if p["title"] is not None and p["pagenum"] in (1, None):
            blocks.append(dict(title=p["title"][4], pages=[p]))
        else:
            if not blocks:
                sys.exit(f"page {p['pno']}: content before the first block title")
            blocks[-1]["pages"].append(p)

    warnings = list(warnings_pre)
    draft = {"blocks": [], "width": None}
    widths = set()

    def save(img_or_list, name):
        path = os.path.join(imgdir, name)
        if isinstance(img_or_list, list):
            if len(img_or_list) == 1:
                img_or_list[0].save(path)
                w = display_width(img_or_list[0])
            else:
                stack(img_or_list, path)
                w = display_width(img_or_list[0])
        else:
            img_or_list.save(path)
            w = display_width(img_or_list)
        widths.add(w)
        return name

    for blk in blocks:
        tslug = slugify(blk["title"])
        base = f"{prefix}-{tslug}"
        ctxs, questions = [], []
        pending = []          # inleiding lines carried to the next page: [(p, [lines])]
        mode = "q"
        last_bron = None
        nctx = 0

        for p in blk["pages"]:
            page, win = p["page"], window_for(windows, p["page"])
            first_head_y = min((h[1] for h in p["heads"]), default=None)
            qlines = [l for l in p["lines"] if first_head_y is None or l[1] < first_head_y - 1]
            # ---------------- vraag part of the page
            if mode == "q" and qlines:
                vragen = [v for v in find_vraag_lines(page)
                          if first_head_y is None or v["y0"] < first_head_y]
                vragen.sort(key=lambda v: v["y0"])
                used = set()
                cursor = p["head"]
                for vi, v in enumerate(vragen):
                    vl = [l for l in qlines if l[1] < v["y1"] - 0.5 and l[3] > v["y0"] + 0.5
                          and l[2] > v["x0"] and l[0] < v["x1"] + 0.5]
                    # find_vraag_lines only stops at a vertical gap, but some
                    # exams print the NEXT vraag's inleiding directly under the
                    # vraag without one (VWO-GS-22-II-O.pdf: "In 1945 werden de
                    # Verenigde Naties ..." under vraag 18, "Gebruik bron 13."
                    # under vraag 21). Cut at a "Gebruik bron"-line, after a
                    # closing "Noteer alleen ..." sentence, or at --cut N@y.
                    vl.sort(key=lambda l: (l[1], l[0]))
                    row_y1 = min(l[3] for l in vl)
                    cut_y = None
                    for i, l in enumerate(vl):
                        if l[1] <= row_y1:
                            continue
                        if START_RE.match(l[4]):
                            cut_y = l[1]
                            break
                        prev = vl[i - 1][4]
                        if END_RE.search(prev) and not TAIL_RE.match(l[4]) and l[1] > vl[i - 1][1] + 1:
                            cut_y = l[1]
                            break
                    # vraag number from the bold digits next to the "Np" line
                    # (the vraag text may start with a long inleiding)
                    num_hint = vraag_number(vl, v)
                    if num_hint in cuts:
                        cy = cuts[num_hint]
                        cut_y = cy if cut_y is None else min(cut_y, cy)
                    if cut_y is not None:
                        vl = [l for l in vl if l[1] < cut_y - 0.5]
                        v = dict(v, y1=max(l[3] for l in vl))
                    # "Let op: ..." directly under the vraag belongs to it
                    nxt = vragen[vi + 1]["y0"] if vi + 1 < len(vragen) else 1e9
                    vy1 = max(l[3] for l in vl)
                    for l in sorted(qlines, key=lambda l: l[1]):
                        if l in vl or l[1] < vy1 - 0.5 or l[1] >= nxt:
                            continue
                        if TAIL_RE.match(l[4]) and l[1] - vy1 < 12:
                            vl.append(l)
                            vy1 = l[3]
                        else:
                            break
                    if num_hint in tails:
                        extra = [l for l in qlines if l not in vl and l[1] >= vy1 - 0.5
                                 and l[3] <= tails[num_hint]]
                        # the table's own rules (bottom border below the last text line)
                        extra += [(d[0], d[1], d[2], d[3], "", 0, False) for d in p["draws"]
                                  if d[1] >= vy1 - 0.5 and d[3] <= tails[num_hint]]
                        if extra:
                            vl.extend(extra)
                            vy1 = max(l[3] for l in vl)
                            v = dict(v, y1=vy1)
                    intro = [l for l in qlines if l[1] >= cursor - 0.5 and l[3] <= v["y0"] + 1.5
                             and l not in vl and id(l) not in used]
                    intro.sort(key=lambda l: (l[1], l[0]))
                    # vraag number: bold 10pt digits at the start of a member line
                    num = vraag_number(vl, v)
                    if num is None:
                        sys.exit(f"page {p['pno']}: no vraagnummer in {v['text'][:60]!r}")
                    parts = list(pending) + [(p, intro + vl)]
                    pending = []
                    if (num, p["pno"]) in drops:
                        for l in intro + vl:
                            used.add(id(l))
                        cursor = max(l[3] for l in vl)
                        warnings.append(f"vraag {num} op p{p['pno']} weggelaten (--drop)")
                        continue
                    if num in args.carry and orphan:
                        parts = orphan + parts
                        orphan = []
                    # uitzondering 1/2: inleiding (or its upper part) as a separate context block
                    if num in ctx_split:
                        cut = ctx_split[num]
                        cparts, qparts = [], []
                        for pp, ls in parts:
                            vset = vl if pp is p else []
                            c = [l for l in ls if l not in vset and (
                                cut is None or (l[1] < cut[1] if cut[0] == "<" else l[1] >= cut[1]))]
                            r = [l for l in ls if l not in c]
                            if c:
                                cparts.append((pp, c))
                            if r:
                                qparts.append((pp, r))
                        if cparts:
                            nctx += 1
                            imgs, texts = [], []
                            for pp, ls in cparts:
                                y0 = min(l[1] for l in ls)
                                y1 = max(l[3] for l in ls)
                                t, b = pad_range(pp["lines"], y0, y1, ls)
                                if pp["title"] is not None:
                                    t = max(t, pp["head"] + 0.5)
                                imgs.append(render(pp["page"], t, b, window_for(windows, pp["page"]),
                                                   wipe=vraag_wipe_boxes(pp["page"], t, b)))
                                texts.append(ak_block_text(pp["page"], y0 + 0.5, y1 - 0.5))
                            ctxs.append(dict(kind="ctx", n=nctx, image=save(imgs, f"{base}-context{nctx}.png"),
                                             text="\n".join(texts), before_vraag=num))
                        # "N@>y": the lines above the context block ("Gebruik bron 12.")
                        # are rendered as a separate part, stacked onto the vraag
                        # without the gap the context block leaves behind
                        if cut is not None and cut[0] == ">":
                            split = []
                            for pp, ls in qparts:
                                hi = [l for l in ls if l[1] < cut[1]] if pp is p else []
                                lo = [l for l in ls if l not in hi]
                                if hi:
                                    split.append((pp, hi, False))
                                if lo:
                                    split.append((pp, lo, True))
                            qparts = split
                        parts = qparts
                    parts = [x if len(x) == 3 else (x[0], x[1], True) for x in parts]
                    imgs, texts = [], []
                    for pp, ls, isv in parts:
                        y0 = min(l[1] for l in ls)
                        y1 = max(l[3] for l in ls)
                        if pp is p and isv:
                            y0 = min(y0, v["y0"])
                            y1 = max(y1, v["y1"])
                        t, b = pad_range(pp["lines"], y0, y1, ls)
                        if pp["title"] is not None:
                            t = max(t, pp["head"] + 0.5)
                        keep = [l[:4] for l in ls]
                        if pp is p and isv:
                            keep.append((v["x0"], v["y0"], v["x1"], v["y1"]))
                        pw = window_for(windows, pp["page"])
                        imgs.append(render(pp["page"], t, b, pw,
                                           wipe=clamp_wipe(wipe_all_except(pp["page"], t, b, pw, keep), keep)))
                        texts.append(ak_block_text(pp["page"], y0 + 0.5, y1 - 0.5))
                    for l in intro + vl:
                        used.add(id(l))
                    questions.append(dict(number=num, image=save(imgs, f"{base}-vraag{num}.png"),
                                          text="\n".join(texts)))
                    cursor = max(l[3] for l in vl)
                rest = [l for l in qlines if l[1] >= cursor - 0.5 and id(l) not in used]
                if rest:
                    rest.sort(key=lambda l: (l[1], l[0]))
                    pending.append((p, rest))
            elif mode == "bron" and (qlines or (not p["heads"] and (p["images"] or p["draws"]))):
                # continuation of the previous bron on this page; also a page
                # with only figures and no text line at all (VWO-AK-23-II-O.pdf
                # p17: the two maps of bron 12a/12b under the headings on p16)
                last_bron["parts"].append((p, None, first_head_y))
            if p["heads"]:
                mode = "bron"
                if pending:
                    if args.carry:
                        orphan = list(pending)
                    else:
                        warnings.append(f"{blk['title']}: inleiding without vraag before bron pages: "
                                        + " / ".join(l[4] for _, ls in pending for l in ls)[:200])
                    pending = []
                groups = group_heads(p["heads"])
                for gi, g in enumerate(groups):
                    nexty = groups[gi + 1][0][1] if gi + 1 < len(groups) else None
                    nums = ["".join(BRON_RE.match(h[4]).groups()).lower() for h in sorted(g, key=lambda h: h[0])]
                    for i, n in enumerate(nums):
                        if (p["pno"], n) in renum:
                            warnings.append(f"p{p['pno']}: kop 'bron {n}' behandeld als bron "
                                            f"{renum[(p['pno'], n)]} (--renum)")
                            nums[i] = renum[(p["pno"], n)]
                    last_bron = dict(kind="bron", nums=nums, parts=[(p, g[0][1], nexty)])
                    if any((n, p["pno"]) in drop_bron for n in nums):
                        last_bron["dropped"] = True
                        warnings.append(f"bron {nums} op p{p['pno']} weggelaten (--drop-bron)")
                    ctxs.append(last_bron)
        if pending:
            warnings.append(f"{blk['title']}: trailing text without vraag: "
                            + " / ".join(l[4] for _, ls in pending for l in ls)[:200])

        # ---- render the bronnen
        ctxs = [c for c in ctxs if not c.get("dropped")]
        for c in ctxs:
            if c["kind"] != "bron":
                continue
            imgs, texts = [], []
            for p, ytop, ybot in c["parts"]:
                page = p["page"]
                win = window_for(windows, page)
                lo = ytop - 1 if ytop is not None else p["head"]
                hi = ybot - 1 if ybot is not None else p["limit"]
                if ytop is None:  # continuation: content above the first heading
                    hi = (ybot - 1) if ybot is not None else p["limit"]
                ls = [l for l in p["lines"] if lo <= l[1] < hi]
                boxes = [l[:4] for l in ls]
                boxes += [b for b in p["images"] if lo - 2 <= b[1] < hi]
                boxes += [d for d in p["draws"] if lo - 4 <= d[1] < hi]
                if not boxes:
                    continue
                y0 = min(b[1] for b in boxes)
                y1 = max(b[3] for b in boxes)
                t = max(y0 - 4, p["head"] + 0.5)
                b = y1 + 5
                if ybot is not None:
                    b = min(b, ybot - 1)
                # A text line that starts above the footer limit but runs a few
                # points past it (VWO-GS-25-I-O.pdf bron 8, "Gozewijn van Varick."
                # ends at y=761 with the footer limit at 752) must not be cut:
                # extend to the line's bottom; wipe_all_except() whites out any
                # footer element that falls inside the extra strip.
                ly1 = max((l[3] for l in ls), default=0)
                # a raster figure that runs into the footer band counts too
                ly1 = max([ly1] + [im[3] for im in p["images"] if lo - 2 <= im[1] < hi])
                # ... and so does a kader whose bottom line sits below the
                # footer top (VWO-AK-21-I-O.pdf bron 4: box to y=785.3, footer
                # images from y=774). The footer images themselves were
                # removed from the in-memory document (see main()). VWO-AK-21-III-O.pdf
                # bron 18: kader to y=790.5, hence limit + 25.
                kad = [d[3] for d in p["draws"] if lo - 4 <= d[1] < hi and d[3] < p["limit"] + 25]
                if kad and max(kad) > ly1:
                    ly1 = max(kad) + 1.0
                    b = min(max(b, ly1 + 1), ly1 + 1)
                b = min(b, max(p["limit"] + 2, ly1 + 1))
                keep = [(min(x[0] for x in boxes), y0, max(x[2] for x in boxes), y1)]
                wipe = wipe_all_except(page, t, b, win, keep)
                # Footer images (QR code, logo) that reach above the footer limit
                # fall inside the union keep box when the last bron line runs into
                # the footer (HAVO-GS-23-II-O.pdf bron 4): wipe them explicitly.
                for img in []:  # footer images are already deleted (main())
                    for r in page.get_image_rects(img[0]):
                        if r.y1 > p["limit"] + 5 and r.y0 < b and r.width < 150 and r.height < 80:
                            wipe.append((r.x0 - 1, max(r.y0 - 1, t), r.x1 + 1, b + 5))
                imgs.append(render(page, t, b, win, wipe=wipe))
                sl = check_crop(get_blocks(page), t, b)
                for s in sl:
                    if s["kind"] != "image" or s["bbox"][1] < p["limit"]:
                        warnings.append(f"bron {c['nums']} p{p['pno']}: crop slices {s['snippet'][:40]!r}")
                texts.append(ak_block_text(page, y0, y1))
            numtag = "-".join(str(n) for n in c["nums"])
            c["n"] = numtag
            c["image"] = save(imgs, f"{base}-bron{numtag}.png")
            c["text"] = "\n".join(texts)
            del c["parts"]
        # bron images: drop the "bron N" heading line from the text? keep it -- it is part of the bron
        draft["blocks"].append(dict(title=blk["title"], slug=tslug,
                                    context_blocks=ctxs, questions=questions))

    for mv in args.move:
        n, title = mv.split(":", 1)
        n = int(n)
        src = next(b for b in draft["blocks"] if any(q["number"] == n for q in b["questions"]))
        dst = next(b for b in draft["blocks"] if b["title"] == title)
        qq = next(q for q in src["questions"] if q["number"] == n)
        src["questions"].remove(qq)
        new = f"{prefix}-{dst['slug']}-vraag{n}.png"
        os.rename(os.path.join(imgdir, qq["image"]), os.path.join(imgdir, new))
        qq["image"] = new
        dst["questions"].append(qq)
        dst["questions"].sort(key=lambda q: q["number"])
        warnings.append(f"vraag {n} verplaatst van {src['title']!r} naar {title!r} (--move)")
    if orphan:
        warnings.append("orphan inleiding never used: " + " / ".join(l[4] for _, ls in orphan for l in ls)[:200])
    draft["width"] = sorted(widths)
    json.dump(draft, open(os.path.join(outdir, "draft.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    allq = sorted(q["number"] for b in draft["blocks"] for q in b["questions"])
    print("widths:", sorted(widths))
    for b in draft["blocks"]:
        print(f"{b['title']!r}: vragen {[q['number'] for q in b['questions']]}, "
              f"ctx {[c.get('n') if c['kind']=='ctx' else 'bron'+str(c['n']) for c in b['context_blocks']]}")
    if allq != list(range(1, max(allq) + 1)):
        warnings.append(f"vraagnummers niet 1..N: {allq}")
    for w in warnings:
        print("WARNING:", w)


if __name__ == "__main__":
    main()
