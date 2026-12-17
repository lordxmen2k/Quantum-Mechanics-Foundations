# Build notes

## Sequence

`./build.sh` does, in order:

1. `build/gen_sources.py` — regenerates `research/source_ledger.md`,
   `research/sources.json` and the printed **Sources** chapter from
   `research/sources.tsv`, and refuses to continue if a DOI is duplicated, a
   field is empty, or the year is not a number.
2. `build/gen_numbers.py` — runs the eight programs in `code/` and writes
   Appendix C from their captured output.
3. `build/check_manuscript.py` — the gate (see README). 30 chapters, the
   solutions, the citations, the cross-references, the word budget, the hygiene,
   the counts.
4. `build/check_numbers.py` — re-runs the eight programs and compares their
   output with Appendix C.
5. word count of the body, written to `source/.wordcount`, then the two covers
   (two XeLaTeX passes each, because the page anchors resolve on the second),
   with a 300 dpi PNG beside each PDF.
6. XeLaTeX, XeLaTeX, `makeindex`, XeLaTeX, XeLaTeX — the index needs the
   second pass and the contents need the third.
7. the page count is written into `source/generated.tex`, the book rebuilt, and
   the loop repeated until the colophon's number stops moving. If it does not
   settle in six attempts the build fails rather than shipping a wrong count.
8. the PDF is copied to `output/`.

## Fixed decisions

* **Palette** paper `#F8F6F1`, panel `#EFECE4`, ink `#1B1B1F`, indigo
  `#2B3E6B`, rust `#B0492A`, seal `#3F6B5E`, rule `#D8D3C6`. The covers use a
  dark ground of their own (`#131C31`, band `#0C1322`) with the same rust and a
  teal for the second accent; they are separate documents and read
  `source/identity.tex` for the title, the imprint, the edition and the DOI.
* **Type** Libertinus Serif for text, Libertinus Sans for headings and labels,
  Libertinus Mono for the transcripts in Appendix C, Libertinus Serif Display
  for the chapter openers, part titles and the cover, Libertinus Math for
  mathematics. All six families are in `fonts/`; nothing is fetched at build
  time.
* **Inner product** is linear in the second argument and conjugate-linear in the
  first, as the preface and the Notation table state; the chapters follow it.
* **Page** 6 × 9 in, inner 0.80 in, outer 0.62 in, top 0.80 in, bottom 0.78 in,
  running head 20 pt.
* **Cover style** drawn at random from the pool of fourteen and recorded in
  `research/cover_draw.json`; the style drawn for this title was *vintage NASA
  poster*. The plate is drawn in TikZ, not photographed or generated, so the
  cover is reproducible from the repository and contains no raster art.

## Traps met while building

* The 1932 book has **seven** sections, not five; an early draft of the preface
  described it wrongly and said an appendix on completely continuous operators
  existed. The section titles and page ranges were then read from the chapter
  records of the Springer reprint and the Princeton edition and agree
  (see `research/corrections.md`).
* The Kochen–Specker paper's DOI record sits under the journal's *later* name
  (*Indiana University Mathematics Journal*), while the paper is printed in the
  *Journal of Mathematics and Mechanics*. The ledger gives the DOI and the
  printed container.
* `\newcommand{\partmark}` is already defined by the book class.
* `amssymb` is not loaded: `\square` does not exist, and \QED uses the default.
* In a `textcolor` argument, `\par` is illegal: multi-paragraph colour blocks
  use `{\color{...} ...}` instead (the back cover hit this).
* A TikZ `-{Latex}` arrow tip needs `\usetikzlibrary{arrows.meta}`.
* `\foreach` inside text mode breaks the paragraph; it belongs inside a
  `tikzpicture`.
* `\idx{term}` is silent, so writing it where the term belongs in the sentence
  (\enquote{a space is \idx{complete} if}) drops the word from the page. About
  fifty such holes were found after the first full build and repaired, and
  `no index entry swallows its word` was added to the gate. The check has to
  strip `\label` and `\ref` first: the name `def:05-inner-product` contains the
  term but is not printed text.

## Files that are generated and must not be edited by hand

`research/source_ledger.md`, `research/sources.json`, `source/sources_list.tex`
(from `research/sources.tsv`), `source/appendices/c.tex` (from `code/`),
`source/generated.tex` (from the build), `figures/cover_front.pdf` and
`figures/cover_back.pdf` (from the cover documents).
