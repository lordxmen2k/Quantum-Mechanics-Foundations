# Part VI --- What the Theory Cannot Do

Three chapters of no-go theorems. Each theorem is a statement about a class of
theories; each is proved or its proof is attributed precisely.

---

## Chapter 26 --- Bell's Theorem

**Words:** 3,400--4,600. **Citations:** Bell, 1964; Bell, 1966; Clauser, Horne, Shimony \& Holt, 1969; Freedman \& Clauser, 1972; Clauser \& Horne, 1974; Aspect, Grangier \& Roger, 1982; Cirel'son, 1980; Mermin, 1993; Hensen et al., 2015; Giustina et al., 2015; Shalm et al., 2015; Rosenfeld et al., 2017. **1932 box:** no.
**Display:** a table of the experiments from 1972 to 2017 with the inequality tested and the loophole closed, or a TikZ graph of $S(\theta)$ against $\theta$ reaching $2\sqrt2$.

**The chapter must do.**
- The class of theories at issue: a local hidden-variable model. Variable
  $\lambda$ with a distribution $\rho(\lambda)$; for each setting $a$ on one side
  a function $A(a,\lambda)\in\{+1,-1\}$ and for each $b$ a function
  $B(b,\lambda)$; the joint probability factorises given $\lambda$. Name the
  assumptions: locality (the outcome on one side does not depend on the setting on
  the other), measurement independence (the settings do not depend on $\lambda$),
  and the existence of the $\lambda$'s. Say that the last is the hypothesis
  "hidden variables".
- The derivation of the CHSH inequality, in the deterministic form first: for
  fixed $\lambda$,
  $A_0(B_0+B_1)+A_1(B_0-B_1)$ with all symbols $\pm1$; since one of $B_0+B_1$ and
  $B_0-B_1$ is zero and the other is $\pm2$, the expression is $\pm2$; hence
  $|S(\lambda)|\le2$; averaging over $\lambda$ gives $|S|\le2$. Proved, in a few
  lines, and this is the heart of the chapter.
- The quantum value: for the singlet, $E(a,b)=-\cos\theta$ where $\theta$ is the
  angle between the settings, derived from the state. Take settings in a plane at
  $0$, $\pi/4$, $\pi/2$, $3\pi/4$; compute $S=2\sqrt2$; show the arithmetic.
- Tsirelson's bound: for any state and any two pairs of dichotomic observables,
  $|S|\le2\sqrt2$; proved with the operator identity
  $S^2=4\id+[A_0,A_1][B_1,B_0]$ and $\norm{[A_0,A_1]}\le2$ (with the proof that
  $\norm{[A_0,A_1]}\le2$ when $A_i^2=\id$ and the operators are self-adjoint),
  then $\norm{S^2}\le8$. So the quantum maximum is exactly $2\sqrt2$ and the
  singlet attains it. Say that this is a theorem about the formalism and not about
  nature.
- The experiments, in order and with what each achieved: Freedman and Clauser
  (1972) the first, with the detection loophole open; Aspect, Grangier and Roger
  (1982) with time-varying analysers, closing the locality loophole in part;
  Hensen et al. (2015) with electron spins separated by 1.3 km, Giustina et al.
  and Shalm et al. (2015) with photons, closing the detection and locality
  loopholes together; Rosenfeld et al. (2017) with atoms in an event-ready scheme;
  each reports a violation of the CHSH inequality under the stated conditions. Be
  careful and modest: say what each experiment establishes, and that the
  remaining assumption in each is measurement independence and the reliability of
  the apparatus.
- Clauser and Horne (1974) on the assumptions made precise; Bell's 1966 paper as
  the second theorem (contextuality), handed to Chapter~\ref{ch:27}; Mermin's
  review as the place to see both theorems in one frame.
