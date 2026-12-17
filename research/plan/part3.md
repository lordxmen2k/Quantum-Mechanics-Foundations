# Part III --- Statistics and Composition

Four chapters. Density operators, the theorem that fixes the Born rule, tensor
products, and entanglement.

---

## Chapter 14 --- Density Operators

**Words:** 3,000--4,100. **Citations:** von Neumann, 1932. **1932 box:** yes, Section 4.
**Display:** a table of two or three different ensembles that give the same density operator, or a TikZ picture of the Bloch sphere with the pure states on the surface.

**The chapter must do.**
- The preparation problem: some preparations are statistical mixtures (an oven,
  a coin, a beam split by a shutter). A mixture of states is not one state, and
  the book needs an object that describes it.
- The density operator $\rho=\sum_i p_i\ketbra{\psi_i}{\psi_i}$, with $p_i\ge0$,
  $\sum p_i=1$. Its properties: self-adjoint, positive, trace one, proved. Pure
  if and only if $\rho^2=\rho$, proved, and then $\rho=\ketbra{\psi}{\psi}$ for a
  unit $\psi$.
- The expectation: $\langle A\rangle=\Tr(\rho A)=\sum_ip_i\braket{\psi_i}{A\psi_i}$,
  proved from Chapter~\ref{ch:11}. The Born rule in trace form,
  $p(\Delta)=\Tr(\rho E_A(\Delta))$.
- The ensemble is not the state: construct two different ensembles with the same
  density operator, namely the two pairs
  $\{\ket0,\ket1\}$ and $\{\ket+,\ket-\}$ each with weight one half, both giving
  $\rho=\tfrac12\id$. Prove that both give the same statistics for every observable.
  This is the chapter's central result: the state is not the list of states in the
  mixture.
- The Bloch vector: for a qubit,
  $\rho=\tfrac12(\id+r_1\sigma_x+r_2\sigma_y+r_3\sigma_z)$; $\Tr\rho=1$ is
  automatic; positivity if and only if $|r|\le1$, proved; pure states are the
  surface $|r|=1$; the maximally mixed state is the centre. The set of density
  operators of a qubit is the ball.
- The geometric picture of the pure states of a qubit: the six states $\ket0$,
  $\ket1$, $\ket\pm$ on three axes.
- Convexity: the density operators form a convex set; the pure states are exactly
  its extreme points, proved: a pure state written as $t\rho_1+(1-t)\rho_2$
  forces $\rho_1=\rho_2$.
- Mixed not the same as ignorant: the reduced state of an entangled pair is mixed
  with no ignorance involved (Chapter~\ref{ch:17}); the mixed state of a system
  is a statement about its preparation or its correlations, and the formalism does
  not distinguish the two. Also: the purification of any density operator, stated
  here and constructed in Chapter~\ref{ch:16}.
- Evolution: $\rho\mapsto U\rho U^{*}$; a measurement map is the subject of
  Chapter~\ref{ch:19}.
- The warning box: "a mixed state is a pure state we happen not to know." Give
  the counterexample: a Bell pair's reduced state is $\tfrac12\id$, which no
  ignorance of a pure state of the subsystem can produce, and which is not the
  same as the pure state of the pair.

**Prove.** $\rho$ self-adjoint, positive, trace one; pure iff $\rho^2=\rho$;
the expectation formula; the two ensembles give one $\rho$; $|r|\le1$ iff
positive; pure states are extreme points.

**Exercises (four to six).** Compute $\rho$ for a 50--50 mixture of $\ket0$ and
$\ket+$. Show $\Tr\rho^2=1$ if and only if the state is pure. Two ensembles for
$\tfrac12\id$ and the proof that every observable agrees on them. Compute the
Bloch vector and the purity of a given state. Show that a convex combination of
two density operators is a density operator. Show that the extreme points of the
qubit ball are the surface.

**Do not.** Write $\rho$ as a matrix before defining what it is. Say a mixed
state "contains less information" without saying what that would mean.

**1932 box.** Section 4 introduces the statistical operator: the state of a
preparation is an operator $R$ with $\Tr R=1$ and $R\ge0$, and the expectation of
an observable $A$ is $\Tr(AR)$. That formula, and the name, are von Neumann's.

---

## Chapter 15 --- Why Probabilities Have the Form They Do

