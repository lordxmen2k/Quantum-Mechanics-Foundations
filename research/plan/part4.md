# Part IV --- Measurement and the Measuring Process

Four chapters. The measuring process as an interaction, the general instrument,
the problem stated as a theorem, and what decoherence does and does not do.

---

## Chapter 18 --- The Measuring Process as an Interaction

**Words:** 3,100--4,200. **Citations:** von Neumann, 1932. **1932 box:** yes, Section 7.
**Display:** a TikZ picture of the controlled-NOT measurement model: object qubit on top, pointer qubit below, the two basis states, or a table of the three stages of the process with the state at each.

**The chapter must do.**
- The aim: to treat the apparatus as a quantum system, so that a measurement is
  an interaction governed by the third postulate, and the statistical rule of
  Chapter~\ref{ch:11} has to emerge from it rather than be added to it.
- The model: object in $\Hil_1$ with basis $\ket n$, apparatus in $\Hil_2$ with
  pointer states $\ket{M_n}$ and a ready state $\ket{M_0}$. A unitary $U$ with
  $U(\ket n\ket{M_0})=\ket n\ket{M_n}$ for every $n$ exists provided the
  $\ket{M_n}$ are orthonormal; proved by extension from the basis.
- Linearity: $U(\sum_nc_n\ket n\ket{M_0})=\sum_nc_n\ket n\ket{M_n})$. Compute
  it. This is the pre-measurement state.
- What the condition means: a repeatable ideal measurement of an observable with
  a non-degenerate spectrum is a unitary of exactly this form, up to the pointer
  states. Prove that the pointer states must be orthogonal for a second reading
  to reproduce the first with certainty.
- The object's reduced state after the interaction: diagonal in the $\ket n$
  basis, with the diagonal entries $|c_n|^2$; proved from the partial trace. The
  apparatus's reduced state: the mixture $\sum_n|c_n|^2\ketbra{M_n}{M_n}$; proved.
- The correlation: the joint state is not a mixture; its off-diagonal terms carry
  the coherence. Say the difference in one sentence here and let
  Chapter~\ref{ch:20} make it a theorem.
- A second apparatus is needed to read the pointer: making the value of the
  pointer definite is another measurement; the regress; the pointer has its own
  basis ambiguity (it could be measured in a superposition basis), so the
  interaction has selected a basis for the object but nothing has selected a basis
  for the apparatus.
- The example computed in full: object qubit and apparatus qubit, $U$ the
  controlled-NOT with the object as control; the state $\ket+\ket0$ goes to
  $(\ket{00}+\ket{11})/\sqrt2$; the two reductions; the conditional states.
- von Neumann's two processes: process 2 is the unitary solution of the equation
  of motion; process 1 is the change that a measurement makes. He takes process 1
  as a new kind of evolution for which the theory gives no equation, and Section
  7's discussion is where the question is raised. Present this as the historical
  and mathematical point it is, without a quotation.
- The warning box: "the apparatus is macroscopic, so it is classical and the
  superposition is destroyed." The model does not use size; a macroscopic pointer
  is still described by vector in a Hilbert space, and linearity applies.

**Prove.** The interaction exists iff the pointer states are orthonormal; the
object's reduced state is diagonal; the apparatus's reduced state is the pointer
mixture; the repeatability theorem.

**Exercises (four to six).** Apply the interaction to $\ket+$ and write the joint
state. Compute the reduction of the object and the apparatus. Show that a second
controlled-NOT reproduces the pointer. Show that a non-orthogonal choice of
pointer states makes the interaction impossible (or non-unitary). Compute the
state after two interactions. Show that measuring the apparatus in a superposition
basis gives non-diagonal statistics.

**Do not.** Say the measurement "is" the unitary interaction and nothing else: the
unitary gives the correlation; Chapter~\ref{ch:20} asks what gives the outcome.

**1932 box.** Section 7, *The Measuring Process* (pages 222--237), is the first
place where an apparatus is treated as a quantum system: the interaction couples
object and apparatus, linearity produces the superposition of correlated states,
and the state of the object afterwards is read from the mixture that the apparatus
induces. Twenty-five pages in a book of 237; the whole interpretation of the
theory is compressed into them.

---

## Chapter 19 --- Instruments, Kraus Maps and Stinespring's Theorem

**Words:** 3,200--4,300. **Citations:** Stinespring, 1955; Kraus, 1971; Choi, 1975; Davies \& Lewis, 1970. **1932 box:** optional; if you use it, keep to the update rule of Section 7. **Display:** a table of three channels (dephasing, amplitude damping, measure and prepare) with Kraus operators and effect on the Bloch vector, or a TikZ picture of the dilation as a circuit with an ancilla.

