# TeXLoom templates

The LaTeX templates on [texloom.org's Templates page](https://texloom.org/templates.html). **Open in TeXLoom**
on a card gives you your own copy of the template, as a new TeXLoom project, to edit and share: no account,
nothing to install.

Each folder in `templates/` is one template. Once a change is merged here, the Templates page picks it up within
a day: a new template gets its card, and a changed one is updated (copies people already made aren't affected).

Templates are welcome, especially for computer science, mathematics and physics: journals and conferences,
university theses, posters, CVs, slides. You can also fix or improve one that's here.

## Adding a template

1. **Fork this repository** on GitHub and clone your fork.
2. **Add a folder** `templates/<id>/`. The id is lowercase letters, digits and hyphens, such as `ieee-journal`
   or `edinburgh-phd-thesis`. It's the template's address on the page, so it doesn't change later.
3. **Put the template's files in it**, as a new project should start: a main `.tex` file with sample content that
   shows how the template is used (placeholder title and authors, a section or two, a figure or table, a
   reference), plus any class or style files and images it needs that aren't in TeX Live. Leave out build output
   (`.aux`, `.log`, the PDF).
4. **Add a `LICENSE` file**: the template's licence, which must let anyone copy, change and share it (see
   *What a template must do* below).
5. **Add `template.json`** describing it (see below).
6. **Check it**, if you have TeX Live and poppler installed (`pdftoppm`):

   ```bash
   tools/check.py <id>
   ```

   It checks the description, licence and size, compiles the template as TeXLoom does, and renders the preview of
   its first page. Without TeX Live, skip this: the same check runs on your pull request.
7. **Open a pull request**, and fill in its checklist. GitHub runs the check on it; once it passes, the template
   is reviewed and merged. Don't commit `previews/`: they're made after merging.

### template.json

```json
{
  "name": "IEEE conference paper",
  "description": "A two-column paper for IEEE conferences with IEEEtran: authors and affiliations, abstract, keywords, sections, an equation, a table and IEEE-style references.",
  "tags": {"kind": ["conference"], "field": ["computer science"], "publisher": ["ieee"]},
  "main": "main.tex",
  "engine": "pdflatex",
  "licence": "CC0-1.0",
  "author": "Who wrote the template",
  "source": "https://where it comes from, if from elsewhere (optional)"
}
```

- **name**: what the card is called. **description**: a sentence or two on what it is and what's in it; the
  page's search reads it, so name the publisher, venue or university and the kinds of things it includes.
- **tags**: `kind` (one or more of: conference, journal, preprint, thesis, poster, cv, slides), and optionally
  `field`, `publisher` and `university`. Each takes words from its list in `tools/check.py`; to add a word (a new
  publisher or university), add it to that list in the same pull request.
- **main**: the file to compile. **engine**: `pdflatex`, `xelatex` or `lualatex`.
- **licence**: its SPDX id, matching `LICENSE`. **author**: who wrote it. **source**: where it comes from, for a
  template taken from elsewhere (a publisher's or university's page, or its repository). For one taken from a
  repository, add `"upstream_commit"`: the commit it was copied from, so later changes there can be compared.

### What a template must do

- **Compile with TeX Live, without shell escape**, as TeXLoom compiles in the browser: no `minted`,
  `\write18` or `--shell-escape`. Classes and packages in TeX Live needn't be included.
- **Stay under 5 MB** in all.
- **Have a licence that allows sharing**: CC0-1.0, Unlicense, MIT, LPPL-1.3c or CC-BY-4.0. A template written
  for this repository is usually CC0. One taken from elsewhere keeps its own licence, which must be one of these,
  and must say so somewhere you can point to (its repository, its files or its web page).
- **Be yours to share, or be shared with permission.** Don't add a publisher's or conference's author kit whose
  terms don't allow passing it on. Logos (a university's crest, say) are trademarks even when the template's
  licence is open: include one only in a template meant for that institution's own documents.

### Changing a template

Open a pull request changing its folder. The template's card and link stay the same, and new copies get the new
version. Copies people made earlier don't change.

## Not included

Venues that issue a new author kit every year and don't say it may be passed on (AAAI, IJCAI, ECAI, NeurIPS,
ICML and the like) are left out, unless their organisers agree to it being hosted here (and then it needs
updating each year). Their authors can import the kit's `.zip` in TeXLoom instead.

## Your own templates, without this repository

Any TeXLoom project can be a template for the people you give it to: in the project, **Share → Template link**
gives a link that makes each person who opens it a copy of their own. This repository is for templates on the
public Templates page.

## Licence

Each template is under its own licence, in its folder's `LICENSE`. Everything else here (the tools, the
workflow, this README) is CC0 1.0: see `LICENSE`.
