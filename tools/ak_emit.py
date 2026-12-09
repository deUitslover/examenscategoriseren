"""STAP 2B-6 for one VWO or HAVO Aardrijkskunde exam (level and kaart file
prefix follow the slug: havo-... -> "HAVO", "aardrijkskunde-havo-"). Derived from gs_emit.py; additions:
  - KAARTEN in the annotation file: maps from the kaartenkatern, rendered to
    WebP with ak_kaart.render_kaart() (once per map, even if two opgaven use it):
        KPDF = "pdfs/VWO-AK-21-I-K.pdf"
        KAARTEN = {"pt": dict(page=11, slug="aarde-platentektoniek",
                              title="Aarde Platentektoniek", rotate=0, clip=None,
                              desc="...text_content...")}
    and per opgave  "kaarten": [("pt", [9, 15]), ...]  in the order the opgave
    first needs them -> block_type 'kaart', label "Kaart N: <title>", linked to
    exactly those vragen, placed after the bronnen in context_block_ids.
    Checked: every vraag with "kaartenkatern" in its text has a kaart, and no
    other vraag has one.
  - bron tags may carry a letter ("12a"); "bron 12" links 12a, 12b and 12c.
Writes kaarten.json (file sizes) next to insert.sql for the PR.

Original gs_emit.py docstring follows.

STAP 3-6 for one VWO or HAVO Geschiedenis exam (level taken from SOURCE): combine output/<slug>/draft.json
(from gs_build.py) with an annotation file into insert.sql, manifest.json
and payload.json (the insert_full_exercise RPC payload).

Context linking (STAP 3) is done here automatically, per themablok:
  - every bron is linked to each vraag whose vraagblok text names it
    ("Gebruik bron 5.", "Gebruik bron 9 opnieuw.", "(zie bron 5)",
    "bron 7 en de gebeurtenissen ..."); a bron no vraag names goes to the
    LAST vraag of the block (reported, so it can be checked);
  - a context block made with gs_build.py --ctx N is linked to vraag N;
  - "links" in the annotation adds extra links, e.g. {17: ["c1"]} for
    "Gebruik bron 7 en de gebeurtenissen van vraag 16".
  Order per vraag: context blocks in PDF order, then bronnen by number.

Annotation file (Python, loaded with runpy):
    SOURCE = "VWO Geschiedenis 2022-I"
    EX = {
      "<exact block title>": {
        "labels": {"c1": "...", "b5": "bron 5: ..."},
        "text": {"b3": "full text_content override", "q4": "..."},   # optional
        "desc": {"b3": "neutral description of the image"},          # optional,
                 # inserted after the bron's inleiding (first paragraph)
        "note": {"b7": "⚠️ CONTROLEREN: ...", "q8": "..."},         # optional, appended
                 # to a context block's text_content or a vraag's question_text
        "links": {17: ["c1"]},                                      # optional
        "q": {n: (["<subdomein>", ...], ["kw", ...], "summary"), ...},
      },
    }
    MISSING = [1, 17]   # optional: vraagnummers that are NOT in the -O.pdf
                        # (VWO-GS-23-II-O.pdf lacks the whole "Door de tijd heen"
                        # block); the 1..N check then expects exactly these gaps.

Usage: python3 tools/gs_emit.py output/<slug> tools/annotations/<slug>.py
"""

import json
import os
import re
import runpy
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ak_kaart import render_kaart  # noqa: E402

SUBDOMAINS_VWO = {
    "Samenhang en verscheidenheid in de wereld": "Wereld",
    "De aarde als natuurlijk systeem; samenhangen en diversiteit": "Aarde",
    "Afbakening en gebiedskenmerken (Zuid-Amerika)": "Gebieden",
    "Nationale en regionale vraagstukken": "Leefomgeving",
}
# HAVO (syllabus HAVO 2027): other names, Brazilië instead of Zuid-Amerika
SUBDOMAINS_HAVO = {
    "Samenhangen en verschillen in de wereld": "Wereld",
    "Samenhangen en verschillen op aarde": "Aarde",
    "Gebiedskenmerken": "Ontwikkelingsland (Brazilië)",
    "Nationale en regionale vraagstukken": "Leefomgeving",
}
SUBDOMAINS = SUBDOMAINS_VWO  # kept for importers; main() picks per level

BRON_REF = re.compile(r"\bbronn?e?n?\s+(\d+(?:\s*(?:,|en|tot en met)\s*\d+)*)", re.I)


def clean(text):
    lines = [l.strip() for l in text.split("\n")]
    while lines and lines[-1] in ("−", "-", ""):
        lines.pop()
    text = "\n".join(lines)
    text = re.sub(r"[ \t]{2,}", " ", text)
    return text.replace("''", "'").replace("'", "''").replace("$$", "$ $")


