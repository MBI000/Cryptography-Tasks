"""Crop one PNG 'snapshot' per question out of the tutorial PDFs.

Usage: python3 snap_questions.py <pdf> <task_number> <out_dir>
Every question is located from the text layer (line starting with 'Q<n>.'),
cropped from its first line to the line before the next marker (next question,
part header, worksheet title, answer blank, appendix) and stitched across pages.
"""
import re, sys, os, warnings
warnings.filterwarnings("ignore")
import pymupdf as fitz
from PIL import Image

pdf, task, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
os.makedirs(out, exist_ok=True)
doc = fitz.open(pdf)
FOOT = 780            # footer (Arabic faculty name + page no.) starts below this
lines = []
for pno, page in enumerate(doc):
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0: continue
        for ln in b["lines"]:
            t = "".join(s["text"] for s in ln["spans"]).strip()
            x0, y0, x1, y1 = ln["bbox"]
            if not t or y0 >= FOOT: continue
            lines.append((pno, y0, y1, t))
lines.sort(key=lambda r: (r[0], r[1]))

QSTART = re.compile(r"^Q(\d+)\.")
PART   = re.compile(r"^Part \d")
STOP   = re.compile(r"^(Q\d+ —|Appendix|Lecture 1 — Quick|Working|_{5,}|Continued|AES round-by-round|Student Name)")
is_marker = lambda t: bool(QSTART.match(t) or PART.match(t) or STOP.match(t))

n_done = 0
for i, (pno, y0, y1, t) in enumerate(lines):
    m = QSTART.match(t)
    if not m: continue
    q = int(m.group(1))
    start = i
    # Tutorial 6, Q13/Q14 share the 'Part 7' context box printed above Q13
    if task == 6 and q == 13:
        j = i
        while j > 0 and not PART.match(lines[j][3]): j -= 1
        start = j
    seg = {}
    k = i + 1
    while k < len(lines) and not is_marker(lines[k][3]): k += 1
    for pn, a, b, _ in lines[start:k]:
        lo, hi = seg.get(pn, (a, b)); seg[pn] = (min(lo, a), max(hi, b))
    imgs = []
    for pn, (a, b) in seg.items():
        clip = fitz.Rect(28, max(a - 3, 0), 567, min(b + 3, FOOT))
        pix = doc[pn].get_pixmap(matrix=fitz.Matrix(2, 2), clip=clip)
        pix.save("/tmp/_seg.png"); imgs.append(Image.open("/tmp/_seg.png").convert("RGB").copy())
    W = max(im.width for im in imgs); H = sum(im.height for im in imgs)
    canvas = Image.new("RGB", (W, H), "white"); y = 0
    for im in imgs: canvas.paste(im, (0, y)); y += im.height
    canvas = canvas.convert("P", palette=Image.ADAPTIVE, colors=32)
    canvas.save(os.path.join(out, f"q{q:02d}.png"), optimize=True)
    n_done += 1
print(f"{os.path.basename(pdf)}: {n_done} snapshots -> {out}")
