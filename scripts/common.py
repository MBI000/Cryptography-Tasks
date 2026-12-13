import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORD = {1:"1st",2:"2nd",3:"3rd",4:"4th",5:"5th",6:"6th",7:"7th"}

def img(task, q):
    return f"![Q{q} snapshot](assets/task{task}/q{q:02d}.png)"

def table(head, rows):
    out = ["| " + " | ".join(map(str, head)) + " |", "|" + "|".join(["---"] * len(head)) + "|"]
    out += ["| " + " | ".join(map(str, r)) + " |" for r in rows]
    return "\n".join(out)

def grid(rows, head=None):
    """Monospace grid inside a code block."""
    return "```\n" + "\n".join((" ".join(f"{c:>2}" for c in r)) for r in rows) + "\n```"

def write(task, body):
    path = os.path.join(ROOT, f"{ORD[task]} Task.md")
    with open(path, "w", encoding="utf-8") as f: f.write(body.rstrip() + "\n")
    print("wrote", path, len(body))

def header(task, title, subtitle, sheet, notes=""):
    return f"""# {ORD[task]} Task — {title}

> **CSS301 — Cryptography** · {subtitle}
> Source sheet: `{sheet}`
{notes}
"""