def q(s):
    return "$$" + s + "$$"


def bron_refs(text):
    nums = set()
    for m in BRON_REF.finditer(text):
        g = m.group(1)
        for a, b in re.findall(r"(\d+)\s*tot en met\s*(\d+)", g):
            nums |= set(range(int(a), int(b) + 1))
        nums |= {int(x) for x in re.findall(r"\d+", g)}
    return nums


def main():
    outdir, annpath = sys.argv[1], sys.argv[2]
    draft = json.load(open(os.path.join(outdir, "draft.json"), encoding="utf-8"))
    ann = runpy.run_path(annpath)
    source = ann["SOURCE"]
    subject = "Aardrijkskunde"
    # level follows the slug: havo-aardrijkskunde-... -> HAVO, otherwise VWO (as before)
    m = re.search(r"(vwo|havo)-aardrijkskunde-(\d{4})-([ivx]+)$", outdir.rstrip("/"))
    lv = m.group(1) if m else "vwo"
    level = lv.upper()
    SUBDOMAINS = SUBDOMAINS_HAVO if lv == "havo" else SUBDOMAINS_VWO
    if not source.startswith(level + " "):
        sys.exit(f"SOURCE {source!r} does not match level {level}")
    kmeta = ann.get("KAARTEN", {})
    kfiles = {}
    m = re.search(r"(\d{4})-([ivx]+)$", outdir.rstrip("/"))
    kprefix = f"aardrijkskunde-{lv}-{m.group(1)}-{m.group(2)}-kaart-"
    for kk, km in kmeta.items():
        fname = kprefix + km["slug"] + ".webp"
        info = render_kaart(ann["KPDF"], km["page"], os.path.join(outdir, "images", fname),
                            clip=km.get("clip"), rotate=km.get("rotate", 0))
        info["title"] = km["title"]
        info["page"] = km["page"] + 1
        kfiles[kk] = info
        print(f"kaart {fname}: {info['size_bytes']/1e6:.2f} MB {info['width']}x{info['height']} "
              f"dpi {info['dpi']} q{info['quality']}")
    exs, ctxs, qs, manifest, problems, notes = [], [], [], [], [], []
    for blk in draft["blocks"]:
        a = ann["EX"][blk["title"]]
        ex_id = str(uuid.uuid4())
        exs.append({"id": ex_id, "subject_name": subject, "level": level,
                    "title": blk["title"], "source": source})
        key = {}
        order = []
        for c in blk["context_blocks"]:
            k = ("b" if c["kind"] == "bron" else "c") + str(c["n"])
            cid = str(uuid.uuid4())
            key[k] = cid
            order.append(k)
            text = a.get("text", {}).get(k, c["text"])
            if k in a.get("desc", {}):
                text = text + "\n" + a["desc"][k]
            if k in a.get("note", {}):
                text = text + "\n" + a["note"][k]
            if k not in a["labels"]:
                problems.append(f"{blk['title']}: no label for {k}")
            ctxs.append({"id": cid, "exercise_id": ex_id, "label": a["labels"].get(k, k),
                         "image_url": c["image"], "text_content": clean(text),
                         "block_type": "inline"})
        bronkeys = {}
        for k in order:
            if k.startswith("b"):
                for n in k[1:].split("-"):
                    bronkeys.setdefault(int(re.match(r"\d+", n).group(0)), []).append(k)
        links = {}
        nums = [qq["number"] for qq in blk["questions"]]
        for qq in blk["questions"]:
            n = qq["number"]
            l = set()
            for b in bron_refs(qq["text"]):
                if b in bronkeys:
                    l |= set(bronkeys[b])
                else:
                    notes.append(f"vraag {n} noemt bron {b}, die niet in blok {blk['title']!r} staat")
            l |= set(a.get("links", {}).get(n, []))
            links[n] = l
        for c in blk["context_blocks"]:
            if c["kind"] == "ctx":
                links[c["before_vraag"]].add("c" + str(c["n"]))
        for k in order:
            if not any(k in v for v in links.values()):
                links[nums[-1]].add(k)
                notes.append(f"{blk['title']}: {k} door geen vraag genoemd -> gekoppeld aan vraag {nums[-1]}")
        kord = []
        for kn, (kk, kq) in enumerate(a.get("kaarten", []), 1):
            ck = "k" + kk
            cid = str(uuid.uuid4())
            key[ck] = cid
            kord.append(ck)
            km = kmeta[kk]
            ctxs.append({"id": cid, "exercise_id": ex_id, "label": f"Kaart {kn}: {km['title']}",
                         "image_url": os.path.basename(kfiles[kk]["path"]),
                         "text_content": clean(km["desc"]), "block_type": "kaart"})
            for n in kq:
                if n not in links:
                    problems.append(f"kaart {kk}: vraag {n} not in {blk['title']!r}")
                else:
                    links[n].add(ck)
        for qq in blk["questions"]:
            n = qq["number"]
            hask = any(k in links[n] for k in kord)
            if ("kaartenkatern" in qq["text"].lower()) != hask:
                problems.append(f"vraag {n}: kaartenkatern in text={'kaartenkatern' in qq['text'].lower()} but kaart linked={hask}")
        for qq in blk["questions"]:
            n = qq["number"]
            if n not in a["q"]:
                problems.append(f"vraag {n}: no annotation")
                continue
            subs, kws, summ = a["q"][n]
            for s in subs:
                if s not in SUBDOMAINS:
                    problems.append(f"vraag {n}: unknown subdomain {s!r}")
            if not (4 <= len(kws) <= 8):
                problems.append(f"vraag {n}: {len(kws)} keywords")
            ordered = [k for k in order if k.startswith("c") and k in links[n]]
            ordered += sorted([k for k in order if k.startswith("b") and k in links[n]],
                              key=lambda k: (int(re.match(r"\d+", k[1:]).group(0)), k))
            ordered += [k for k in kord if k in links[n]]
            text = a.get("text", {}).get(f"q{n}", qq["text"])
            if f"q{n}" in a.get("note", {}):  # e.g. a bron the vraag needs is missing from the PDF
                text = text + "\n" + a["note"][f"q{n}"]
            qs.append({"id": str(uuid.uuid4()), "exercise_id": ex_id, "question_number": n,
                       "topics": [{"domain": SUBDOMAINS.get(s, "?"), "subdomain": s} for s in subs],
                       "keywords": kws, "question_summary": summ,
                       "question_image_url": qq["image"], "question_text": clean(text),
                       "context_block_ids": [key[k] for k in ordered]})
            notes.append(f"  vraag {n}: {ordered}")
        manifest.append({"title": blk["title"], "question_numbers": nums,
                         "kaarten": [c["label"] for c in ctxs
                                     if c["exercise_id"] == ex_id and c["block_type"] == "kaart"]})
    allnums = sorted(n for m in manifest for n in m["question_numbers"])
    missing = sorted(ann.get("MISSING", []))
    if sorted(allnums + missing) != list(range(1, len(allnums) + len(missing) + 1)):
        problems.append(f"question numbers not 1..N: {allnums}")
    if problems:
        print("\n".join(problems))
        sys.exit(1)

    out = ["insert into practice_exercises (id, subject_name, level, title, source) values"]
    out.append(",\n".join(f"  ('{e['id']}', $${subject}$$, $${level}$$, {q(e['title'])}, {q(source)})"
                          for e in exs) + ";\n")
    out.append("insert into practice_context_blocks (id, exercise_id, label, image_url, text_content, block_type) values")
    out.append(",\n".join(
        f"  ('{c['id']}', '{c['exercise_id']}', {q(c['label'])},\n   {q(c['image_url'])},\n"
        f"   {q(c['text_content'])}, '{c['block_type']}')" for c in ctxs) + ";\n")
    out.append("insert into practice_questions (id, exercise_id, question_number, topics, keywords, "
               "question_summary, question_image_url, question_text, context_block_ids) values")

    def arr(ids):
        return "array[" + ", ".join(f"'{i}'" for i in ids) + "]::uuid[]"
    out.append(",\n".join(
        f"  ('{x['id']}', '{x['exercise_id']}', {x['question_number']},\n"
        f"   '{json.dumps(x['topics'], ensure_ascii=False)}'::jsonb,\n"
        f"   '{json.dumps(x['keywords'], ensure_ascii=False)}'::jsonb,\n"
        f"   {q(x['question_summary'])},\n"
        f"   {q(x['question_image_url'])}, {q(x['question_text'])}, {arr(x['context_block_ids'])})"
        for x in qs) + ";\n")
    with open(os.path.join(outdir, "insert.sql"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    with open(os.path.join(outdir, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump({"source": source, "subject_name": subject, "level": level,
                   "exercises": manifest}, f, ensure_ascii=False, indent=2)

    def unq(s):
        return s.replace("''", "'")
    for c in ctxs:
        c["text_content"] = unq(c["text_content"])
    for x in qs:
        x["question_text"] = unq(x["question_text"])
    with open(os.path.join(outdir, "payload.json"), "w", encoding="utf-8") as f:
        json.dump({"exercises": exs, "context_blocks": ctxs, "questions": qs}, f,
                  ensure_ascii=False, indent=1)
    with open(os.path.join(outdir, "kaarten.json"), "w", encoding="utf-8") as f:
        json.dump(kfiles, f, ensure_ascii=False, indent=1)
    print("\n".join(notes))
    print(f"ok: {len(exs)} exercises, {len(ctxs)} context blocks, {len(qs)} questions")


if __name__ == "__main__":
    main()