**Words:** 3,200--4,300. **Citations:** Gleason, 1957; Busch, 2003. **1932 box:** yes, Section 4.
**Display:** a TikZ picture of three unit vectors in a real plane with a sum zero, illustrating Gleason's frame argument, or a table of the values a non-tracial measure takes in $\C^2$.

**The chapter must do.**
- The question: Chapter~\ref{ch:11} assumed the Born rule. Is it a free choice?
  Suppose only that a probability assignment on the projections is additive on
  orthogonal families and gives one to the identity. What functions are possible?
- State the axioms for a measure on the projections: $f(P)\ge0$, $f(\id)=1$,
  $f(P+Q)=f(P)+f(Q)$ when $PQ=0$, and $f(0)=0$. Note the additivity is required
  only for orthogonal projections, and explain why: alternatives that are not
  orthogonal do not add, and that is already the content of interference
  (Chapter~\ref{ch:09}).
- Dimension two: the theorem fails, and not for a subtle reason. In $\C^2$ the
  only orthogonal families have two members, so the conditions reduce to
  $f(P_u)+f(P_{u^{\perp}})=1$ for each pair of orthogonal rays; choosing one ray
  from each orthogonal pair and setting $f=1$ on it and $0$ on its complement
  satisfies every condition and takes only the values $0$ and $1$, so it is not
  $\Tr(\rho P)$. Proved, and it is the warning box as well.
- Dimension three and more: Gleason's theorem. Statement: for a Hilbert space of
  dimension at least three, every such $f$ has the form $f(P)=\Tr(\rho P)$ for
  exactly one density operator $\rho$. Say that this is a theorem of 1957 and
  that its proof is the rest of the chapter.
- The shape of the proof, with the part we prove: (i) the three-vector identity:
  for three unit vectors $u,v,w$ in a real two-plane with $u+v+w=0$,
  $\ketbra{u}{u}+\ketbra{v}{v}+\ketbra{w}{w}=\tfrac32\id$ on that plane ---
  prove it by computing in an orthonormal basis; (ii) the lemma that a frame
  function on a real plane is constant: any unit vector can be carried to any
  other by a finite sequence of steps through such triples, so $f$ takes the same
  value on every ray of the plane --- prove the lemma from (i); (iii) state
  honestly that extending this to every ray of a three-dimensional complex space
  needs a continuity argument that we do not reproduce, and say what it costs
  (it is long, and it uses the rich overlapping of two-planes in complex
  dimension three); (iv) once $f$ is continuous and known on rays, define
  $A$ by $A\psi=f(P_\psi)\psi$ and show $A$ is linear and self-adjoint by
  polarization; (v) the normalisation gives $\Tr A=1$.
- The consequences for this book: in dimension three or more the Born rule is not
  a postulate but a consequence of additivity and the structure of the lattice of
  projections. Say what that does and does not mean: the Hilbert space, its
  dimension and its field are still assumptions.
- Busch's theorem (2003): the same statement for effects: a function on the
  effects that is additive on sums of effects, positive and normalised, is
  $E\mapsto\Tr(\rho E)$. Say that the effect version is the one that matches
  Chapter~\ref{ch:12}, and that its proof is much shorter than Gleason's; cite
  Busch for the proof and do not reproduce it.
- A remark on the status of the result: it is a rigidity theorem about the
  mathematical structure, not a derivation of quantum mechanics from logic. The
  lattice of subspaces is the starting point, and it is an assumption.
- The warning box may be the dimension-two counterexample, in which case the
  chapter needs no second warning: use the counterexample as the warning box and
  prove it in the text.

**Prove.** The dimension-two counterexample; the three-vector identity; the
constancy lemma; $\Tr(\rho P)$ is additive on orthogonal projections.

**Exercises (four to six).** Construct the dimension-two counterexample and check
all four conditions. Verify the three-vector identity in a given plane. Verify
that $f(P)=\Tr(\rho P)$ is additive on orthogonal projections. Compute
$\Tr(\rho P)$ for a Bloch state and show it equals $\tfrac12(1+r\cdot n)$.
Show that any measure on the projections of $\C^2$ is determined by its values on
a set of mutually orthogonal pairs, and that there are many.

**Do not.** Claim Gleason's theorem forces complex Hilbert spaces. Do not cite the
theorem and skip the proof entirely: the chapter exists to show the argument.

