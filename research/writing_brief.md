# Writing brief

This is the contract for every chapter of *Mathematical Foundations of Quantum
Mechanics --- For Non Physicists*. Read it once, then read your entry in
`research/plan/partN.md`.

## The book

The reader is a competent adult who has never written a proof and has not seen a
matrix since school. Part I supplies the mathematics from the beginning. The
landmark of the book is John von Neumann's *Mathematische Grundlagen der
Quantenmechanik* (1932): the book takes up his programme --- states in Hilbert
space, observables as self-adjoint operators, the statistics as a trace, the
measuring process as an interaction of two systems --- and carries it to where
the subject stands now. British spelling. The book is a mathematical introduction
and it does not take a side in the interpretation debate; where the mathematics
stops, the text says so.

Your chapter is one of thirty. It will sit between the chapter before it and the
chapter after it, so: do not re-prove what an earlier chapter owns, and do not
spend words advertising a later one. Refer to other chapters as
`Chapter~\ref{ch:07}` and to theorems as `Theorem~\ref{thm:07-projection}`.

## Files you write

Exactly two, and nothing else in the repository:

1. `source/chapters/chNN.tex` --- the chapter.
2. `source/solutions/chNN.tex` --- the solutions, in the order the exercises
   are numbered.

NN is the two-digit chapter number from your plan entry. Do not edit
`preamble.tex`, `body.tex`, the parts, the appendices, the build scripts or
the source ledger. Do not create new environments.

## The shape of the chapter file

```latex
\chapter{The title given in your plan entry}
\label{ch:NN}
\chapterlead{One or two sentences that say what problem this chapter exists to settle.}

\section{A section heading in sentence case}
Prose. Prose. Prose.

\begin{definition}[Optional name]
\label{def:NN-shortname}
Text.
\end{definition}

\begin{theorem}[Optional name]
\label{thm:NN-shortname}
Text.
\end{theorem}
\begin{proof}
Text.
\end{proof}

\begin{history}
Sixty to one hundred and forty words, present or past tense, no quotation marks.
\end{history}

\begin{warning}
Fifty to one hundred and twenty words naming one specific mistake and correcting it.
\end{warning}

\begin{takeaway}
Up to one hundred and twenty words: what the reader should now be able to say.
\end{takeaway}

\begin{exercises}
\item\label{ex:NN.1} Text of the exercise.
\item\label{ex:NN.2} Text of the exercise.
\end{exercises}
```

The lead paragraph must be plain prose: no commands and **no braces inside it**
(a simple `$...$` is allowed only if it needs no braces). The gate reads it
with a regular expression that stops at the first brace.

Exercises are numbered `ex:NN.1`, `ex:NN.2`, and so on, with no gaps, four to
six of them. Each one needs a solution in `source/solutions/chNN.tex`:

```latex
\begin{solution}{ex:NN.1}
Forty to one hundred and twenty words. Work, not just the answer.
\end{solution}
```

The solution file has no `\chapter` and no `\section`. Appendix B supplies
the heading.

## What the gate counts

Per chapter, and it will fail the build if any of these is wrong:

* `\chapter{...}`, `\label{ch:NN}`, `\chapterlead{...}`;
* at least one `definition`, at least one `theorem`, at least one `proof`
  (a chapter about sets still proves something: Cantor, De Morgan, counting);
* exactly one `takeaway`, at most one `warning`;
* a `history` box if your entry says so, and none if it says not to;
* four to six exercises, each with a solution in Appendix B;
* at least three `\idx{...}` entries, spread through the text (not a list at
  the end);
* one or two displays: a `figure` (a TikZ picture) or a `table`
  (`tabular`/`tabularx`, `toprule`/`midrule`/`bottomrule` from
  `booktabs`). They are numbered and appear in the lists of figures and tables,
  so each needs a `\caption{...}` and a `\label{fig:NN-name}` or
  `\label{tab:NN-name}`. A display must carry an argument; if it is decoration,
  write the paragraph instead;
* the word count in the range given in your plan entry.

Run the checker yourself, from the repository root:

```sh
python3 build/check_chapter.py NN
```

Then compile the chapter on its own:

```sh
sh build/compile_chapter.sh chNN
```

That prints any LaTeX error and a count of missing characters. Both must be
clean --- zero failures, no error, no missing character --- before you finish.

## Voice

Write like a mathematician who has taught this material to adults and has
stopped being impressed by it.

* Short declarative sentences. A long sentence only when the thought is long.
* No hype, no adjectives of wonder. "Remarkable", "beautiful", "mind-bending",
  "striking" --- not in this book.
* Avoid the filler that announces work instead of doing it: "it is easy to see",
  "obviously", "clearly", "trivially", "needless to say", "in this chapter we
  will", "let us now". If a step is easy, take the step.
* `---` for a dash, at most six times in a chapter.
* No footnotes. If something belongs in the text, put it in the text.
* Do not tell the reader how to feel and do not write about the book itself.
* Second person is allowed but sparing: "if you have not seen a matrix before,
  read $2\times2$ matrices as a table of four numbers". Most of the time write
  in the plain third person and the mathematical "we" is acceptable in proofs,
  though the passive or the impersonal is better.