**The chapter must do.**
- The question the statistics cannot answer: after a measurement, what is the
  state? The rule of Chapter~\ref{ch:11} gives probabilities of outcomes and
  nothing about post-measurement states. An instrument is the map that answers.
- Quantum operations: a linear map $\Phi$ on the trace-class operators,
  trace-preserving, and completely positive. Define positive and completely
  positive with the ancilla: $\Phi$ is completely positive if
  $\Phi\otimes\id_k$ is positive for every $k$.
- Why complete positivity rather than positivity: the transposition map on a
  qubit is positive and not completely positive; proved by taking the maximally
  entangled vector on $\C^2\otimes\C^2$ and showing that
  $(\text{transposition}\otimes\id)(\ketbra{\Phi^+}{\Phi^+})$ has a negative
  eigenvalue. State that this is why positivity of a map on one system is not
  enough: it may be a reduction of an evolution of a larger system.
- The Kraus representation: $\Phi(\rho)=\sum_i K_i\rho K_i^{*}$. Prove the
  easy direction (each such map is CPTP when $\sum_iK_i^{*}K_i=\id$); state
  Choi's theorem for the converse and give Choi's matrix criterion
  $C_\Phi=(\id\otimes\Phi)(\ketbra{\Omega}{\Omega})\ge0$ in the statement, with
  the citation. Note that the representation is not unique: $K_i$ may be replaced
  by $\sum_j u_{ji}K_j$ for a unitary $u$.
- An instrument: a family $\{K_i\}$ with $\sum_iK_i^{*}K_i=\id$; the outcome $i$
  has probability $\Tr(K_i\rho K_i^{*})$ (proved that the probabilities sum to
  one), and the post-measurement state is
  $K_i\rho K_i^{*}/p_i$. The POVM is $E_i=K_i^{*}K_i$, which is
  Chapter~\ref{ch:12} recovered as the effect.
- Two instruments with the same POVM: for a POVM $\{E_i\}$ the operators
  $K_i=\sqrt{E_i}$ give the Lüders instrument; multiplying by phases,
  $K_i=U_i\sqrt{E_i}$ with the $U_i$ chosen to leave the effect alone, gives
  another. Prove that the two have the same outcome statistics and different
  post-measurement states.
- Lüders' rule for a PVM: $K_i=P_i$; the state becomes $P_i\rho P_i/p_i$. For a
  degenerate projection this keeps the coherence within the eigenspace.
  von Neumann's original rule for a non-degenerate spectrum is the same thing
  written with one-dimensional projections; say so, and note that the difference
  only appears with degeneracy.
- Stinespring's dilation: every CPTP map of a finite-dimensional space is the
  restriction of a unitary evolution on $\Hil\otimes\mathcal{K}$ with the ancilla
  starting in a fixed pure state, followed by tracing the ancilla. Prove it by
  writing the Kraus operators out: $V\ket\psi=\sum_iK_i\ket\psi\otimes\ket i$.
  Say what it means: every quantum operation is an interaction with something
  else, which is why Chapter~\ref{ch:18}'s model is not a special case but the
  general form.
- Examples worked: amplitude damping (Kraus operators written out, the action on
  $\ket1$ and on $\rho$ computed); dephasing (the off-diagonal multiplied by a
  factor); the empty (measure and prepare) instrument.
- Sequential instruments: two instruments compose to an instrument; the joint
  probability of a sequence of outcomes is a trace; the state changes between
  measurements, which is the content of "measurement disturbs".
- Warning box: "any positive map is a physical process": transposition is the
  counterexample. Or: "the collapse rule is unique": many instruments give one
  POVM.

**Prove.** The Kraus form is CPTP; the transposition map is not completely
positive; the probabilities of an instrument sum to one; Stinespring's dilation in
finite dimension; two instruments with one POVM.

**Exercises (four to six).** Check trace preservation for given Kraus operators.
Compute the Choi matrix of a given channel and decide complete positivity.
Derive the Kraus operators of amplitude damping and compute the decay of
$\langle\sigma_z\rangle$. Show the transposition map is positive but not
completely positive. Exhibit two instruments with the same POVM and different
post-measurement states. Verify the Stinespring isometry for a given channel.

**Do not.** Say the instrument formalism solves the measurement problem. It makes
the update rule precise; the question of the single outcome is
Chapter~\ref{ch:20}.

---

## Chapter 20 --- The Measurement Problem

**Words:** 3,100--4,200. **Citations:** von Neumann, 1932; Schrödinger, 1935. **1932 box:** yes, Section 7.
**Display:** a table of the three claims (unitary dynamics, single outcomes, the
state is complete) with the three ways to drop one and who drops it, or a TikZ
picture of the two-process diagram: process 1 versus process 2.

