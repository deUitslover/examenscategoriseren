"""Locate and crop model-answer sections in an ExamenCentraal VWO Natuurkunde
correctievoorschrift (CV) PDF, per question number.

Question markers in these PDFs are inconsistent at the block/line level
(PyMuPDF sometimes merges a whole "Opmerking + next question" run into one
block, and two-digit numbers land on the same line as "maximumscore" while
single-digit numbers get their own line) -- this module works at the
line level and matches a regex that tolerates both layouts.
"""

import re


def get_lines(doc):
    """All non-empty lines across the doc as (page_index, y0, y1, text),
    sorted by (page, y0) -- NOT get_text('dict') block order, which is not
    reliably sorted top-to-bottom (footer page-number blocks can appear
    first in the raw block list)."""
    out = []
    for pi in range(len(doc)):
        page = doc[pi]
        for b in page.get_text("dict")["blocks"]:
            if b.get("type") != 0:
                continue
            for l in b["lines"]:
                text = "".join(s["text"] for s in l["spans"])
                if not text.strip():
                    continue
                out.append((pi, l["bbox"][1], l["bbox"][3], text))
    out.sort(key=lambda t: (t[0], t[1]))
    return out


def find_question_starts(lines, question_numbers):
    """Return {n: (page_index, y0)} for each n in question_numbers, found
    in order. A match is a line whose stripped text is exactly "N" (with
    'maximumscore' appearing within the next few lines) or that starts
    with "N" followed by optional punctuation/space then 'maximumscore'
    on the SAME line (two-digit numbers are laid out this way).

    Also matches a multiple-choice row, which has no 'maximumscore' text
    at all -- just "N" followed by the single correct-answer letter (e.g.
    "24 D"), since the Vraag/Antwoord/Scores table renders the vraagnummer
    and antwoord-letter as two spans on one line with nothing else (seen
    throughout HAVO-NAT-22-I-CV.pdf: questions 2 and 24 are MC and have no
    maximumscore marker anywhere nearby). The vraagnummer and antwoord
    letter render as two SEPARATE lines at the same y0 (one per table
    column, e.g. "2" at x0=73 immediately followed in reading order by "C"
    at x0=95), not one merged "2 C" line -- so this looks one line ahead
    for a bare A-E line sharing the marker's own y0. But elsewhere in the
    SAME document (e.g. "13 C ") the two spans DO land in one merged line,
    so a same-line "N LETTER" pattern is checked too. Without either, the
    scan runs straight past the MC row and finds no match for it at all.
    """
    starts = {}
    cursor = 0
    for n in question_numbers:
        pat = re.compile(rf"^{n}\b[\s.]*(maximumscore\b.*)?$", re.IGNORECASE)
        bare_pat = re.compile(rf"^{n}$")
        # A-F, not A-E: VWO-BIO-16-I-CV.pdf has six-option MC questions
        # (e.g. question 22's answer is "F"), matching the range crop_frame
        # .find_vraag_lines already uses for the same reason.
        letter_pat = re.compile(r"^[A-F]$")
        # A bare answer letter followed by a scoring note on the SAME line
        # (seen on VWO-BIO-18-I-CV.pdf, question 10: "C altijd 2 punten
        # toekennen" immediately above the "10" marker line) -- not just a
        # lone letter, so letter_pat alone misses it.
        letter_note_pat = re.compile(r"^[A-F]\s+\S")
        merged_mc_pat = re.compile(rf"^{n}\s+[A-F]$")
        # Layout from 2026 on (VWO-AK-26-I-CV.pdf): no "Vraag / Antwoord /
        # Scores" header row; every answer starts with a row "Vraag" + bold
        # "N" + "maximumscore K", where "Vraag" and "N" are usually two
        # separate lines at the same y0 (sometimes merged into "Vraag N").
        # Matched first and only on lines starting with "Vraag", so older
        # layouts (whose header "Vraag" line is followed by "Antwoord", not
        # a number) are unaffected.
        vraag_merged_pat = re.compile(rf"^Vraag\s+{n}\b")
        found = None
        for i in range(cursor, len(lines)):
            pi, y0, y1, text = lines[i]
            t = text.strip()
            if vraag_merged_pat.match(t):
                found = (pi, y0)
                cursor = i + 1
                break
            if t == "Vraag":
                nxt = [
                    lines[j] for j in range(i + 1, min(len(lines), i + 4))
                    if lines[j][0] == pi and abs(lines[j][1] - y0) < 1.5
                ]
                if any(w[3].strip() == str(n) for w in nxt):
                    found = (pi, y0)
                    cursor = i + 1
                    break
            if merged_mc_pat.match(t):
                found = (pi, y0)
                cursor = i + 1
                break
            if bare_pat.match(t):
                # A bare vraagnummer next to a bare answer-letter is a
                # multiple-choice row (Vraag/Antwoord/Scores table, no
                # "maximumscore" text at all). Normally the letter is the
                # NEXT line, but on at least one ExamenCentraal CV
                # (VWO-BIO-16-I-CV.pdf, question 4: "C" then "4") the
                # letter's bbox y0 sits a hair ABOVE the number's, so it
                # sorts as the PREVIOUS line instead -- the same baseline-
                # jitter-flips-the-sort-order issue as the "maximumscore"
                # case above. Check both neighbours (same page, near-equal
                # y0) so either layout is recognised.
                # Tolerance widened from 0.5 to 1.5: VWO-BIO-16-I-CV.pdf's
                # "C" / "4" pair (question 4) sits 0.98pt apart, same order
                # of magnitude as the "maximumscore"/number jitter above --
                # still far short of a real inter-line gap (13pt+).
                #
                # Widened from checking only lines[i-1]/lines[i+1] to a
                # small same-page window (VWO-BIO-21-I-CV.pdf, question 1):
                # the row's Scores-column digit can itself land BETWEEN the
                # answer-letter and the vraagnummer in sort order (letter
                # "A" and score "2" both at y0=149.75, vraagnummer "1" at
                # y0=150.73 -- so the letter is TWO positions back, not
                # one), which the single-neighbour check silently missed.
                # A missed MC row here is not just a missed match: the scan
                # then falls through to the generic "pat" branch below,
                # whose own forward window (lines[i:i+4]) can latch onto a
                # LATER, unrelated question's "maximumscore" line that
                # happens to fall within 4 lines of some coincidental later
                # bare "N" (e.g. a scoring-point value equal to N) --
                # producing a confidently-wrong start position with no
                # error raised at all. Scanning a wider same-page,
                # near-equal-y0 window up to 3 lines either side (still far
                # inside a real single visual row, far short of the 13pt+
                # gap to the next row) finds the letter regardless of which
                # column's value the sort happened to place in between.
                window = [
                    (j, lines[j]) for j in range(max(0, i - 3), min(len(lines), i + 4))
                    if j != i
                ]
                letter_hit = None
                for j, (wpi, wy0, wy1, wtext) in window:
                    if wpi != pi or abs(wy0 - y0) >= 1.5:
                        continue
                    wt = wtext.strip()
                    if letter_pat.match(wt) or letter_note_pat.match(wt):
                        letter_hit = (j, wy0)
                        break
                if letter_hit is not None:
                    j, ly0 = letter_hit
                    # Use the earlier of the two y0's (usually the letter's,
                    # per the jitter noted above) as the true top of this
                    # row, so compute_segments' resulting crop never starts
                    # a hair below the row's real top edge.
                    found = (pi, min(y0, ly0))
                    cursor = max(i, j) + 1
                    break
                if found is None and i > 1:
                    # A THIRD MC row layout, seen throughout
                    # VWO-BIO-21-II-CV.pdf (every single MC question in
                    # that document, e.g. question 12: "A" (y0=736.50),
                    # "2" (y0=736.50, the score), "12" (y0=737.48, this
                    # line)): the row's own score digit sits BETWEEN the
                    # answer text and the vraagnummer line, all three at
                    # (near-)equal y0. The letter_hit search just above only
                    # matches a single A-F letter or "LETTER + note" line,
                    # so it never reaches the answer text one line further
                    # back when that text isn't shaped like a plain letter.
                    # This layout also carries a multi-letter accepted
                    # answer, "D of B" (question 30, same document), which
                    # letter_pat/letter_note_pat cannot match at all since
                    # it isn't a single A-F letter. Fix: within this
                    # near-equal-y0 3-line cluster, any line that is NOT
                    # itself a bare integer (i.e. not another score/
                    # vraagnummer digit) is the row's answer text, whatever
                    # it says.
                    p2i, p2y0, p2y1, p2text = lines[i - 2]
                    mid_pi, mid_y0, mid_y1, mid_text = lines[i - 1]
                    if (
                        p2i == pi and mid_pi == pi
                        and abs(p2y0 - y0) < 1.5 and abs(mid_y0 - y0) < 1.5
                        and not re.match(r"^\d+$", p2text.strip())
                        and re.match(r"^\d+$", mid_text.strip())
                    ):
                        found = (pi, min(y0, p2y0, mid_y0))
                        cursor = i + 1
                        break
            if pat.match(t):
                if "maximumscore" in t.lower():
                    found = (pi, y0)
                    cursor = i + 1
                    break
                else:
                    # Look one line BACK as well as three forward: on at
                    # least one ExamenCentraal CV (VWO-BIO-16-I-CV.pdf) the
                    # "maximumscore" line's bbox y0 sits a hair ABOVE the
                    # vraagnummer line's own y0 (baseline jitter between the
                    # two different font sizes), the mirror image of the
                    # vraag-marker row jitter already documented in
                    # crop_frame.find_vraag_lines. A forward-only window
                    # then misses the marker's own real "maximumscore" line
                    # entirely and silently latches onto some unrelated
                    # later line that happens to equal str(n) (e.g. a "1"
                    # scorepunt value), producing a wrong-but-no-error start
                    # position. Checking one line back (same page only, so
                    # a previous page's trailing content can never bleed
                    # in) fixes this without weakening the forward check.
                    prev = lines[i - 1] if i > 0 and lines[i - 1][0] == pi else None
                    window = ([prev] if prev else []) + lines[i : i + 4]
                    if any("maximumscore" in w[3].lower() for w in window):
                        # If the preceding line is the one that actually
                        # carries "maximumscore", its y0 is the row's real
                        # top edge (see note above) -- use it, not the
                        # vraagnummer line's own (later) y0.
                        row_y0 = prev[1] if prev and "maximumscore" in prev[3].lower() else y0
                        found = (pi, min(y0, row_y0))
                        cursor = i + 1
                        break
        if found is None:
            raise ValueError(f"no start marker found for question {n}")
        starts[n] = found
    return starts