**1932 box.** Section 4 writes the statistical rule as a trace against an
operator. That was an assumption of the formalism in 1932; in 1957 Gleason showed
that in dimension three or more there is no other way to assign probabilities to
the projections that is additive over orthogonal alternatives.

---

## Chapter 16 --- Composite Systems

**Words:** 3,000--4,100. **Citations:** von Neumann, 1932. **1932 box:** yes, Section 5.
**Display:** a table of the four Bell states with the reduced state of each qubit, or a TikZ picture of a tensor product basis as a square.

**The chapter must do.**
- The composition question: if a system has Hilbert space $\Hil$ and another has
  $\mathcal{K}$, what is the Hilbert space of the pair? Not the Cartesian product
  (whose dimension is the sum) but the tensor product (whose dimension is the
  product).
- The construction: $\Hil\otimes\mathcal{K}$ spanned by formal products
  $\psi\otimes\phi$ with the bilinear relations; basis from bases, so
  $\dim=mn$, proved; the inner product on products extended; the notation
  $\ket{\psi}\ket{\phi}$.
- Operators: $A\otimes B$; $(A\otimes B)(C\otimes D)=AC\otimes BD$; adjoint of a
  product; the identity; a product operator acts on the two sides independently.
- The partial trace: the definition for a finite-dimensional space,
  $\Tr_B(A\otimes B)=A\,\Tr B$ extended by linearity; write it out in a basis,
  $\rho_A(i,i')=\sum_j\rho(i,j;i',j)$, and compute it for a $4\times4$ example.
- The defining property: $\Tr(\rho\,(A\otimes\id))=\Tr(\rho_A A)$ for every $A$,
  proved; so $\rho_A$ is the state of the first system alone. This is what the
  reduced state means.
- Product states: $\rho=\rho_A\otimes\rho_B$; here the two sides have
  independent statistics. Non-product states: the subject of Chapter~\ref{ch:17}.
- The reduced state of a pure state is mixed unless the state is a product,
  proved; the example $\ket{\Phi^+}$ with both reductions $\tfrac12\id$,
  computed.
- No-signalling: any operation on the second system, unitary or a measurement,
  leaves the reduced state of the first unchanged; proved for a local unitary
  $\id\otimes U$, and for a local measurement, using the partial trace and
  $\Tr(U\chi U^{*})=\Tr\chi$.
- Purification: for any density operator $\rho$ on $\Hil$ there is a pure state
  on $\Hil\otimes\mathcal{K}$ with reduced state $\rho$; construct it from the
  spectral decomposition, proved. Say why that matters: the mixed states of
  Chapter~\ref{ch:14} are all reductions of pure states of larger systems.
- Tensor products of density operators, and the statement that a composite state
  can be entangled while both its reductions are maximally mixed.
- Warning box: the composite's space is not the Cartesian product; and "two
  systems, each in a definite state, always give a product state" is false when
  the word "each" is read as "the pair was prepared in a product".

**Prove.** $\dim(\Hil\otimes\mathcal{K})=mn$; the defining property of the
partial trace; the reduction of $\ket{\Phi^+}$ is $\tfrac12\id$; no-signalling
for local unitaries; the purification construction.

**Exercises (four to six).** Compute the partial trace of a given two-qubit state
and its marginals. Count the dimension of a three-qubit space. Show that the
tensor product of two $2\times2$ operators has the stated matrix. Verify the
defining property of the partial trace for a given $A$. Show that the reduction
of a product state is the factor. Construct a purification of a given mixed state.

**Do not.** Say "the quantum computer runs on tensor products" or any such thing.
Do not call the partial trace a measurement: it is what a measurement would fail to
distinguish.

**1932 box.** Section 5 composes the object and the apparatus into one system
whose space is built from the two, and Section 7 uses that composition for the
measuring process. The composition rule is a tensor product, and the two
reductions need not be enough to determine the joint state.

---

## Chapter 17 --- Entanglement

**Words:** 3,100--4,200. **Citations:** Einstein, Podolsky \& Rosen, 1935; Schrödinger, 1935; Coffman, Kundu \& Wootters, 2000. **1932 box:** yes, Section 7.
**Display:** a table of the four Bell states with the correlation function of each, or a TikZ graph of the singlet correlation $-\cos\theta$ against $\theta$.