**The chapter must do.**
- State the problem in three claims: (U) between measurements the state evolves
  by a unitary; (O) a measurement has one outcome; (C) the state is a complete
  description of the system. Show that the three cannot all be maintained as they
  stand, and that the question is which to modify and how.
- State it a second way, as the problem of the preferred basis: if the dynamics is
  unitary, the apparatus ends in a superposition, and the basis in which its state
  "is a mixture of pointers" is not chosen by the dynamics alone.
- von Neumann's two processes named: process 2 the unitary solution of the
  equation of motion, process 1 the change made by a measurement. The theory gives
  an equation for one and a rule for the other, and Section 7 is where the
  question of a single process is raised. Say clearly that von Neumann does not
  claim process 1 is derivable.
- The composite state computed (Chapter~\ref{ch:18}): after the interaction,
  $\ket{\Psi}=\sum_nc_n\ket n\ket{M_n}$. The theorem of the chapter: for at
  least two non-zero $c_n$ and orthogonal pointers, $\ketbra{\Psi}{\Psi}$ is not
  a mixture $\sum_n|c_n|^2\ketbra{n}{M_n}{n}{M_n}$; prove it by exhibiting the
  off-diagonal matrix element $c_n\bar c_m$ in the composite basis. The composite
  carries coherence that no mixture of pointer states has.
- And yet the reductions are the same: both the object and the apparatus reduce
  to the diagonal mixture, so every statistic of either subsystem is as if a
  definite outcome had occurred. This is the precise sense in which the theory
  "looks classical" from the inside of one subsystem and is not classical as a
  whole.
- The single outcome: what a measurement adds is that one of the $n$ obtains.
  Under (U) nothing in the state singles out $n$; under (O) something does. The
  problem is not a contradiction in the mathematics; it is that the mathematics
  has no term for the outcome, and the interpretation is asked to supply one.
- The cat: a superposition of two macroscopic states is a solution of the
  equation; Schrödinger's argument is that the formalism does not forbid it; the
  absurdity of the conclusion is a reason to add a principle, not a proof of
  inconsistency. Say what the cat is and is not: it is a thought experiment about
  the superposition principle, and the animal is a rhetorical device.
- Wigner's friend: the laboratory is a system; from outside, the friend plus lab
  is a superposition; from inside, the friend has a result. Model it in two qubits
  and compute the two descriptions. State the tension and leave it standing.