def get_header_bottom(page, default=20.0):
    """y1 of the repeating 'Vraag / Antwoord / Scores' header row, i.e. the
    y-coordinate below which real content starts on a page.

    default: used only when this page has no repeating header at all --
    seen on an orphan continuation page in HAVO-NAT-22-II-CV.pdf (page
    index 6), which carries just the last scoring bullet of the previous
    question spilling over from the prior page, starting at y0=52 with no
    "Vraag / Antwoord / Scores" row above it. The old default of 89.0
    (the normal header's own bottom edge) silently excluded that bullet
    from compute_segments' content_bottoms scan (ly0=52 < 89), which then
    made the whole page look content-free and get discarded by the
    trailing-empty-segment filter -- dropping a real scoring point from
    the answer. A near-zero default has no such blind spot: it only
    widens the accepted y-range on pages that lack the header text to
    begin with, so it can never re-swallow a real header row (which is
    still detected and skipped normally wherever it's actually present).
    """
    for b in page.get_text("dict")["blocks"]:
        if b.get("type") != 0:
            continue
        for l in b["lines"]:
            text = "".join(s["text"] for s in l["spans"]).strip()
            if text == "Scores":
                return l["bbox"][3] + 2
    return default


def compute_segments(doc, lines, starts, question_numbers, footer_tops, known_titles):
    """Return {n: [(page_index, y0, y1), ...]} in reading order.

    known_titles: set of exact exercise-title strings that can appear as a
    line of their own -- used to detect and discard a spurious trailing
    page-segment that would otherwise swallow the NEXT exercise's title
    line (see module docstring: a question's answer can legitimately end
    well before the page footer, leaving the rest of the page blank until
    the next exercise's title + first question start further down or on
    a later page).
    """
    segments = {}
    header_bottoms = {}
    for n_i, n in enumerate(question_numbers):
        sp, sy = starts[n]
        if n_i + 1 < len(question_numbers):
            np_, ny = starts[question_numbers[n_i + 1]]
        else:
            np_, ny = None, None

        segs = []
        page = sp
        y0 = sy
        while True:
            if np_ is not None and page == np_:
                segs.append((page, y0, ny))
                break
            footer_y1 = footer_tops.get(page, doc[page].rect.height)
            # Tighten to the actual last line of content on this page
            # instead of always reaching down to the footer -- a question
            # can legitimately finish well above the footer, leaving the
            # rest of the page blank until the next exercise/question
            # further down or on a later page.
            content_bottoms = [
                ly1
                for lpi, ly0, ly1, ltext in lines
                if lpi == page and ly0 >= y0 and ly0 < footer_y1
            ]
            y1 = min(footer_y1, max(content_bottoms) + 15) if content_bottoms else footer_y1
            segs.append((page, y0, y1))
            if np_ is None:
                break
            page += 1
            if page not in header_bottoms:
                header_bottoms[page] = get_header_bottom(doc[page])
            y0 = header_bottoms[page]
            if page > np_:
                # safety net, should not happen
                break

        # Discard any trailing segment whose first real line is a known
        # exercise title -- that means the question's content actually
        # ended on the previous segment and this page-run is just the
        # next exercise's front matter.
        while len(segs) > 1:
            pg, sy0, sy1 = segs[-1]
            first_line = None
            for lpi, ly0, ly1, ltext in lines:
                if lpi != pg:
                    continue
                if ly0 >= sy0 - 1 and ly1 <= sy1 + 1:
                    first_line = ltext.strip()
                    break
                if ly0 > sy1:
                    break
            if first_line is not None and first_line in known_titles:
                segs.pop()
            else:
                break

        # Discard trailing segments that contain no real text at all (just
        # the blank gap between a page's repeating header row and the next
        # question's marker, when this question's content already fully
        # ended on the previous page).
        while len(segs) > 1:
            pg, sy0, sy1 = segs[-1]
            has_content = any(
                lpi == pg and ly0 >= sy0 - 1 and ly1 <= sy1 + 1
                for lpi, ly0, ly1, ltext in lines
            )
            if not has_content:
                segs.pop()
            else:
                break

        segments[n] = segs
    return segments
