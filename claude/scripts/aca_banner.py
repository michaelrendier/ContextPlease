#!/usr/bin/env python3
"""aca_banner.py -- place the standard retraction banner (ACA protocol, section 5 step 3) at the top of documents and code files that carry a retracted claim.

The text below the banner is kept as written; nothing is deleted. Placement is idempotent: a file whose head already carries the marker ``(ACA-NNN)`` + "RETRACTED"
is skipped. Each placement is appended to ``INFRACTIONS.md`` (section "ACA-NNN banners") so the propagation is itself on the public record.

  python3 aca_banner.py --aca ACA-021 --text "SHORT CLAIM ..." --url URL [--part] [--dry] FILE [FILE ...]

File kinds: .md (blockquote after the first heading), .py (comment block after a shebang/encoding line, above the module docstring), .ipynb (a new first markdown cell),
.txt/other (plain lines at the top), .html (a banner div after <body>).
"""
import argparse, datetime, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
INF = os.path.normpath(os.path.join(HERE, "..", "..", "INFRACTIONS.md"))


def text_banner(aca, text, url, part, date):
    head = f"RETRACTED{' IN PART' if part else ''} {date} ({aca})."
    return head, f"{text} Autopsy, replacement and tests: {url} . The text below is kept as written."


def already(head_text, aca):
    return re.search(r"RETRACTED[^\n]{0,30}\(" + re.escape(aca) + r"\)", head_text[:6000]) is not None


def place(path, aca, text, url, part, date, dry):
    head, body = text_banner(aca, text, url, part, date)
    ext = os.path.splitext(path)[1].lower()
    raw = open(path, encoding="utf-8", errors="replace").read()
    if ext == ".ipynb":
        nb = json.loads(raw)
        first = "".join(nb["cells"][0].get("source", [])) if nb.get("cells") else ""
        if already(first, aca):
            return "skip"
        cell = {"cell_type": "markdown", "metadata": {}, "source": [f"> **{head}** {body}"]}
        nb["cells"].insert(0, cell)
        if not dry:
            indent = 1 if raw.startswith('{\n "') else 2
            out = json.dumps(nb, ensure_ascii=False, indent=indent) + ("\n" if raw.endswith("\n") else "")
            open(path, "w", encoding="utf-8").write(out)
        return "ok"
    if already(raw, aca):
        return "skip"
    if ext == ".md":
        lines = raw.split("\n")
        k = next((i for i, l in enumerate(lines) if l.startswith("#")), None)
        ins = ["", f"> **{head}** {body}", ""]
        new = ins + lines if k is None else lines[:k + 1] + ins + lines[k + 1:]
        out = "\n".join(new)
    elif ext == ".py":
        lines = raw.split("\n")
        k = 0
        while k < len(lines) and (lines[k].startswith("#!") or re.match(r"#.*coding[:=]", lines[k])):
            k += 1
        block = [f"# {head} {body}"]
        out = "\n".join(lines[:k] + block + lines[k:])
    elif ext in (".html", ".htm"):
        div = f'<div style="border:2px solid #f00;background:#fee;color:#000;padding:8px;margin:8px;font:14px sans-serif"><b>{head}</b> {body}</div>'
        m = re.search(r"<body[^>]*>", raw, re.I)
        out = raw[:m.end()] + "\n" + div + raw[m.end():] if m else div + "\n" + raw
    elif ext == ".tex":
        out = "\n".join("% " + l for l in (head + " " + body).split("\n")) + "\n" + raw
    else:
        out = f"{head} {body}\n\n" + raw
    if not dry:
        open(path, "w", encoding="utf-8").write(out)
    return "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--aca", required=True); ap.add_argument("--text", required=True); ap.add_argument("--url", required=True)
    ap.add_argument("--part", action="store_true"); ap.add_argument("--dry", action="store_true"); ap.add_argument("--no-log", action="store_true")
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    date = datetime.date.today().isoformat()
    done = []
    for f in a.files:
        try:
            r = place(f, a.aca, a.text, a.url, a.part, date, a.dry)
        except Exception as e:  # report, never hide
            r = "ERROR " + str(e)[:80]
        print(f"{r:6s} {f}")
        if r == "ok":
            done.append(f)
    if done and not a.dry and not a.no_log:
        with open(INF, "a", encoding="utf-8") as fh:
            fh.write(f"\n## {date} · {a.aca} banners (`aca_banner.py`)\n\nBanner placed above the unchanged text of {len(done)} file(s): {a.text}\n\n")
            for f in done:
                fh.write(f"- `{os.path.relpath(f, os.path.expanduser('~/Projects/ThePlace'))}`\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