- What the theorem does and does not say: it excludes local hidden-variable models
  for the observed correlations, given the assumptions; it does not exhibit a
  mechanism; it does not say that the theory is nonlocal in the sense of
  signalling, since Chapter~\ref{ch:17} proved that the marginals are unchanged.
  State the conclusion as a statement about the class of theories, in those words.
- The loopholes as a list, each with what it would take to evade it: detection
  (fair sampling), locality, freedom (measurement independence, and
  superdeterminism as the exotic case), and the assumption that the settings and
  outcomes are the events the statistics say they are.
- Warning box: "Bell's theorem proves quantum mechanics is nonlocal." It proves
  that no local hidden-variable model reproduces the correlations; "nonlocal" in
  the signalling sense is excluded separately by the no-signalling theorem of
  Chapter~\ref{ch:17}.

**Prove.** The deterministic CHSH bound and its averaging; the singlet correlation
$-\cos\theta$; the value $2\sqrt2$ for the chosen settings; Tsirelson's bound.

**Exercises (four to six).** Verify $S=2\sqrt2$ for the four angles in the
plane. Prove $|S(\lambda)|\le2$ for all sixteen deterministic assignments
(by the algebraic argument). Verify the two steps of Tsirelson's bound and the
inequality $\norm{[A_0,A_1]}\le2$. Compute $E(a,b)$ for the singlet and for the
product state $\ket{00}$ at a given angle. Show that a single setting pair's
correlations can always be matched by a local model. Show that the maximum $S$ for
a product state is $2$.

**Do not.** Describe entanglement as "spooky action at a distance" outside of
attributing the phrase. Do not report a numerical violation without the paper's
own conditions.

---

## Chapter 27 --- Contextuality: The Kochen--Specker Theorem

**Words:** 3,200--4,300. **Citations:** Kochen \& Specker, 1967; Mermin, 1990; Peres, 1990; Klyachko et al., 2008; Kirchmair et al., 2009; Spekkens, 2005; Birkhoff \& von Neumann, 1936. **1932 box:** no.
**Display:** a table of the nine observables of the Mermin--Peres square as a $3\times3$ array with the six context products, or a TikZ picture of the five-ray configuration.

**The chapter must do.**
- The question: is there a function $v$ from the projections of a Hilbert space
  to $\{0,1\}$ with $v(\id)=1$ and $v(P+Q)=v(P)+v(Q)$ for orthogonal $P$, $Q$?
  Such a function is a noncontextual assignment of values: the value of a
  projection does not depend on which other projections are measured with it, and
  the sum rule says the values add on orthogonal alternatives.
- In dimension two such functions exist: this is the counterexample of
  Chapter~\ref{ch:15} read in the new language. Say so in one sentence.
- The Kochen--Specker theorem (1967): in dimension three and higher no such
  function exists. The original proof uses 117 projections in $\C^3$ whose
  orthogonality relations force a contradiction; state the theorem and say that our
  proof of it will be the smaller contradiction of Mermin and Peres in dimension
  four, which is the same theorem with fewer vectors.
- The Mermin--Peres square, set out and proved. The nine observables, as a
  $3\times3$ array of tensor products of Pauli matrices:
  $$\begin{array}{ccc}
  X\otimes I & I\otimes X & X\otimes X\\
  I\otimes Y & Y\otimes I & Y\otimes Y\\
  X\otimes Y & Y\otimes X & Z\otimes Z
  \end{array}$$
  Each row and each column consists of three commuting operators; the product
  along rows one and two is $+I$, along row three is $+I$, along columns one and
  two is $+I$, and along column three is $-I$ (verified, and the verification is
  the exercise). A value assignment $v$ with the product rule on each context must
  then have $v$ multiplying to $+1$ on five contexts and to $-1$ on the sixth,
  giving $-1$ overall; but each of the nine observables appears in exactly two
  contexts, so the product of all six context products is
  $(\prod_{i=1}^9v(O_i))^2=+1$. Contradiction. Proved.