- What would count as a solution: an additional term in the dynamics (Chapter 30
  on spontaneous collapse), a restriction on what the state describes (hidden
  variables, Chapter 26's constraint), a reinterpretation of probability
  (Chapters 29 and 30), or a rule that selects the basis with an account of the
  outcome. Say which chapters take each up.
- The warning box: "the problem is just philosophy" is wrong (it is a statement
  about the formalism's predictive completeness); and "decoherence solves it" is
  wrong as an answer to the single outcome — hand that to Chapter~\ref{ch:21}.

**Prove.** The composite superposition is not the pointer mixture; the two
reductions are the pointer mixture; the two-process incompatibility in the worked
model; the two-qubit Wigner's friend computation.

**Exercises (four to six).** Compute the composite state and show the off-diagonal
terms. Show that the two reductions agree with the mixture but the composite does
not. Compute the reduced state of the cat superposition. Model Wigner's friend in
two qubits and compute the state from outside. Show that a nonlinear
deterministic evolution picking one term of a superposition violates the
statistics of Chapter~\ref{ch:11} for one of the two terms. Compute the
probability of a second measurement on the apparatus in a superposition basis.

**Do not.** Use the words "consciousness" or "observer" except to say that the
theory does not mention them. Do not write that the problem has been solved.

**1932 box.** Section 7 ends with the question rather than the answer: the
unitary interaction of object and apparatus produces the superposition, the state
of the object is read off as a mixture, and the theory has no term for which
element of the superposition is realised. Von Neumann states the assumption; he
does not derive it.

---

## Chapter 21 --- Decoherence

**Words:** 3,400--4,600. **Citations:** Zeh, 1970; Joos \& Zeh, 1985; Zurek, 1981; Zurek, 1991; Zurek, 2003; Schlosshauer, 2005; Tegmark, 2000; Lindblad, 1976; Gorini, Kossakowski \& Sudarshan, 1976. **1932 box:** yes, Section 7.
**Display:** a TikZ graph of the decay of the off-diagonal element from the chapter's own model (labels computed in the text), or a table of the model's parameters and the resulting coherence times that the chapter computes.

**The chapter must do.**
- The physical fact the model of Chapter~\ref{ch:18} omits: a real apparatus and a
  real object are never isolated. The environment is a third system with many
  degrees of freedom, and it couples to the object.
- The model, a collision model computed exactly: an object qubit in the basis
  $\{\ket0,\ket1\}$, an environment of $N$ qubits each in a state
  $\ket e=\sqrt{1-\epsilon}\ket0+\sqrt{\epsilon}\ket1$ (or any fixed state
  with $\braket{e_0}{e_1}=\cos\theta$), and an interaction
  $U=\sum_{n=0,1}\ketbra n n\otimes U_n$ that rotates the environment conditioned
  on the object's value. One collision multiplies the off-diagonal element by
  $\braket{e_0}{e_1}$, the diagonal is untouched; after $N$ collisions the
  off-diagonal is multiplied by $\braket{e_0}{e_1}^N$; proved. Hence the
  coherence decays exponentially, $\rho_{01}(N)=\rho_{01}(0)c^{N}$ with
  $c=\abs{\braket{e_0}{e_1}}<1$, and for $N\gg1/|\log c|$ the reduced state of
  the object is diagonal for all practical purposes.
- Compute a numerical example in the text: with $c=0.9$, $N=100$ gives
  $9\times10^{-5}$; with $c=0.999$, $N=10^4$ gives $e^{-10}$. Do not import
  numbers from the literature into a table without deriving them.
- The pointer basis: the interaction singles out the basis in which the coupling
  is diagonal. If the interaction is $\sum_nS_n\otimes E_n$ and the system part
  commutes with the observable $A$, then $A$ is stable: the environment learns
  nothing and the phase is not disturbed. This is einselection, stated as the
  principle that the stable states are those that commute with the interaction.
  State it and give the short argument for the commuting case.
- The reduced state becomes diagonal in the pointer basis; the subsystem
  statistics are those of a mixture; the diagonal entries are the Born
  probabilities of Chapter~\ref{ch:11}; so a macroscopic variable behaves like a
  classical random variable.
- The master equation: the Lindblad form stated
  $\dot\rho=-\ii[H,\rho]+\sum_k\gamma_k(L_k\rho L_k^{*}-\tfrac12\{L_k^{*}L_k,\rho\})$,
  with the dephasing case worked through to give the off-diagonal decay
  $\rho_{01}(t)=\rho_{01}(0)\ee^{-\gamma t}$. Say that complete positivity forces
  the form, and cite Lindblad, 1976 and Gorini, Kossakowski \& Sudarshan, 1976, both
  of which are in your citation list.
- What decoherence explains: why interference is not seen for macroscopic
  superpositions; why the pointer basis is stable; why the classical world has a
  robust preferred basis; why the classical appearance is generic. Each of these
  is a statement about the *reduced* state.
- What it does not explain, stated as carefully as the book can: the reduced state
  is a mixture and a mixture is not a selection of one term; decoherence gives the
  right probabilities for pointer variables and no account of which value is
  realised; it does not derive the Born rule (Chapter~\ref{ch:15} does that from
  additivity); it depends on a choice of division between system and environment,
  approximate and model-dependent; and it needs the environment to start in a
  product state, which is an assumption. Cite the review of Schlosshauer for the
  form of this verdict and give it as the book's own judgement.
- Tegmark's calculation: on a given model the decoherence rate is far faster than
  neural timescales; report it as a specific computed result with its assumptions
  and cite it. Do not turn it into a statement about the mind.
- von Neumann's Section 7 already had the structure: the apparatus induces a
  mixture on the object. Decoherence adds a second and larger apparatus, which is
  the environment, and shows that the induced mixture is in a preferred basis and
  is overwhelmingly fast.
- The warning box: "the environment is an observer, so decoherence is
  collapse." It is not: the environment is quantum, the total state is still a
  superposition, and what decays is coherence, not the number of terms.

**Prove.** The single-collision factor and the $N$-collision decay; the diagonal
is unaffected; the stability of observables commuting with the interaction; the
dephasing solution of the master equation.

**Exercises (four to six).** Compute the reduction after one collision with a
given $\epsilon$. Compute the off-diagonal after $N$ collisions for given
parameters. Find the pointer basis for a given interaction Hamiltonian. Solve the
dephasing master equation and give $\rho_{01}(t)$. Estimate the number of
collisions needed to suppress coherence by a factor of $10^{3}$ for a given $c$.
Show that the diagonal is unchanged by a pure dephasing interaction.

**Do not.** Say decoherence solves the measurement problem. Do not confuse the
environment with an observer. Do not quote a number from a paper without the
paper's own assumptions.
