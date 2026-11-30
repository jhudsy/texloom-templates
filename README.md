# TeXLoom templates

The templates on texloom.org's Templates page. Each folder in `templates/` is one template: its files, a
`LICENSE`, and a `template.json` describing it. A service on the server (texloom-web's `gallery/`) keeps a
TeXLoom project in step with each folder, under the server's `templates` creation code, and publishes the
cards: name, description, tags, licence, source, preview, and the project's **template link** (whoever opens
it gets a project of their own from it).

## A template's folder

```
templates/<id>/          id: lowercase letters, digits and hyphens; it never changes (the card's address)
  main.tex …             the files, as a new project gets them
  LICENSE                one of: CC0-1.0, Unlicense, MIT, LPPL-1.3c, CC-BY-4.0
  template.json
```

```json
{
  "name": "IEEE conference paper",
  "description": "What it is and what's in it, in a sentence or two.",
  "tags": {"kind": ["conference"], "field": ["computer science"], "publisher": ["ieee"]},
  "main": "main.tex",
  "engine": "pdflatex",
  "licence": "CC0-1.0",
  "author": "Who wrote it",
  "source": "https://… where it comes from (optional)"
}
```

Tags are by kind: `kind` (at least one: conference, journal, preprint, thesis, poster, cv, slides), and optionally
`field`, `publisher` and `university`, each from its list in `tools/check.py`. The Templates page has a filter for
each kind. `template.json` itself doesn't go into the project. Templates we write ourselves are CC0; one taken from
elsewhere keeps its own licence (and `upstream_commit` records which version was taken).

## Checking

```bash
tools/check.py            # every template: description, licence, size, compiles; renders previews/
tools/check.py cv         # just one
```

The same runs on GitHub for every push and pull request, and commits changed previews on `main`.
A template must compile with TeX Live without shell escape, as TeXLoom compiles in the browser.

## Not included

Venues that issue a new author kit every year and don't say it may be passed on (AAAI, IJCAI, ECAI, NeurIPS,
ICML and the like) are left out, unless their organisers agree to us hosting the kit (and then it needs updating
each year). Their authors can import the kit's .zip in TeXLoom instead.
