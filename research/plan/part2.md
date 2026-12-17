# Part II --- The Postulates

Five chapters that state the theory. Each postulate is given its mathematical
content, its statistical reading, and the limits of that reading. The 1932 boxes
point at Sections 4, 5 and 7.

---

## Chapter 9 --- States, Rays and Superposition

**Words:** 3,100--4,100. **Citations:** Born, 1926. **1932 box:** yes, Section 4.
**Display:** a TikZ picture of two slits, two paths and an interference pattern on a screen, or a table of the four one-qubit states $\ket0,\ket1,\ket+,\ket-$.

**The chapter must do.**
- The first postulate: the state of a system is a ray in a Hilbert space, that
  is a unit vector with the overall phase forgotten. Explain the two operations
  of the ray: nothing physical changes when $\ket{\psi}$ is replaced by
  $\ee^{\ii\theta}\ket{\psi}$; the relative phase of two components does change
  physics, and this is the whole content of interference.
- Prove the point rather than assert it: the statistics of Chapter~\ref{ch:11}
  depend on $\ket{\psi}$ only through $|\braket{\phi}{\psi}|^2$; and conversely,
  if $|\braket{\phi}{\psi}|=|\braket{\phi}{\psi'}|$ for every unit $\phi$, then
  $\psi'=\ee^{\ii\theta}\psi$. Prove the converse in $\C^2$ and give the
  general statement.
- A preparation is a procedure; a state is what all preparations that give the
  same statistics have in common. Say plainly that the state is a bookkeeping
  device for statistics, and that whether it is more than that is the question of
  Part VI.
- Superposition: linear combinations with complex coefficients, normalised. The
  principle is that if two states are possible so is every normalised
  combination; say that this is a postulate and not a theorem.
- Interference computed in full: two paths with amplitudes $a_1$ and $a_2$, so the
  total amplitude is $a_1+a_2$ and the probability is
  $|a_1+a_2|^2=|a_1|^2+|a_2|^2+2\operatorname{Re}(\bar a_1a_2)$. Do the double
  slit with this: equal amplitudes, phase difference from the path difference
  $\delta$, and the pattern $\cos^2(\pi\delta/\lambda)$; the bright fringes and
  the dark ones. It is the chapter's worked example and it must be computed, not
  drawn.
- Which-path information: if the paths are labelled by orthogonal states of
  something else, the cross term vanishes because the two amplitudes are
  orthogonal in the label. Derive the disappearance of the fringes from the
  orthogonality, not from "disturbance".
- Normalisation and the meaning of amplitude; a remark that probability amplitudes
  are not probabilities because they add.
- The one-qubit states: $\ket0,\ket1$, the combinations $\ket\pm$, and the
  statement that $\ket+$ and $\ket-$ give the same statistics for one family of
  measurements and opposite ones for another.

**Prove.** Phase invariance of $|\braket{\phi}{\psi}|^2$; the ray is determined
by its statistics (converse, in $\C^2$); the interference identity above.

**Exercises (four to six).** Compute the interference term for given amplitudes
and a given phase. Show that normalising $\ket{\psi}$ does not change any
probability. Show that $|\braket{\phi}{\psi}|$ is unchanged when both vectors
are multiplied by phases. Prove the ray lemma for $\C^2$. Find a state
orthogonal to a given superposition. Show that if two amplitudes are orthogonal
in the label the cross term vanishes.

**Do not.** Say the phase is "unobservable" without saying which phase (the
overall one). Do not explain interference as particles "interfering with
themselves" or as waves "cancelling out": the algebra in the chapter is the
explanation.

**1932 box.** Section 4 turns the statistical problem of Section 1 into a
mathematical one: to a preparation belongs a vector, and all the statistical
assertions of the theory are assertions about that vector. Von Neumann's
insistence that the state is a mathematical object fixed by statistics, and not
a picture of a wave, is the same point as the ray.

---

## Chapter 10 --- Observables and Their Spectra

**Words:** 3,000--4,000. **Citations:** von Neumann, 1932. **1932 box:** yes, Section 5.
**Display:** a table of the Pauli operators with their matrices, eigenvalues and eigenstates, or a TikZ picture of the spectral decomposition of an operator into projections.

**The chapter must do.**
- The second postulate: an observable is a self-adjoint operator on the Hilbert
  space of the system, and the possible outcomes of a measurement of it are the
  spectral values. Say why self-adjoint: those and only those have real spectra
  and orthogonal families of spectral projections (Chapter~\ref{ch:08}).
- The spectral measure $E_A$: for a set $\Delta$ of real numbers, $E_A(\Delta)$
  is a projection, $E_A(\R)=\id$, and the probability of an outcome in $\Delta$
  is $\braket{\psi}{E_A(\Delta)\psi}$ (Chapter~\ref{ch:11} turns this into the
  rule). The discrete case: $A=\sum_n a_n P_n$, $P_n$ the projection onto the
  eigenspace of $a_n$, possibly degenerate.
- Degeneracy: an eigenspace can have dimension greater than one; the outcome
  fixes the value and not the state; a complete set of commuting observables is
  what fixes the state.
- Compatible observables: $A$ and $B$ commute exactly when they have a common
  orthonormal eigenbasis (finite-dimensional proof), and then they can be
  measured together; when they do not commute, no joint assignment of values to
  both is possible (this is sharpened in Chapter~\ref{ch:27}).
- Worked example: the Pauli matrices; $\sigma_z$ with eigenvalues $\pm1$;
  $\sigma_x$, $\sigma_y$; the spectrum of $\sigma_z+\sigma_x$ computed as
  $\pm\sqrt2$ by the characteristic polynomial; the $\sigma_z$ and $\sigma_x$
  eigenbases expressed in each other and the overlap $1/\sqrt2$.
- The statement of the postulate in the language of measurement: a measurement of
  $A$ yields a value in $\sigma(A)$, and that is the only thing the postulate
  says. Say clearly what it does not say: it says nothing about an apparatus, a
  disturbance, or the state after the measurement (Chapter~\ref{ch:19}).
- The trace form for a mixed state, $\Tr(\rho E_A(\Delta))$, stated here and
  derived in Chapter~\ref{ch:14}.
- Position and momentum as the two unbounded observables of a particle; their
  spectra are $\R$ and their eigenstates do not lie in the space
  (Chapter~\ref{ch:07}). A short paragraph, because the honest treatment is
  Chapter~\ref{ch:13}.

**Prove.** Commuting self-adjoint operators have a common eigenbasis in finite
dimension; the spectrum of $\sigma_z+\sigma_x$; no common eigenbasis for
$\sigma_z$ and $\sigma_x$.

**Exercises (four to six).** Find the spectral decomposition of a given
$2\times2$ Hermitian matrix. Compute the probability of $+1$ for $\sigma_x$ in
the state $\ket0$. Show that a degenerate eigenvalue leaves the state
undetermined. Show that $\sigma_i\sigma_j=\delta_{ij}\id+\ii\epsilon_{ijk}\sigma_k$
for two named pairs. Show that $[A,B]=0$ implies $AB$ is self-adjoint for
self-adjoint $A$, $B$.

**Do not.** Say an observable "is" a physical quantity in a way that suggests the
operator is the thing on the bench. Do not write $\sigma_z$ has values $\pm1$
"because the spin is $\pm1/2$": the units are the book's business only if you set
them, and in this book $\hbar$ is set to one where it is stated.

**1932 box.** Section 5, *Deductive Development of the Theory* (pages 157--184),
derives the statistical assertions from the operator calculus, with the
observables as the self-adjoint operators whose spectral projections carry the
probabilities.

---

## Chapter 11 --- The Statistical Rule

**Words:** 3,100--4,200. **Citations:** Born, 1926; Heisenberg, 1927; Robertson, 1929. **1932 box:** yes, Section 4.
**Display:** a table of the expectations and variances of the three Pauli operators in the four one-qubit states, or a TikZ picture of the uncertainty relation as a hyperbola.

**The chapter must do.**
- State the rule: for a system in the state $\psi$ and an observable $A$ with
  spectral measure $E_A$, the probability that a measurement of $A$ gives a value
  in $\Delta$ is $\braket{\psi}{E_A(\Delta)\psi}$; in the discrete case
  $p_n=|\braket{\phi_n}{\psi}|^2$ over an orthonormal eigenbasis.
- The expectation $\braket{\psi}{A\psi}$ and the variance
  $\Delta A^2=\braket{\psi}{(A-\braket{\psi}{A\psi})^2\psi}$, both derived
  from the discrete rule; a computation for $\sigma_x$ in $\ket0$.
- Certainty: if the probability of $a$ is $1$ then $\psi$ lies in the eigenspace
  of $a$, proved. This is the only sense in which a state "has a value" in this
  book, and it should be said in those words.
- Born's rule as the special case: for position, the probability density is
  $|\psi(x)|^2$, and for a general $A$ the Born rule is the inner product with
  the spectral projections. Cite Born, 1926 for the reading of $|\psi|^2$ as a
  probability density and be exact about what that paper does.
- Robertson's inequality: for self-adjoint $A$, $B$ and any state,
  $\Delta A\,\Delta B\ge\tfrac12|\braket{\psi}{[A,B]\psi}|$; full proof from
  Cauchy--Schwarz applied to $(A-\langle A\rangle)\psi$ and
  $(B-\langle B\rangle)\psi$, with the real and imaginary parts separated. Then
  the position--momentum case, $\Delta x\,\Delta p\ge\hbar/2$, with the
  commutator $[Q,P]=\ii\hbar\id$ stated (it is a statement about domains; keep
  it short).
- Heisenberg's 1927 argument and what it does and does not establish: the
  microscope argument is about the disturbance of one measurement by another; the
  inequality is about the spreads of two observables in one state. Say which
  claims are theorems and which are heuristics, and cite both papers.
- The trace form: for a density operator $\rho$, the same rule is
  $p(\Delta)=\Tr(\rho E_A(\Delta))$ and $\langle A\rangle=\Tr(\rho A)$.
  Announce the generalisation without proving it (Chapter~\ref{ch:14} does it).
- Sequential measurement, and the reason the rule alone is not a theory of
  measurement: the rule gives the statistics of one observable at a time, and a
  second measurement needs a rule for the state after the first
  (Chapter~\ref{ch:19}). Say it here so the reader is not surprised later.
- Continuity: the map from states to probability distributions is continuous in
  the norm; a short proof or a statement with the reason.

**Prove.** Certainty implies eigenstate; Robertson's inequality; the expectation
formula from the discrete rule.

**Exercises (four to six).** Compute $\langle\sigma_x\rangle$ in $\ket0$ and
$\ket+$. Verify Robertson's inequality for $\sigma_x$ and $\sigma_z$ in
$\ket0$. Compute the variance of $\sigma_z$ in $\ket+$. Show that probability
one implies membership of the eigenspace. Compute $\braket{\psi}{E_A(\Delta)\psi}$
for a given spectral measure and state. Show that a phase on $\psi$ does not
change any expectation.

**Do not.** Write "the uncertainty principle says you cannot know both". Do not
present the microscope argument as a proof. Do not use $\Delta$ for both a set of
outcomes and a spread: use $\Delta A$ for the spread and $\Delta$ for a set, and
say so once.

**1932 box.** Section 4 is where the numbers come from: the statistical assertions
about a preparation are expectations of operators, and von Neumann writes the
expectation as a trace against a statistical operator. That trace formula is the
form in which the rule is stated in this chapter.

---

## Chapter 12 --- POVMs: When a Measurement Is Not a Projection

**Words:** 3,100--4,200. **Citations:** Davies & Lewis, 1970. **1932 box:** yes, Section 7.
**Display:** a table of the three effects of the unambiguous-discrimination POVM with their operators and outcome probabilities, or a TikZ picture of two non-orthogonal states and the three regions of a POVM.

**The chapter must do.**
- Why projections are not the end of the story: a measuring device can be noisy,
  can have outcomes that are not sharp, can be implemented by coupling to an
  ancilla in an unknown state, and can be designed to do a job a projection
  cannot do. All of these are effects.
- Effects: operators $E$ with $0\le E\le\id$; the order on self-adjoint
  operators; a POVM is a family $\{E_i\}$ with $0\le E_i\le\id$ and
  $\sum_iE_i=\id$; a PVM is the special case $E_i^2=E_i$. State the rule:
  $p_i=\braket{\psi}{E_i\psi}$; a PVM of orthogonal projections gives the
  probabilities of Chapter~\ref{ch:11}.
- A two-outcome unsharp measurement of $\sigma_z$: $E_\pm=\tfrac12(\id\pm
  \eta\sigma_z)$ with $0<\eta\le1$; the outcome probabilities computed; the
  statement that $\eta<1$ measures "which of two" less decisively and that it may
  be jointly measurable with something else.
- Joint measurability: two POVMs are jointly measurable if there is one POVM with
  both as marginals; $\sigma_z$ and $\sigma_x$ are not jointly measurable (with
  a short argument), two unsharp versions are; say what this means for the
  Kochen--Specker theorem of Chapter~\ref{ch:27}: unsharp observables can evade
  it, sharp ones cannot.
- Naimark's dilation, in finite dimension, proved: every POVM on $\Hil$ is the
  restriction of a PVM on a larger space $\Hil\oplus\mathcal{K}$ to the original
  space, with the ancillary state fixed. Show the construction explicitly for
  $\{E_i\}$ with rank-one terms.
- The example that makes POVMs necessary: unambiguous discrimination of two
  non-orthogonal states. Two states $\ket{\psi_\pm}$ with overlap $s$; a
  three-outcome POVM with outcomes "1", "2", "don't know", succeeding with
  probability $1-s$; the operators written out and the probabilities computed. No
  measurement by projections can do this. This is the chapter's worked example.
- The general statement that measurement outcomes need not be values of a single
  self-adjoint operator when the measurement is unsharp; and that a POVM with
  rank-one effects on a qubit is a set of positive operators on the Bloch sphere
  (Chapter~\ref{ch:14}), which will be a useful picture later.
- Point forward: where POVMs come from physically is Chapter~\ref{ch:19}, where
  a POVM on the object is shown to be a PVM on object plus ancilla, and that
  construction is the reason to take them seriously.

**Prove.** The probabilities from a POVM sum to one; the unsharp $\sigma_z$ is a
POVM; Naimark's dilation in finite dimension; the discrimination POVM works with
the stated probability.

**Exercises (four to six).** Check that a given family of three operators is a
POVM. Construct an unsharp two-outcome measurement of $\sigma_z$ with a given
$\eta$ and compute the outcome probabilities in $\ket0$. Do the Naimark
construction for the $\ket0/\ket1$ measurement on $\C^2$. Show that every PVM is
a POVM. Show that two given unsharp observables are jointly measurable. Show that
the transposition map is positive but not completely positive (or leave this to
Chapter~\ref{ch:19} and use another exercise).

**Do not.** Call an effect "an observable". Do not say POVMs "allow violation of
no-signalling" or anything about faster-than-light. Do not introduce the word
"instrument" without saying it is the subject of Chapter~\ref{ch:19}.

**1932 box.** Section 7, *The Measuring Process* (pages 222--237), treats the
measuring apparatus as a quantum system coupled to the object, and the
measurements it analyses are the sharp ones. The general effects of this chapter
entered the theory thirty-eight years later; Davies and Lewis's paper is the one
that put them on an operational footing.

---

## Chapter 13 --- Time and Change

**Words:** 3,100--4,200. **Citations:** Heisenberg, 1925; Schrödinger, 1926; Stone, 1932. **1932 box:** yes, Section 5.
**Display:** a TikZ picture of the precession of the Bloch vector of a qubit under $H=\omega\sigma_z/2$, or a table of the pictures of time evolution (Schrödinger, Heisenberg, interaction) with what is fixed in each and what changes.

**The chapter must do.**
- The third postulate: between measurements the state evolves unitarily,
  $\ket{\psi(t)}=U(t)\ket{\psi(0)}$, where $t\mapsto U(t)$ is a strongly
  continuous one-parameter group of unitary operators. Say why unitary: it
  preserves the statistics of Chapter~\ref{ch:11}, which are all that a state is.
- Stone's theorem, stated: such a group has a self-adjoint generator $H$, unique,
  with $U(t)=\ee^{-\ii tH/\hbar}$; the reason is that a group of unitaries has a
  generator and self-adjointness follows from unitarity (Chapter~\ref{ch:08}).
- The Schrödinger equation $\ii\hbar\,d\ket{\psi}/dt=H\ket{\psi}$; the
  Hamiltonian as the generator; energy as the spectrum of $H$.
- Stationary states: if $H\ket{E}=E\ket{E}$ the state only acquires a phase;
  superpositions of different energies interfere in time with frequency
  $Delta E/\hbar$.
- Worked example in full: a qubit with $H=\tfrac\omega2\sigma_z$; compute
  $\ket{\psi(t)}$, the probability of measuring $\sigma_x=+1$ as a function of
  $t$ (it is $\cos^2(\omega t/2)$), and the Bloch vector precessing.
- The uncertainty relation between energy and time, handled honestly: there is no
  self-adjoint operator for time in the Hilbert space (with a short argument from
  the spectrum of $H$ needing to be connected, or the pauli-theorem statement that
  $[T,H]=\ii\hbar$ is impossible when $H$ has a lower bound); what is true is
  the Mandelstam--Tamm relation $\Delta H\,\Delta A\ge\tfrac12\hbar|d\langle A\rangle/dt|$,
  proved from Robertson. Say which statement is the theorem.
- The Ehrenfest relations: $d\langle A\rangle/dt=(\ii\hbar)^{-1}\langle[A,H]\rangle$,
  proved; the classical-looking equations for $\langle Q\rangle$ and $\langle P\rangle$;
  and the sentence that this is the closest the formalism comes to Newton and not
  a derivation of classical mechanics.
- Conserved quantities: $[A,H]=0$ implies the expectation is constant, proved; the
  spectral projections of a conserved $A$ define superselection? No: just say
  conserved.
- Pictures of evolution: Schrödinger (states move), Heisenberg (operators move),
  interaction (both); the statement that the physics is in the same matrix
  elements.
- Why the postulate is the third and not the first: the statistics are prior to
  the dynamics, and the dynamics preserves them.

**Prove.** $U(t)$ preserves inner products; the stationary-state phase result;
Ehrenfest; $[A,H]=0\implies$ expectation constant.

**Exercises (four to six).** Verify that $\ee^{-\ii tH}$ is unitary. Show a
stationary state changes only by a phase. Compute the precession for
$H=\omega\sigma_x/2$ and a given initial state. Prove Ehrenfest's relation for a
given $A$ and $H$. Show that $[A,H]=0$ makes $\langle A\rangle$ constant. Show
that a Hamiltonian with a lower bound admits no operator satisfying
$[T,H]=\ii\hbar$ on a dense domain (the argument with the spectrum, briefly).

**Do not.** Write "the wave function collapses" as part of the evolution: that is
Chapter~\ref{ch:20}'s subject. Do not say $\hat p=-\ii\hbar\nabla$ acts on
everything; it acts on functions in the position representation.

**1932 box.** Section 5 derives the statistics, and time evolution enters there as
a one-parameter family of transformations of the Hilbert space generated by the
energy operator. The two roads into the theory --- Heisenberg's matrices and
Schrödinger's differential equation --- are the subject of the papers cited.