- The difference from Bell: the argument uses one system and no pairs, no
  locality and no statistics; it is state-independent: it does not matter what the
  state is. Say what it costs: the assumption that a hidden variable assigns a
  value to every observable independent of the context. Any hidden-variable
  account of quantum theory must therefore be contextual, and Chapter~\ref{ch:30}
  will say where each account pays.
- Spekkens' general formulation: a model is noncontextual if the value assigned to
  a preparation, a transformation or a measurement is independent of the
  operational equivalence class; state the definition and its operational
  criterion, and cite. Say that the 1967 theorem is the sharp-observable case of
  the definition.
- Sharp and unsharp: the theorem concerns projections; if an observable is
  unsharp (Chapter~\ref{ch:12}), the sharpness assumption is what fails, and
  unsharp observables can be jointly measurable. Say that a Kochen--Specker
  argument for effects does not exist in the same form because of this.
- The five-ray test of Klyachko and colleagues in dimension three: five rays
  arranged so that non-adjacent rays are orthogonal; the resulting inequality has a
  bound for noncontextual models and is violated by the quantum correlations;
  describe the configuration and the experiment that tested it (an ion trap,
  Kirchmair et al., 2009, state-independent and robust to the choice of state);
  report the result qualitatively. Do not print a numerical bound for the
  inequality unless it is derived in the text from the configuration.
- The lattice of projections: Birkhoff and von Neumann (1936) showed that the
  projections of a Hilbert space form an orthomodular lattice and proposed it as a
  propositional calculus. Show by an example that the lattice is not distributive:
  in $\C^2$ the projections form the lattice with zero, one and three atoms that
  is not distributive; exhibit three projections with
  $P\wedge(Q\vee R)\ne(P\wedge Q)\vee(P\wedge R)$. Proved.
- Warning box: "the Kochen--Specker theorem shows that quantum observables are not
  real." It shows that no assignment of values to all observables at once is
  independent of the context; in each context the observables have values.

**Prove.** The commuting relations in each context; the product of each context;
the parity contradiction; non-distributivity in $\C^2$; the existence of
valuations in dimension two.

**Exercises (four to six).** Verify that every row and column commutes. Compute
the six context products. Give the parity contradiction in your own words. Verify
the products of the observables in the square by direct multiplication of the
$4\times4$ matrices. Show that the projections of $\C^2$ do not form a
distributive lattice. Show that a two-dimensional space admits a valuation.

**Do not.** Claim a smaller Kochen--Specker set than you have verified. Do not say
that contextuality requires two particles (the square has two qubits; the 1967
theorem has one system in three dimensions; both are contextuality).

---

## Chapter 28 --- No-Go Theorems and What They Cost

**Words:** 3,100--4,200. **Citations:** Pusey, Barrett \& Rudolph, 2012; Colbeck \& Renner, 2012; Frauchiger \& Renner, 2018; Hardy, 1992. **1932 box:** no.
**Display:** a table of the four theorems of Parts VI with the assumption each negates, or a TikZ diagram of Hardy's four events and their probabilities.

**The chapter must do.**
- What a no-go theorem is: hypotheses, a class of theories, a contradiction; the
  reader's job is to see which hypothesis the theorem refutes and what the
  alternatives are. List the theorems of Parts VI so far in that shape.
- Hardy's argument without inequalities (1992): a state and two bases in which
  four events have probabilities $p_1=p_2=p_3=0$ in some combination and a fourth
  is positive; a local hidden-variable account requires the fourth to vanish; the
  quantum prediction for it is computed. Choose the state
  $\ket{\psi}=\tfrac1{\sqrt3}(\ket{00}+\ket{01}+\ket{10})$ and the bases
  $\{\ket0,\ket1\}$ on each side; compute the four probabilities, including the
  one that local realism makes impossible, and report the arithmetic you compute.
  Do not import a number without computing it in the text.
  Then the logic: with $p(1,1)=0$ in the first setting pair, and with the
  probabilities of the other events positive, a deterministic assignment gives a
  contradiction; the conclusion is again that no local hidden-variable model
  reproduces the theory.
