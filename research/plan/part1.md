# Part I --- From Nothing to Hilbert Space

Eight chapters. The reader has no matrix, no complex number since school, and no
proof written in symbols. Nothing may be assumed. Chapters 2 to 6 carry no
citations: they prove what they state, and the preface says so. Chapter 1 and
chapters 7 and 8 cite von Neumann's 1932 text.

---

## Chapter 1 --- What a Set Is

**Words:** 2,700--3,700. **Citations:** von Neumann, 1932. **1932 box:** yes, Section 3.
**Display:** one table of set operations and their identities, or a TikZ diagram of the diagonal enumeration of $\N\times\N$.

**The chapter must do.**
- Open with why the book starts here: a theory that says "the state is a vector"
  must first say what a vector is a member of.
- Membership, specification, extensionality. Say plainly that membership is taken
  as primitive and that we do not ask what a set "really is"; a short remark on
  the antinomy of the set of all sets that are not members of themselves is
  allowed but must stay under sixty words and carry no proof.
- Subset, proper subset, empty set, power set; union, intersection, difference,
  complement; two De Morgan laws, proved.
- Ordered pairs (Kuratowski's `\{\{a\},\{a,b\}\}`), Cartesian product,
  relations as sets of ordered pairs, domain and range.
- Equivalence relations: reflexive, symmetric, transitive; the theorem that an
  equivalence relation on a set is the same thing as a partition of it, proved
  both ways.
- Functions: a function as a relation with exactly one ordered pair for each
  element of the domain; domain, codomain, image, preimage; injective,
  surjective, bijective; composition; a map is bijective exactly when it has an
  inverse, proved.
- Cardinality: finite sets and the pigeonhole principle; countably infinite as a
  bijection with $\N$; $\N\times\N$ is countable by the diagonal enumeration,
  proved; so the rationals are countable, proved; the reals are uncountable by
  Cantor's diagonal argument on sequences of 0s and 1s, proved.
- Close by naming what the rest of Part I adds to a set: an addition and a
  scaling turn a set into a vector space (Chapter~\ref{ch:04}), an inner product
  makes its geometry (Chapter~\ref{ch:05}), and completeness makes limits exist
  (Chapter~\ref{ch:06}).

**Prove.** One De Morgan law; equivalence relation $\iff$ partition; bijective
$\iff$ inverse; $\N\times\N$ countable; $(0,1)$ uncountable.

**Exercises (four to six).** $A\subseteq B \iff A\cup B=B$ and $\iff A\cap B=A$;
the power set of a finite set with $n$ elements has $2^n$ elements; the set of
finite subsets of $\N$ is countable; a bijection $\N\to\Z$; an equivalence
relation on $\{1,\dots,6\}$ and the partition it gives; $A\times(B\cup C)$.

**Do not.** Define a set by its properties in a circle. Use the word
"cardinality" before defining it. Proofs with $\forall$ and $\exists$ only: write
some of them in English.

**1932 box.** Section 3 opens with an abstract set of points and puts the
geometry on top of it afterwards; before it is a Hilbert space it is a set.

---

## Chapter 2 --- Proof, and the Numbers We Prove Things About

**Words:** 2,700--3,700. **Citations:** none. **1932 box:** yes, Section 1.
**Display:** a table of the four proof forms (direct, contrapositive, contradiction, induction) with one line each, or a TikZ number line showing the gap in $\Q$ at $\sqrt2$.

**The chapter must do.**
- Statements, connectives, quantifiers. Negation of $\forall$ and of $\exists$,
  argued not asserted. Implication, contrapositive, converse: the first two are
  equivalent, proved; the converse is not, with a counterexample.
- Proof by direct argument, contrapositive, contradiction, induction, cases. For
  each, one worked example that matters later.
- Induction as the well-ordering of $\N$; the domino picture in one sentence and
  the principle as an axiom.
- $\N$, $\Z$, $\Q$: the rationals as pairs of integers with a non-zero second
  coordinate, equality of pairs, and the field operations; brief.
- $\sqrt2$ is irrational, proved by infinite descent from parity.
- $\Q$ is dense in itself: between any two rationals there is a rational, proved.
- The gap: $S=\{q\in\Q: q^2<2\}$ is non-empty and bounded above and has no
  least upper bound in $\Q$, proved. This is the chapter's central result: it
  shows the rationals are not enough for a theory that wants limits.
- The completeness axiom of $\R$ (every non-empty set bounded above has a least
  upper bound), the supremum, and the consequence that $\sup S=\sqrt2$ exists in
  $\R$. Dedekind's construction in one paragraph, clearly labelled as a
  construction and not proved in full.
- The Archimedean property, stated and used in an exercise.
- An ordered field: the axioms for $<$ that this chapter uses, so that Chapter~\ref{ch:03}
  can show that $\C$ has none.

**Prove.** $\sqrt2$ irrational; $\Q$ dense in itself; $S$ has no supremum in
$\Q$; $1+3+\cdots+(2n-1)=n^2$.

**Exercises (four to six).** $\sqrt3$ irrational; the sum of the odd numbers;
between any two reals a rational (using density in itself and the Archimedean
property); infinitely many primes by contradiction; if $x^2$ is even then $x$ is
even; no rational squares to 6.

**Do not.** Say "it is easy to see that $\sqrt2$ is irrational". Do not claim a
construction of $\R$ and then use properties you have not stated as axioms.

**1932 box.** Section 1 is three pages. It states the statistical problem the
book exists to solve and declares that the mathematical apparatus will be
developed before anything is interpreted. Von Neumann's demand for rigour is the
reason Part~I of this book exists.

---

## Chapter 3 --- The Complex Numbers

**Words:** 2,600--3,600. **Citations:** none. **1932 box:** yes, Section 3.
**Display:** a TikZ picture of the complex plane with $z$, $\bar z$, $\ii z$ and the rotation, or a table of the arithmetic with conjugation.

**The chapter must do.**
- Begin with two questions: why amplitudes should be real numbers, and why they
  should be complex. The honest answer is that interference (Chapter~\ref{ch:09})
  is a superposition in which amplitudes cancel, and that the arithmetic which
  permits that cancellation and a norm at the same time is the arithmetic of $\C$.
  Say that this is a motivation and not a theorem.
- $\C$ as pairs $(a,b)$ of reals with $(a,b)(c,d)=(ac-bd,\,ad+bc)$; check the
  field axioms, including the inverse formula for a non-zero pair.
- $\ii=(0,1)$, so $\ii^2=-1$; every complex number is $a+b\ii$; conjugation,
  modulus, the identity $z\bar z=|z|^2$, and $|zw|=|z||w|$, proved.
- Polar form $z=r(\cos\theta+\ii\sin\theta)$, the argument modulo $2\pi$,
  de Moivre's formula, the $n$ roots of unity, proved.
- $\C$ as the real plane: addition is vector addition; multiplication is a
  scaling by $|w|$ and a rotation by $\arg w$; multiplication by $\ii$ rotates
  by a right angle. Include the identity
  $|z+w|^2+|z-w|^2=2|z|^2+2|w|^2$ here or in the exercises.
- No total order on $\C$ makes it an ordered field, proved from $\ii^2=-1$ and
  the order axioms stated in Chapter~\ref{ch:02}.
- $\ee^{\ii\theta}=\cos\theta+\ii\sin\theta$: define the exponential by its
  series, say that the series converge absolutely and that rearranging is
  therefore allowed, and derive the identity by comparing series. $|\ee^{\ii\theta}|=1$.
- $\C^n$: the notation for tuples, and a first look at conjugation as the
  operation that will let an inner product be a real number (Chapter~\ref{ch:05}).

**Prove.** $|zw|=|z||w|$; the inverse of $a+b\ii$; no ordering of $\C$ is
compatible with the field operations; $z^n=1$ has exactly $n$ solutions.

**Exercises (four to six).** $(2+3\ii)/(1-\ii)$ in the form $a+b\ii$;
$z\bar z=|z|^2$; the parallelogram identity; the cube roots of 1 and their sum;
the modulus of $\ee^{\ii\theta}$ for three values of $\theta$; why no order on
$\C$.

**Do not.** Write $\sqrt{-1}$ as if it were a choice of sign: define $\ii$ once.
Do not say quantum mechanics "requires" complex numbers without the qualification
that this is a motivation for the mathematics and that the real alternative is a
different theory.

**1932 box.** Section 3 is built over the complex field from its first page: the
inner product is complex-valued and conjugation is part of its symmetry.

---

## Chapter 4 --- Vector Spaces

**Words:** 2,800--3,800. **Citations:** none. **1932 box:** yes, Section 3.
**Display:** a table of dimension and basis examples across four spaces, or a TikZ diagram of three vectors spanning $\R^3$.

**The chapter must do.**
- A field in one paragraph, with $\R$ and $\C$ as the only examples the book
  needs, and the definition stated.
- Vector space: the axioms as a list of what addition and scaling must do; the
  elementary consequences drawn from them (uniqueness of $0$, of $-v$,
  $0v=0$, $\alpha 0=0$), a couple of them proved.
- Examples: $\R^n$, $\C^n$, polynomials of degree at most three, all
  polynomials, functions on a set, $m\times n$ matrices.
- Subspaces; the span of a set; linear independence; a basis; dimension. The
  theorem that two bases of a finite-dimensional space have the same number of
  elements, proved by the exchange argument.
- The trivial space and its dimension.
- Infinite dimension, carefully: the space of sequences with only finitely many
  non-zero terms has a basis and no finite one, so it is infinite-dimensional; a
  paragraph on why the chapter's finite-dimensional notion of basis has to be
  replaced by the limit notions of Chapter~\ref{ch:06}, which is exactly what
  Section 3 of von Neumann's book is about.
- Linear maps: kernel, image, injectivity if and only if the kernel is $\{0\}$,
  proved; isomorphism; the matrix of a map relative to two bases; composition and
  matrix multiplication; the change of basis $A'=S^{-1}AS$ with an explicit
  $2\times2$ example; rank and nullity, proved.
- Linear functionals and the dual space. For $\C^n$, every linear functional is
  an inner product with a vector, proved; name this $\bra{\phi}$ and point to
  Chapter~\ref{ch:05} and Chapter~\ref{ch:07} for the general case.

**Prove.** Dimension is well defined (the exchange argument); injective iff
kernel trivial; rank--nullity; every functional on $\C^n$ is an inner product.

**Exercises (four to six).** Is $\{(1,1,0),(0,1,1),(1,0,1)\}$ a basis of
$\R^3$? Compute the kernel and image of a given map $\R^4\to\R^3$ and check
rank--nullity. $\{1,x,x^2\}$ is a basis of the polynomials of degree at most two;
find the coordinates of $2+3x-x^2$. Show that a given map on the space of
polynomials is injective and not surjective. Write a given functional on $\C^2$
as an inner product. Find the dimension of a given span.

**Do not.** Confuse a basis with the coordinates relative to it. Prove
rank--nullity only for $2\times2$.

**1932 box.** Section 3 is called *Abstract Hilbert Space* and its subject is an
infinite-dimensional space; the eighty pages it takes are the price of that
dimension.

---

## Chapter 5 --- Inner Products, Norms and Orthogonality

**Words:** 2,900--3,900. **Citations:** none. **1932 box:** yes, Section 3.
**Display:** a TikZ picture of the projection of a vector onto a line with the residual drawn orthogonal, or a table of $I,X,Y,Z$ with their eigenvalues and eigenvectors.

**The chapter must do.**
- The inner product axioms with the book's convention: linear in the second
  argument, conjugate-linear in the first, symmetric, positive definite. Say
  explicitly that this is a convention and that the other one is a mirror image
  of the book.
- The norm and the metric it gives; the Cauchy--Schwarz inequality, proved, with
  the equality case; the triangle inequality, proved; the reverse triangle
  inequality in an exercise.
- The parallelogram law and the polarization identity, both proved; the sentence
  they earn: the inner product is determined by the norm.
- Orthogonality; Pythagoras, proved; orthogonal sets.
- Gram--Schmidt for a finite list, proved, with the formula; orthonormal basis of
  a finite-dimensional space; coordinates are inner products,
  $\alpha_i=\braket{e_i}{\psi}$.
- Bessel's inequality for a finite orthonormal set, proved; Parseval for a finite
  orthonormal basis, proved; the projection onto a finite-dimensional subspace,
  $P=\sum\ketbra{e_i}{e_i}$, proved to be the map onto the subspace that kills
  the orthogonal complement; $P^2=P=P^{*}$.
- Unitary and Hermitian matrices: $A^{*}$ is the conjugate transpose; unitary
  matrices preserve inner products and norms, proved; the eigenvalues of a
  Hermitian matrix are real and eigenvectors for distinct eigenvalues are
  orthogonal, both proved; the finite-dimensional spectral theorem for Hermitian
  matrices, proved by induction; positive operators.
- The quantity $|\braket{\phi}{\psi}|^2$: name it once as the square of an
  inner product and say that Chapter~\ref{ch:09} will read it as a probability,
  which is why the inner product and not another product is the structure that
  matters.

**Prove.** Cauchy--Schwarz; triangle; parallelogram; polarization (complex case);
Gram--Schmidt; Bessel; the finite spectral theorem.

**Exercises (four to six).** Compute an inner product and a norm in $\C^2$;
verify Cauchy--Schwarz for two given vectors; Gram--Schmidt on $\{1,x,x^2\}$
with the integral inner product on $[0,1]$; show the eigenvalues of a given
$2\times2$ Hermitian matrix are real by computing them; find the projection
matrix onto the span of $(1,\ii)$ in $\C^2$; show that a unitary matrix
preserves the norm using $U^{*}U=\id$.

**Do not.** Write $\braket{\phi}{\psi}$ linear in the first argument. Do not
prove the spectral theorem by assuming eigenvectors exist.

**1932 box.** Section 3 fixes the inner product as complex-valued and conjugate
symmetric so that $\braket{\psi}{\psi}$ is a non-negative real number; the
geometry of orthogonal complements that this chapter begins is what the
projection theorem of the next chapter completes.

---

## Chapter 6 --- Limits, Convergence and Completeness

**Words:** 2,700--3,700. **Citations:** none. **1932 box:** yes, Section 3.
**Display:** a table of $\R^n$, $\ell^2$ and $L^2$ with their norms, inner products and completeness, or a TikZ number line showing a Cauchy sequence closing on an irrational.

**The chapter must do.**
- Sequences and the $\varepsilon$ definition of convergence; a limit is unique,
  proved.
- Cauchy sequences; every convergent sequence is Cauchy, proved; the converse is
  the definition of completeness.
- The rationals are not complete: the decimal approximations to $\sqrt2$ form a
  Cauchy sequence in $\Q$ with no limit in $\Q$, proved using the result of
  Chapter~\ref{ch:02} that $\Q$ has no square root of 2.
- The reals are complete, stated from the least-upper-bound axiom, with a short
  argument for the nested-interval form.
- Metric spaces, normed spaces, Banach spaces, with examples of each; a normed
  space becomes a metric space and not every metric space is a normed one (one
  example of each).
- Series: partial sums, absolute convergence, the geometric series; in a Banach
  space every absolutely convergent series converges, proved.
- $\ell^2$, the square-summable sequences: closed under addition and under
  scaling, proved with Cauchy--Schwarz; complete, with a full proof: a Cauchy
  sequence has Cauchy coordinates, the coordinate limits define a candidate
  limit, the candidate is in $\ell^2$, and the convergence is in the norm.
- $L^2([0,1])$ and $L^2(\R)$: the definition, the integral as inner product, the
  theorem of Riesz and Fischer that the space is complete, stated without proof
  and labelled as the one fact of this chapter we do not prove; functions equal
  almost everywhere are the same element, and why that is necessary.
- Separability: a countable dense subset; $\Q$ dense in $\R$; the polynomials
  with rational coefficients dense in $L^2$ (Weierstrass, stated); $\ell^2$ is
  separable.
- Close with the reason the chapter exists: closed subspaces, and therefore the
  projection theorem, need the limit notion. A subspace that is not closed has no
  closest-point theorem.

**Prove.** Limits are unique; convergent $\implies$ Cauchy; absolutely convergent
series converge; $\ell^2$ is complete.

**Exercises (four to six).** $1/n$ and $1/\sqrt n$ are Cauchy; the partial sums
of $1/n^2$ are Cauchy by comparison with $1/(n(n-1))$; a Cauchy sequence in $\Q$
with no limit in $\Q$; $\ell^2$ is closed under addition; the harmonic sequence
$\{1/n\}$ is not in $\ell^2$; sum a geometric series.

**Do not.** Write "$\lim$" before convergence is established. Call a normed space
complete by definition.

**1932 box.** The space of Section 3 is complete: a Cauchy sequence of vectors in
it is required to have a limit in it, and the projection theorem of that section
would be false without the requirement. In finite dimension completeness is free;
the whole difficulty of the section is that here it is not.

---

## Chapter 7 --- Hilbert Space

**Words:** 3,200--4,300. **Citations:** von Neumann, 1932. **1932 box:** yes, Section 3.
**Display:** a TikZ diagram of $\Hil=M\oplus M^{\perp}$ with a vector split into its two parts, caption naming the projection theorem.

**The chapter must do.**
- Definition: a complex vector space with an inner product, complete in the norm
  it defines. Say that the book follows von Neumann in taking Hilbert spaces to
  be separable and note in one sentence that the non-separable theory exists and
  is not used here.
- Examples: $\C^n$; $\ell^2(\N)$; $L^2([0,1])$. For each, name the inner product
  and say why completeness holds (from the previous chapter).
- Closed subspaces; the orthogonal complement $M^{\perp}$; $M^{\perp}$ is a
  closed subspace, proved; $M\cap M^{\perp}=\{0\}$.
- The projection theorem: for a closed subspace $M$ and a vector $\psi$ there is
  exactly one closest vector in $M$. Full proof by a minimizing sequence and the
  parallelogram law; the decomposition $\psi=P_M\psi+(\id-P_M)\psi$; the
  characterisation $\psi-P_M\psi\in M^{\perp}$; the theorem $M^{\perp\perp}=M$
  for closed $M$.
- Orthonormal bases: existence for a separable infinite-dimensional space by
  Gram--Schmidt applied to a countable dense set; Bessel's inequality, proved;
  Parseval's identity, proved by the projection theorem; the expansion
  $\psi=\sum_n\braket{e_n}{\psi}e_n$ converging in norm; the statement that the
  sum converges in norm and not pointwise, with a warning about reading it as a
  pointwise statement for functions.
- The Riesz representation theorem: every bounded linear functional on $\Hil$ is
  $\psi\mapsto\braket{\phi}{\psi}$ for a unique $\phi$; proved via the kernel
  hyperplane and its orthogonal complement.
- The isometric isomorphism theorem: every separable infinite-dimensional Hilbert
  space is isometrically isomorphic to $\ell^2$. Say what that means for the
  book: there is essentially one Hilbert space, and the examples differ only in
  which representation is convenient.
- The delta function: $\delta$ as physicists use it is not an element of $L^2$;
  the formal "eigenvector of position" is not a vector in the space; the object
  that replaces it is the spectral measure of Chapter~\ref{ch:08}. This is the
  content of the warning box.
- The space of continuous functions on $[0,1]$ with the $L^2$ inner product is
  not complete, so not a Hilbert space: the continuous functions $f_n(x)=x^n$
  converge in the $L^2$ norm to a discontinuous function. Proved as the example
  that shows what "closed subspace" and "complete" are protecting.

**Prove.** $M^{\perp}$ closed; the projection theorem; Bessel; Parseval; Riesz.

**Exercises (four to six).** $M^{\perp}$ is a subspace; the projection of a given
vector onto a given plane in $\R^3$; verify Parseval for a specific vector and
basis in $\ell^2$; find the Riesz vector for a given functional on $\C^3$; show
that the continuous functions with the $L^2$ inner product do not form a Hilbert
space; show $M^{\perp\perp}=M$ for a closed $M$.

**Do not.** Call a subspace closed without argument. Treat an orthonormal basis
as a basis in the algebraic sense of Chapter~\ref{ch:04}: an infinite orthonormal
system spans by limits, and no finite linear combination is an arbitrary vector
of $\ell^2$.

**1932 box.** Section 3 runs from page 18 to page 101 --- the longest section of
the book --- and it is where the geometry of closed subspaces and the projection
theorem are established, with the completeness of the space assumed throughout.

---

## Chapter 8 --- Operators and the Spectral Theorem

**Words:** 3,500--4,600. **Citations:** von Neumann, 1932. **1932 box:** yes, Section 6.
**Display:** a table of the types of operator (self-adjoint, unitary, projection, positive, isometry) with the algebraic condition and one example of each.

**The chapter must do.**
- Linear operators; boundedness; the operator norm and its properties
  $\norm{AB}\le\norm A\norm B$, $\norm{\id}=1$; bounded exactly when
  continuous, proved.
- The adjoint: its existence and uniqueness via Riesz (Chapter~\ref{ch:07});
  $(AB)^{*}=B^{*}A^{*}$, $(\alpha A)^{*}=\bar\alpha A^{*}$, proved;
  self-adjoint, unitary ($U^{*}U=UU^{*}=\id$), projection ($P^2=P=P^{*}$),
  positive, isometry.
- Spectrum and resolvent: $\sigma(A)$ is those $\lambda$ for which
  $A-\lambda\id$ has no bounded inverse; the spectrum of a bounded operator on a
  Hilbert space is non-empty and compact; for self-adjoint $A$ it is a compact
  subset of the real line and $\norm{A}=\sup_{\lambda\in\sigma(A)}|\lambda|$,
  proved in outline.
- Eigenvalues and spectrum are not the same: the multiplication operator by $x$ on
  $L^2([0,1])$ has spectrum $[0,1]$ and no eigenvectors at all. This is the
  example that explains why von Neumann needed a general spectral theorem.
- The spectral theorem, in two stages. First the compact self-adjoint case,
  proved: the eigenvalue of largest modulus is attained by maximising
  $|\braket{\psi}{A\psi}|$ over unit vectors, the eigenvectors are orthogonal,
  the eigenvalues tend to zero, and $A=\sum\lambda_n P_n$.
- Then the general bounded self-adjoint case, stated: there is a projection-valued
  measure $E_A$ on the real line with $E_A(\R)=\id$, and
  $A=\int\lambda\,\dd E_A(\lambda)$; the functional calculus
  $f(A)=\int f\,\dd E_A$; the measure form
  $E_A(\Delta)P$ gives the probability of an outcome in $\Delta$; the
  multiplication-operator form of the theorem, which says every self-adjoint
  operator is multiplication by a real function in some representation. Say
  clearly that these last three statements are quoted and not proved, and say
  what the proof costs.
- The trace: finite-dimensional trace; trace-class operators in $\Hil$; the
  cyclic property $\Tr(AB)=\Tr(BA)$ when the product is trace class;
  $\Tr\ketbra{\psi}{\psi}=1$; Hilbert--Schmidt operators; a density operator is
  a positive operator of trace one. This sets up Chapter~\ref{ch:14}.
- Unbounded operators: position $Q$ and momentum $P=-\ii\,d/dx$ as operators
  defined on domains; a symmetric operator need not be self-adjoint; the warning
  box is about the momentum operator on an interval with the wrong boundary
  condition; Stone's theorem, stated, that a unitary group in time has a
  self-adjoint generator, and a cross-reference to Chapter~\ref{ch:13}.
- End with the sentence that makes the chapter load-bearing: an observable is a
  self-adjoint operator because an observable assigns a probability to every set
  of real numbers, and a projection-valued measure is exactly an assignment of a
  projection to each set.

**Prove.** Bounded $\iff$ continuous; the adjoint exists; the spectrum of a
self-adjoint operator is real; the spectral theorem in the compact self-adjoint
case (full proof, to the point where the quoted theorem takes over);
$\Tr\ketbra{\psi}{\psi}=1$.

**Exercises (four to six).** The adjoint of a given $2\times2$ matrix;
$\norm{A}=\sup_n|a_n|$ for a diagonal operator on $\ell^2$; verify the functional
calculus on a diagonal operator; show $A^{*}A$ is positive and self-adjoint; show
multiplication by $x$ on $L^2([0,1])$ has spectrum $[0,1]$ and no eigenvectors;
show $P^2=P=P^{*}$ for the projection of Chapter~\ref{ch:07}; show a given
symmetric operator on $[0,1]$ with the wrong boundary condition is not
self-adjoint.

**Do not.** Claim the general spectral theorem is proved. Use "$\sigma$" before
defining it. Write $\int\lambda\,\dd E_A(\lambda)$ as if $E_A$ were a function
valued in the reals: it is valued in projections.

**1932 box.** Section 6, *General Considerations* (pages 184--222), develops the
theory of the spectrum of a general operator, the resolution of the identity and
the functional calculus. Von Neumann needed the general case and not only the
compact one because the position operator has no eigenvectors in the space.
