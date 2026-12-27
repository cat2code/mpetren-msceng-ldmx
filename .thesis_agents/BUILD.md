# Building and checking the thesis

The last successful revision build used pdfLaTeX, Biber 2.24 and MakeGlossaries from a temporary TeX Live 2026 installation. [config/env.tex](../thesis_report/overleaf_project/config/env.tex) configures BibLaTeX and glossaries. On 26 December the temporary tools had been removed. Tectonic and Poppler were available on PATH. Tectonic by itself does not reproduce the full workflow. Check local availability again before building.

## Build a copy of the active working files

Run from the outer root when a task involves a build. This uses the current unstaged edits and keeps generated files outside the manuscript. Update the copy list if `main.tex` starts including other inputs.

```sh
(
  set -eu
  for tool in pdflatex biber makeglossaries pdfinfo pdftotext
  do
    command -v "$tool"
  done
  src=thesis_report/overleaf_project
  scratch=$(mktemp -d "${TMPDIR:-/tmp}/ldmx-thesis.XXXXXXXX")
  printf 'Build directory %s\n' "$scratch"
  cp -R "$src/main.tex" "$src/references.bib" "$src/config" "$src/sections" "$scratch/"
  cd "$scratch"
  for pass in 1 2 3
  do
    pdflatex -draftmode -interaction=nonstopmode -halt-on-error main.tex > "pass-$pass.txt"
    if [ "$pass" = 1 ]
    then
      biber main
    fi
    makeglossaries main
  done
  pdflatex -interaction=nonstopmode -halt-on-error main.tex > final.txt
  pdfinfo main.pdf
  pdftotext -layout main.pdf main.txt
)
```

Inspect `main.log`, `main.blg`, the glossary logs, `main.txt` and the rendered PDF in the printed directory. If references or page numbers still move, repeat the required passes there. Render selected pages with `pdftoppm` or view the PDF. PDF indices include front matter. Inspect the affected pages visually, including the transition on each side. Keep any requested deliverables and remove only your own temporary material after inspection.

For comparable body-text counts run this in the copied project when TeXcount is available.

```sh
texcount -sub=subsection sections/1introduction.tex sections/2theory.tex
```

Use “Words in text” with nested sections summed once. The previous report used TeXcount 3.1.1 and excludes headings, captions, formulae and imported figures. To measure a new change, record a fresh baseline **before** editing the current working files. The repository HEAD may predate the author's edits.

## Validation checklist

- Check unresolved labels and citations, glossary expansions, equation numbering, figure and table references, and any later references to changed sections. Check the printed pages for clipping, spacing, page breaks and float placement.
- The [last revision](sessions/2026-12-26_01_background_revision.md) produced 70 PDF pages with no box warnings in Chapters 1–2. Ten overfull lines remained elsewhere. Existing package, bookmark and front-matter destination warnings require comparison. MakeGlossaries recovered the unnumbered front-matter locations.
- Review scoped changes from the outer root. Git diff omits untracked reports, which need direct inspection. The backup and historical projects stay outside all checks.

```sh
git diff --check -- thesis_report/overleaf_project thesis_report/finalization
git diff --stat -- thesis_report/overleaf_project thesis_report/finalization
git status --short -- thesis_report/overleaf_project thesis_report/finalization
```

## Historical macOS toolchain

If the usual build tools are missing, the earlier session used a portable [TinyTeX-1 macOS archive](https://github.com/rstudio/tinytex-releases/releases/download/daily/TinyTeX-1-darwin.tar.xz) under a fresh temporary directory. This daily archive and the CTAN mirror change over time. Check version compatibility before reuse. No global installation or project configuration change was needed.

The session put `TinyTeX/bin/universal-darwin/` first on PATH in that shell, set `TEXMFHOME`, `TEXMFVAR` and `TEXMFCONFIG` to separate temporary directories, selected `https://mirror.accum.se/mirror/CTAN/systems/texlive/tlnet` for that copy of `tlmgr`, then used `tlmgr update --self` and `tlmgr install`. The historical package list follows.

```text
ieeetran titlesec setspace babel-english rsfs pgf wrapfig svg adjustbox
pdflscape float dblfloatfix makecell multirow listings transparent relsize
pdfpages lipsum siunitx numprint csquotes biblatex biber glossaries-extra
glossaries hyphen-english txfonts times helvetic courier symbol zapfding
cm-super texcount latexmk jknapltx collection-fontsrecommended supertabular
glossaries-english datatool-english
```

Two useful fixes were `jknapltx` for `mathrsfs.sty` and `supertabular` for the glossary's `super` style. Record versions and any differences when reproducing a build.