- The Pusey--Barrett--Rudolph theorem (2012): the quantum state cannot be a
  probability distribution over an underlying state; the class excluded is the
  $\psi$-epistemic one. State the theorem and its hypotheses: preparations are
  independent, the model reproduces the quantum predictions, and the ontic state
  space is shared between preparable states. Give the argument: for two
  non-orthogonal states $\ket{\psi_0}$, $\ket{\psi_1}$ with overlap $s$, and $n$
  independent copies, the four product states
  $\ket{\psi_x}^{\otimes n}\ket{\psi_y}^{\otimes n}$ are pairwise
  distinguishable with an error that tends to zero; if the two single-copy
  distributions overlap on some $\lambda$, then the product distribution assigns
  positive weight to a common $\lambda^{\otimes n}$ for all four, which makes them
  indistinguishable to any measurement, in contradiction with the quantum
  prediction. Give the bound on the error as the quantity that tends to zero and
  prove the step that hinges on the overlap. Say which step is the subtle one
  (that the product of the distributions must be the distribution of the product
  preparation) and that PBR is the place where the argument for general states is
  given.
- Colbeck and Renner (2012): a different route to the same conclusion, under
  assumptions about the non-retrocausal freedom of the measurement settings and
  the completeness of the predictions; state the result and its assumptions
  briefly, and note that the distinction between the two theorems is in the
  assumptions, not in the conclusion.
- Frauchiger and Renner (2018): the four-agent argument. State the three
  assumptions: (Q) quantum theory is valid universally, including for agents who
  measure other agents; (C) the agents' inferences are consistent; (S) a
  measurement has a single definite outcome. Say that the paper exhibits a
  protocol of four agents in which (Q) and (C) lead one agent to a certainty about
  the outcome of another agent's measurement that contradicts what (Q) predicts
  for that outcome; give the structure of the four steps and the fact that each
  step is a probability-one inference; and say clearly that the protocol's
  circuit is short and should be read in the paper, and that this book does not
  reproduce it step by step. Then present the two-agent version in full, which is
  Wigner's friend from Chapter~\ref{ch:20}, and say that the 2018 argument is the
  same structure extended to a chain of agents. This is the honest treatment: the
  theorem's statement and cost are given, its full protocol is attributed.
- The table of costs, which is the chapter's real result: Bell excludes locality
  for hidden variables; Kochen--Specker excludes noncontextual hidden variables;
  PBR excludes $\psi$-epistemic models (so the state is ontic); Frauchiger--Renner
  excludes the conjunction of universal validity, consistency and single outcomes.
  Say that each theorem is a constraint on a class of theories and that the table
  is the map of those constraints.
- What the cost is for an interpretation: the table in Chapter~\ref{ch:30} will
  line these up with the interpretation each one refutes or constrains.
- Warning box: "PBR proves the wave function is real." It proves the state is not
  a probability distribution over other facts, given its assumptions; it does not
  say the state is a physical field, nor that it is a thing in space.

**Prove.** Hardy's four probabilities; the PBR indistinguishability step; the
two-agent Frauchiger--Renner structure in the Wigner's friend form.

**Exercises (four to six).** Compute the four Hardy probabilities for the given
state and bases. Verify the PBR overlap bound for given overlap $s$ and one copy.
Show that $\psi$-epistemic single-copy models exist in dimension two (the
counterexample of Chapter 15 does the work). Identify the assumption each
theorem negates. Write the Wigner's friend state from outside and compute the
outcome probability. Compute the probability that a given protocol step gives
certainty.

**Do not.** Reproduce the Frauchiger--Renner protocol from memory: give its
statement, its structure and its cost, and attribute the circuit to the paper. Do
not say that any of these theorems refutes quantum theory.