## The mathematics

Conventions fixed for the whole book:

* The inner product is **linear in the second argument and conjugate-linear in
  the first**: $\braket{\alpha\phi}{\psi}=\bar\alpha\braket{\phi}{\psi}$ and
  $\braket{\phi}{\alpha\psi}=\alpha\braket{\phi}{\psi}$.
* Vectors: $\ket{\psi}$; functionals: $\bra{\psi}$; inner product
  $\braket{\phi}{\psi}$; rank-one operator $\ketbra{\psi}{\phi}$;
  identity $\id$; trace $\Tr$; imaginary unit $\ii$; numbers $\R$, $\C$,
  $\N$, $\Z$, $\Q$; Hilbert spaces $\Hil$, $\mathcal{K}$; bounded operators
  $\Lop(\Hil)$; adjoint $A^{*}$; spectrum $\sigma(A)$; spectral measure
  $E_A$; projection $P_M$; expectation $\EE[X]$.
* A state is a unit vector, or a density operator when the chapter is about
  mixed states. Say which you mean.
* Every theorem is proved, in the text or (for the standard facts listed in
  Appendix A) by naming Appendix A. A proof may be a proof sketch where the full
  argument is three pages of epsilon; say that it is a sketch and give the steps.
  Never write "it can be shown" without saying what would be shown.
* Numbers must be right. Compute what you claim: if you say a matrix has
  eigenvalues $\pm1$, show the calculation. Do not invent data.

## Citations

The only permitted citation form is

```latex
\sref{The exact title from the ledger}{Display, Year}
```

The title is matched mechanically against `research/sources.tsv`: it must be a
substring of a title in that file, with quotation marks and markup removed. When
in doubt, copy the title from `research/source_ledger.md`. The display is what
prints, for example `von Neumann, 1932`, `Gleason, 1957`,
`Davies \& Lewis, 1970`, `Beyer's translation, von Neumann, 2018`.

* Never invent a citation, a page number, a quotation, or a date. There are no
  verbatim quotations from von Neumann in this book, and you must not write one.
* The full record of every source is printed at the back; do not repeat DOIs in
  the text.
* A chapter cites as many sources as its plan entry says, and may cite one or two
  more from the ledger if it needs them. Do not cite a source the plan did not
  give you unless you are sure what it says.
* Historical statements are modest. "Born's paper of 1926 proposes the reading of
  $|\psi|^2$ as a probability density" is right. "Born realised that..." is a
  claim about a mind. Prefer the first.

## The 1932 box

The box prints the heading *From the 1932 text* itself. Inside: what von Neumann
does in a named section of the 1932 book, in your own words, in sixty to one
hundred and forty words. The seven sections, with the English titles of the 1955
translation and the pages of the 1932 printing, are:

1. Introduction (Einleitung), 1--3
2. Introductory Considerations (Einleitende Betrachtungen), 4--18
3. Abstract Hilbert Space (Allgemeines über den abstrakten Hilbertschen Raum), 18--101
4. The Quantum Statistics (Die quantenmechanische Statistik), 101--157
5. Deductive Development of the Theory (Deduktiver Aufbau der Theorie), 157--184
6. General Considerations (Allgemeine Betrachtungen), 184--222
7. The Measuring Process (Der Meßprozeß), 222--237

Say "Section 7" and "The Measuring Process", never "Chapter 7" (the book
calls them sections, and its section 3 is a book-length piece on Hilbert space).
Refer to the 1932 text by section and give the page range when the box is about
where the material sits. No quotation marks, no invented detail: if the plan is
not specific enough, describe what the section must contain given its title and
the mathematics that follows in it.

## The warning box

One specific error, named and corrected, in fifty to one hundred and twenty
words. The error should be one a competent reader actually makes. No straw men.

## The takeaway box

Up to one hundred and twenty words, in sentences the reader could say out loud:
what is now known, what has been proved, what is left to a later chapter.

## Words available

Macros defined in the preamble: `\ket{}\bra{}\braket{}{}\ketbra{}{}\Tr\id\ii\dd\ee\F\EE\abs{}\norm{}\R\C\N\Z\Q\Hil\Lop\M`.
Ambient: `amsmath` (`equation`, `align`, `aligned`, `cases`, `pmatrix`,
`bmatrix`, `\operatorname`), `amsthm`, `tcolorbox`, `booktabs`,
`tabularx`, `enumitem`, `tikz` (with `positioning`, `arrows.meta`, `calc`,
`patterns`, `decorations`), `hyperref`, `graphicx`.

Not available: `amssymb`, so no `\square`, `\mathbb` beyond `\R \C \N \Z \Q`
(use `\mathcal{}`), no `\text` with unicode symbols inside it, no `\qedhere`.
Use `\[ ... \]` for display mathematics, never `$$ ... $$`.

The bibliography is not yours to write: the Sources chapter is generated from
`research/sources.tsv`.

## Doctrine

1. Say what is true, prove it, and then say what it does not show.
2. When the mathematics stops, stop. Write "this is an assumption, and here are
   the alternatives" rather than choosing.
3. Every number in the text is either computed in the text or cited.
4. A reader who has read only the chapters before yours must be able to follow
   every sentence.
