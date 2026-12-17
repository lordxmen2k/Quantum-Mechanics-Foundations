# Research and decision log

Chronological record of what was decided, and why. Newest last.

## The shape of the book

* **Owner's decision.** The deliverable is a finished book PDF, about thirty
  chapters, 300--350 pages, for a reader who starts at absolute zero, with
  exercises and their solutions. The DOI is 10.5281/zenodo.25312556, and the
  book, its equations and its programs live in one repository
  (github.com/lordxmen2k/Quantum-Mechanics-Foundations).
* **The landmark.** Von Neumann's *Mathematische Grundlagen der
  Quantenmechanik* (1932), read in Beyer's translation as reissued in 2018. The
  book's seven parts follow his order in outline: the mathematics, the
  postulates and the statistics, the measuring process --- then the ninety years
  after him.
* **Seven parts, thirty chapters.** Part I (1--8) builds the mathematics;
  II (9--13) states the postulates; III (14--17) density operators, Gleason,
  products and entanglement; IV (18--21) the measuring process, instruments, the
  measurement problem and decoherence; V (22--25) entropy, channels, no-cloning,
  error correction; VI (26--28) Bell, Kochen--Specker and the no-go theorems;
  VII (29--30) reading von Neumann today and where the foundations stand.
* **Word budget.** About 3,300 words per chapter, 92,000 words in the body as the
  floor the gate enforces. Chapters are 2,600--4,600 words depending on what
  they carry; Chapters 7, 8 and 26 are the longest.

## Sources

* Every identifier was resolved against Crossref before being entered: 63
  sources, all with a DOI that resolved to the intended work. The master file is
  `research/sources.tsv`; the ledger, the machine-readable index and the printed
  Sources chapter are generated from it.
* Two identifiers tried early were wrong and are recorded in
  `research/corrections.md`: `10.1007/BF01012042` resolved to a 1973
  histochemistry paper, not to Kochen--Specker; `10.2307/1968530` resolved to
  Schoenberg (1932), not to Birkhoff--von Neumann or Stone. Three more resolved
  to the wrong work in the same batch (Tegmark, Fuchs--Mermin--Schack,
  Pati--Braunstein) and were replaced after a title search.
* Kochen and Specker's paper has a DOI under the journal's later name. This was
  found by title search and is recorded in the ledger with the printed container.
* The seven section titles and page ranges of the 1932 book were read from the
  chapter records of the Springer reprint of 1996 and the Princeton edition of
  2018; the two agree. An earlier draft of the preface had five chapters and an
  appendix on completely continuous operators; both were wrong and were removed.

## Mathematics fixed for the book

* Inner product linear in the second argument, conjugate-linear in the first.
* Hilbert spaces are separable, following von Neumann.
* Vectors $ket{psi}$, functionals $ra{psi}$, rank-one operators
  $ketbra{psi}{phi}$; the identity $id$; the trace $Tr$.
* Observables are self-adjoint operators; states are rays, and density operators
  when the chapter is about mixed preparations.
* Chapters 2--6 cite nobody: they prove what they state, and the preface says so.

## Writing

* Each chapter writer reads `research/writing_brief.md` and the entry for the
  chapter in `research/plan/partN.md`, writes the chapter and its solutions, and
  runs the chapter checker and the single-chapter compiler until both are clean.
* The 1932 boxes paraphrase a named section of the 1932 book. There are no
  verbatim quotations from von Neumann anywhere in the book, and none was
  written from memory.
* Every chapter has one display (a TikZ figure or a booktabs table) with a
  caption and a label, so the lists of figures and tables at the front are not
  empty.

## Numbers

* Eight programs in `code/`, each recomputing a quantity a theorem predicts:
  the CHSH value and the local bound; Robertson's inequality; the entropy of a
  Bell pair and its reductions; the unambiguous-discrimination POVM; the
  collision model of decoherence; the inner-product obstruction to cloning; the
  three-qubit code and its syndromes; the Mermin--Peres square. Appendix C is
  generated from their captured output and re-checked at build time.
* Two of the eight were corrected after their first run: the syndrome check of
  the three-qubit code used $Z_1$ (which does not commute with the code space)
  instead of $Z_1Z_2$, and the discrimination program had the POVM elements
  assigned to the wrong outcomes. Both are fixed and the fixed versions are the
  ones in the repository.

## Covers

* The style was drawn at random from the pool of fourteen with the seed derived
  from the title, the imprint, the edition and the DOI
  (`research/cover_draw.json`): **vintage NASA poster**.
* The plate is drawn in TikZ --- a spherical grid, a vector from the centre and
  its shadow on the equator, a horizon rule, and a flat spectrum --- so the cover
  is vector, reproducible, and free of raster art.

## Reconciliation of the counts

* 30 chapters, 63 sources, 8 programs, 7 parts: the numbers the cover states,
  the numbers the gate holds against the repository.

## Open, and deliberately left open

* Interpretation. The book states the no-go theorems and the positions that
  respond to them, and does not choose. Where the mathematics stops, the text
  says so (Chapter 30 is explicit).
