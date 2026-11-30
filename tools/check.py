#!/usr/bin/env python3
"""Check every template (or those named) and render each one's preview.

For each folder in templates/: its template.json has what the website's card and the gallery service need,
its licence is one we can share under, it has a LICENSE file, it isn't too big, and it compiles with TeX Live
without running other programs (as TeXLoom compiles in the browser). Its first page goes to
previews/<id>.png for the card.

    tools/check.py                  every template
    tools/check.py cv poster        just these
    tools/check.py --no-previews    check only

Needs TeX Live (latexmk) and poppler (pdftoppm). The GitHub Action runs it in TeX Live's own image.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
PREVIEWS = ROOT / "previews"

LICENCES = {"CC0-1.0", "Unlicense", "MIT", "LPPL-1.3c", "CC-BY-4.0"}  # all let anyone copy, change and share
# A template's tags, by kind: the Templates page offers one filter per kind (Type, Field, Publisher, University),
# so the page stays tidy however many there are. Each kind's words come from its list here; add to a list when needed.
TAGS = {
    "kind": {"conference", "journal", "preprint", "thesis", "poster", "cv", "slides"},   # what it is (one or more)
    "field": {"computer science", "maths", "physics"},
    "publisher": {"ieee", "acm", "springer", "elsevier", "aps", "ams", "jmlr"},
    "university": {"aberdeen"},
}
ENGINES = {"pdflatex": "-pdf", "xelatex": "-pdfxe", "lualatex": "-pdflua"}
MAX_BYTES = 5 * 1024 * 1024
NOT_IN_PROJECT = {"template.json"}  # (the gallery service leaves these out of the TeXLoom project)
PREVIEW_WIDTH = 600


def problems_of(folder: Path) -> list[str]:
    """What's wrong with a template's description and files (empty if nothing)."""
    out = []
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder.name):
        out.append("its folder name must be lowercase letters, digits and hyphens")
    try:
        meta = json.loads((folder / "template.json").read_text())
    except FileNotFoundError:
        return out + ["no template.json"]
    except json.JSONDecodeError as e:
        return out + [f"template.json isn't valid JSON: {e}"]
    for key in ("name", "description", "main", "engine", "licence", "author"):
        if not isinstance(meta.get(key), str) or not meta[key].strip():
            out.append(f"template.json needs {key!r} (text)")
    tags = meta.get("tags")
    if not isinstance(tags, dict) or not all(isinstance(v, list) and all(isinstance(x, str) for x in v) for v in tags.values()):
        out.append('template.json needs "tags": {"kind": [...], "field": [...], "publisher": [...], "university": [...]}')
    else:
        if unknown_kinds := sorted(set(tags) - set(TAGS)):
            out.append(f"tags of an unknown kind: {', '.join(unknown_kinds)} (kinds: {', '.join(TAGS)})")
        if not tags.get("kind"):
            out.append('"kind" needs at least one of: ' + ", ".join(sorted(TAGS["kind"])))
        for k, words in tags.items():
            if k in TAGS and (bad := [w for w in words if w not in TAGS[k]]):
                out.append(f"{k} not on its list in tools/check.py: {', '.join(bad)} (the list: {', '.join(sorted(TAGS[k]))})")
    if meta.get("engine") not in ENGINES:
        out.append(f"engine must be one of {', '.join(sorted(ENGINES))}")
    if meta.get("licence") not in LICENCES:
        out.append(f"licence must be one of {', '.join(sorted(LICENCES))} (as an SPDX id)")
    source = meta.get("source")
    if source is not None and not (isinstance(source, str) and source.startswith("https://")):
        out.append("source, if given, must be an https:// address")
    if not (folder / "LICENSE").is_file():
        out.append("no LICENSE file")
    if isinstance(meta.get("main"), str) and not (folder / meta["main"]).is_file():
        out.append(f"its main file {meta['main']} isn't there")
    size = sum(f.stat().st_size for f in folder.rglob("*") if f.is_file())
    if size > MAX_BYTES:
        out.append(f"it's {size // 1024} KB; the limit is {MAX_BYTES // 1024} KB")
    return out


def compile_and_preview(folder: Path, previews: bool) -> str | None:
    """Compile a copy of the template; None if it worked, else the end of the log."""
    meta = json.loads((folder / "template.json").read_text())
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / folder.name
        shutil.copytree(folder, work, ignore=lambda _d, names: [n for n in names if n in NOT_IN_PROJECT])
        main = Path(meta["main"])
        cmd = ["latexmk", ENGINES[meta["engine"]], "-interaction=nonstopmode", "-halt-on-error", "-file-line-error",
               "-latexoption=-no-shell-escape", main.name]
        try:
            run = subprocess.run(cmd, cwd=work / main.parent, capture_output=True, text=True, timeout=600)
        except subprocess.TimeoutExpired:
            return "compiling took more than 10 minutes"
        pdf = work / main.with_suffix(".pdf")
        if run.returncode != 0 or not pdf.is_file():
            log = work / main.with_suffix(".log")
            tail = (log.read_text(errors="replace") if log.is_file() else run.stdout + run.stderr).splitlines()[-25:]
            return "\n".join(tail)
        if previews:
            PREVIEWS.mkdir(exist_ok=True)
            subprocess.run(["pdftoppm", "-png", "-f", "1", "-l", "1", "-singlefile", "-scale-to-x", str(PREVIEW_WIDTH),
                            "-scale-to-y", "-1", str(pdf), str(PREVIEWS / folder.name)], check=True)
    return None


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    previews = "--no-previews" not in sys.argv
    folders = [TEMPLATES / a for a in args] if args else sorted(p for p in TEMPLATES.iterdir() if p.is_dir())
    failed = False
    for folder in folders:
        if not folder.is_dir():
            print(f"FAIL {folder.name}: no such template")
            failed = True
            continue
        problems = problems_of(folder)
        if not problems:
            log = compile_and_preview(folder, previews)
            if log:
                problems = ["it doesn't compile:\n" + log]
        if problems:
            failed = True
            print(f"FAIL {folder.name}:\n  " + "\n  ".join(problems))
        else:
            print(f"ok   {folder.name}")
    if previews and not args:  # previews of templates that are gone, gone too
        for png in PREVIEWS.glob("*.png") if PREVIEWS.is_dir() else []:
            if not (TEMPLATES / png.stem).is_dir():
                png.unlink()
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