**The chapter must do.**
- Definition: a pure state of a composite is a product if it is
  $\ket{\psi}\otimes\ket{\phi}$; otherwise entangled. For density operators, a
  product if $\rho=\rho_A\otimes\rho_B$. Say that the definition is not a
  judgement about distance: it is a statement about the rank of a matrix.
- The Schmidt decomposition, proved: every $\ket{\Psi}\in\Hil\otimes\mathcal{K}$
  can be written $\sum_i\sqrt{p_i}\ket{a_i}\ket{b_i}$ with orthonormal
  $\{a_i\}$ and $\{b_i\}$ and non-negative $p_i$; the number of terms is the
  rank of the coefficient matrix, and the state is a product exactly when the
  count is one. Give the proof through the matrix of coefficients: write
  $\ket{\Psi}=\sum_{ij}C_{ij}\ket{e_i}\ket{f_j}$, take the singular value
  decomposition (or the eigenbasis of $CC^{*}$), and reassemble.
- The four Bell states of two qubits; their reductions are all $\tfrac12\id$;
  the singlet $\ket{\Psi^-}$ is rotationally invariant, the others are not
  (state it, compute one case); the correlations of the singlet:
  $\EE(\sigma\cdot a,\sigma\cdot b)=-a\cdot b$, computed at three angles.
- The EPR argument, reconstructed as an argument with its hypotheses on the
  table: perfect correlations for the singlet; if a measurement of $A_x$ on one
  side predicts with certainty the outcome of the same observable on the other,
  and if local realism holds (the remote outcome is a fact independent of what is
  measured here), then the remote system has a definite value for each of three
  observables; but the singlet gives the same correlations with the roles
  exchanged, so the remote values for $\sigma_x$, $\sigma_y$, $\sigma_z$ would
  have to be definite simultaneously, which is incompatible with the algebra of
  Chapter~\ref{ch:10} (operators that anticommute cannot have simultaneous
  values). EPR conclude the description is incomplete. Be exact: the conclusion
  is conditional on local realism, and Chapter~\ref{ch:26} tests that hypothesis
  rather than the conclusion.
- Schrödinger's 1935 paper: the word Verschränkung; the observation that a
  superposition of two composite states, each with its own correlation, is not a
  mixture of those correlations; the cat as the same point made with a live
  animal. Say that the cat is a statement about the formalism and not an
  experiment.
- No-signalling as a theorem, restated as a statement about correlations:
  the marginal on one side is unchanged by anything done on the other. The
  consequence: the correlations cannot be used to send a message, and every
  account of them must respect that. Cite nothing for it; it is proved.
- Monogamy: a state of three systems cannot have both $AB$ and $AC$ maximally
  entangled; the Coffman--Kundu--Wootters inequality stated for three qubits in
  the form $C_{AB}^2+C_{AC}^2\le C_{A(BC)}^2$, with the two-qubit case
  $C_{AB}^2+C_{AC}^2\le1$ for a pure three-qubit state; do not prove it, and say
  so. Use it to explain why a Bell pair cannot be "shared".
- The conditional state: measuring one side leaves the other side in a state
  conditioned on the outcome; the mixture over the outcomes gives back the
  original marginal, which is why there is no signalling and yet the correlations
  are there. Compute this for the singlet.
- Warning box: "entanglement means instantaneous communication between the
  particles" and "measuring here changes the state there". Say precisely what
  changes (the conditional state, and nothing observable in the marginal).

**Prove.** The Schmidt decomposition; entanglement iff Schmidt rank exceeds one;
the singlet correlations; no change in the marginal under a local measurement.

**Exercises (four to six).** Schmidt-decompose a given two-qubit vector. Show a
given vector is entangled by computing the rank of its coefficient matrix. Compute
the singlet correlation for three angles and compare with $-\cos\theta$. Verify
the marginal of a Bell state and show it is unchanged after a local measurement.
Compute the conditional state of one qubit after a measurement of the other.
Show that $\ket{\Phi^+}$ is not rotationally invariant but $\ket{\Psi^-}$ is.

**Do not.** Describe entanglement as "spooky action". Do not say a measurement on
one side "instantly changes" anything observable. Do not claim Bell's theorem here:
that is Chapter~\ref{ch:26}.

**1932 box.** Section 7 assumes that the object and the apparatus form one system
whose state is not determined by the two reductions: the joint state carries the
correlations. Von Neumann needed that composition for the measuring process; it
is the same structure that the EPR argument turns into a question about
completeness.
