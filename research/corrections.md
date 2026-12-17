# Corrections and rejected identifiers

Every identifier in `research/sources.tsv` was resolved against Crossref before
it was entered. This file records the ones that were not, because a wrong DOI
is worse than no DOI: it silently points a reader at a different paper.

## Identifiers that resolved to the wrong work

| Identifier tried | What it actually resolves to | What was wanted | Resolution |
|---|---|---|---|
| `10.1007/BF01012042` | a 1973 paper in *Histochemistry* | Kochen and Specker, 1967 | The correct identifier is `10.1512/iumj.1968.17.17004`. The DOI record sits under the journal's later name, *Indiana University Mathematics Journal*; in 1967 the journal was the *Journal of Mathematics and Mechanics* and the paper is at 17, 59--87. Both facts are recorded in the ledger. |
| `10.2307/1968530` | Schoenberg, 1932 | one of Birkhoff and von Neumann, or Stone | Two different papers: the logic paper is `10.2307/1968621` and Stone's one-parameter unitary groups paper is `10.2307/1968538`. Both were then confirmed by title. |
| `10.1103/PhysRevA.61.042101` | Clifton, Halvorson and Kent, 2000 | Tegmark, 2000, on decoherence in brain processes | Tegmark's paper is in *Physical Review E*, not A: `10.1103/PhysRevE.61.4194`. |
| `10.1119/1.19190` | Coppersmith, 1999 | Fuchs, Mermin and Schack, 2014 | The QBism paper is `10.1119/1.4874855`. |
| `10.1038/35004514` | no record (404) | Pati and Braunstein, 2000 | `10.1038/404130b0`, *Nature* 404, 164--165. |
| `10.1512/iumj.1967.16.56013` | no record (404) | a 1967 *Journal of Mathematics and Mechanics* paper | Abandoned; the Kochen--Specker record above was found by title instead. |
| `10.1007/BF01342190` | a 1982 paper in *Journal of Statistical Physics* | unknown; the guess was never anchored to a title | Dropped from the candidate list without being entered. |

## Titles that differ from the form in common use

* Kochen and Specker's paper is cited as *Journal of Mathematics and Mechanics* 17
  (1967) 59--87, which is how it is printed. Crossref's record renders the container
  as *Indiana University Mathematics Journal* because the journal was renamed in 1970.
* von Neumann's *Mathematische Grundlagen der Quantenmechanik* has no DOI for the 1932
  printing. The ledger carries the Springer reprint of 1996, `10.1007/978-3-642-61409-5`,
  and the printed entry says so rather than pretending the identifier belongs to 1932.
* Everett's title is printed with quotation marks around *Relative State*. The matching
  form used in the text drops them, because the citation key has to survive
  normalisation; the printed Sources list and this file record the full form.

## Sources of the book's own statements

The chapter titles and page ranges of the 1932 text quoted in the *From the 1932 text*
boxes were read from the chapter records of the Springer reprint
(`https://api.crossref.org/works/10.1007/978-3-642-61409-5_1` to `_7`) and cross-checked
against the seven chapter records of the Princeton edition of 2018
(`10.23943/princeton/9780691178561.003.0001` to `0007`). The two records agree section for
section. An earlier draft of the preface described the book as having five chapters and an
appendix on completely continuous operators; that was wrong and was corrected after reading
the records. The seven section titles, with their opening pages, are:

1. Einleitung (Introduction), 1
2. Einleitende Betrachtungen (Introductory Considerations), 4
3. Allgemeines über den abstrakten Hilbertschen Raum (Abstract Hilbert Space), 18
4. Die quantenmechanische Statistik (The Quantum Statistics), 101
5. Deduktiver Aufbau der Theorie (Deductive Development of the Theory), 157
6. Allgemeine Betrachtungen (General Considerations), 184
7. Der Meßprozeß (The Measuring Process), 222

## A defect that the gate did not see (fixed in the text, closed in the gate)

`\idx{term}` is silent: it writes to the index and prints nothing. It was used in several
chapters as though it printed the term, in sentences of the form "a space with a distance is
\idx{complete} if every Cauchy sequence converges". The word `complete` was therefore
absent from the printed sentence, and the same had happened in about fifty other places.
The chapters passed every check, because no check compared an index entry with the text
around it.

Two things were done. The word was put back in front of the entry in every place where the
sentence needed it (the printed form now reads `complete\idx{complete}`, the usual
convention of the book), with the few cases where the text already carried the word left
alone. And a check was added to `build/gate_lib.py`, `no index entry swallows its word`,
which flags an entry preceded by a function word when the term is not printed beside it.
Two subtleties in writing that check: a `\label{...}` name such as
`def:05-inner-product` contains the term but is not printed text, so labels and
cross-references are stripped before the comparison; and a related printed form
("noncontextual" for the entry `noncontextuality`) has to count as present.
