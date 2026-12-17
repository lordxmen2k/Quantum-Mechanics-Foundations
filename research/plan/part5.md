# Part V --- Entropy, Information and the Limits of Copying

Four chapters. Entropy, channels, what cannot be copied, and how what cannot be
copied can still be protected.

---

## Chapter 22 --- Quantum Entropy

**Words:** 3,000--4,100. **Citations:** Shannon, 1948. **1932 box:** yes, Section 4.
**Display:** a TikZ graph of $S(p)=-p\log_2p-(1-p)\log_2(1-p)$ against $p$, or a table of the entropy of four states.

**The chapter must do.**
- Shannon's entropy of a probability distribution on $n$ outcomes,
  $H(p)=-\sum_ip_i\log_2p_i$ bits. Its properties: non-negative; at most
  $\log_2n$ with equality exactly at the uniform distribution, proved; the
  continuity; the additivity for independent trials, stated.
- Joint, conditional and mutual information for two random variables, defined;
  the chain rule $H(X,Y)=H(X)+H(Y|X)$, proved; $I(X:Y)=H(X)+H(Y)-H(X,Y)\ge0$.
- The von Neumann entropy of a state,
  $S(\rho)=-\Tr(\rho\log_2\rho)=-\sum_i\lambda_i\log_2\lambda_i$ over the
  eigenvalues; prove that the trace form and the eigenvalue form agree.
- Its properties, proved where the proof is short: $S\ge0$ with equality exactly
  for pure states; $S\le\log_2d$ with equality exactly for $\id/d$; invariance
  under unitaries; $S$ is the Shannon entropy of the eigenvalues and **not** of an
  ensemble: compute $S(\tfrac12\id)=\log_22=1$ bit from the ensemble
  $\{\ket0,\ket1\}$ and again from $\{\ket+,\ket-\}$, and show that a
  preparation in two non-orthogonal states with weights one half has $S=1$ bit
  although the Shannon entropy of its weights is also one bit --- pick the
  example so that the two numbers differ, to make the distinction sharp.
- Concavity: $S(t\rho+(1-t)\sigma)\ge tS(\rho)+(1-t)S(\sigma)$, proved for
  commuting $\rho$ and $\sigma$ (the classical case) and stated in general.
- Relative entropy $S(\rho\|\sigma)=\Tr\rho(\log\rho-\log\sigma)$; its
  non-negativity (Klein's inequality), proved when $\rho$ and $\sigma$ commute and
  stated in general; the interpretation: the distinguishability that the channel of
  Chapter~\ref{ch:23} cannot restore.
- Subadditivity $S(AB)\le S(A)+S(B)$, stated (its proof is strong
  subadditivity, which is a theorem of Lieb and Robinson and beyond this book);
  mutual information $I(A:B)=S(A)+S(B)-S(AB)\ge0$; the Bell pair computed:
  $S(A)=S(B)=1$, $S(AB)=0$, $I=2$ bits; the conditional entropy
  $S(A|B)=S(AB)-S(B)=-1$ bit, with the warning that a negative conditional
  entropy is a genuinely quantum statement and not an error.
- The maximum-entropy principle: among states with given expectations of a set
  of observables, the one of largest entropy is the Gibbs state
  $\ee^{-\sum_k\beta_kA_k}/Z$; proved for one constraint, stated for several.
  Say that this is where thermodynamics meets the formalism and that the book does
  not develop it.
- The entropy of a channel's output is never less than the input's when the
  channel is unital; forward to Chapter~\ref{ch:23}. (A sentence.)
- Warning box: $S(\rho)$ is a property of the state and not of the system: a pure
  entangled pair has $S(AB)=0$ and $S(A)=1$.

**Prove.** $H\le\log_2n$; the trace form of $S$; $S=0$ iff pure; $S\le\log_2d$;
concavity in the commuting case; the chain rule; Klein's inequality for commuting
states; the Bell pair numbers.

**Exercises (four to six).** $H(\tfrac12,\tfrac12)=1$ bit and $H(p)$ at
$p=\tfrac14$. $S$ of a qubit with eigenvalues $\lambda,1-\lambda$. Show
$S=0$ iff $\rho$ is pure. Compute $S$ of $\id/2$ and of $\id/4$. The mutual
information of a Bell pair. A negative conditional entropy.

**Do not.** Write $\log$ without saying which base the numbers use. Do not say
entropy measures "disorder" as if that were a definition.

**1932 box.** Section 4's statistical operator is the object whose entropy carries
von Neumann's name; the formula and the trace appear in the same period, in the
same notation, and the definition of this chapter is his.

---

## Chapter 23 --- Channels

**Words:** 3,000--4,100. **Citations:** Davies \& Lewis, 1970; Pawłowski et al., 2009. **1932 box:** no.
**Display:** a table of three channels (dephasing, depolarising, amplitude damping) with the image of the Bloch ball, or a TikZ picture of a contracting Bloch ball.

**The chapter must do.**
- Channels as the trace-preserving completely positive maps of
  Chapter~\ref{ch:19}, now read as communication: a channel takes a state to a
  state and cannot increase what can be learned from it.
- The data processing inequality: for a channel $\Phi$ and states
  $\rho,\sigma$, $S(\Phi(\rho)\|\Phi(\sigma))\le S(\rho\|\sigma)$; state
  it, give the proof through Stinespring's dilation and strong subadditivity, and
  say which part is beyond this book. The consequence: a channel never makes two
  states more distinguishable, and never increases the mutual information with a
  reference system.
- The trace distance $D(\rho,\sigma)=\tfrac12\Tr\abs{\rho-\sigma}$;
  its contraction under channels, stated; the optimal guessing probability of two
  states $\tfrac12(1+D)$, stated, and computed for two pure states with overlap
  $s$: $\tfrac12(1+\sqrt{1-s^2})$, proved.
- Examples, each computed: dephasing (Bloch ball shrinks along two axes,
  $r_{1,2}\mapsto(1-\gamma)r_{1,2}$); depolarising
  $\rho\mapsto(1-p)\rho+p\id/2$ (Bloch ball scaled by $1-p$); amplitude
  damping (the ball moves to the north pole, $r_3\mapsto(1-\gamma)r_3$ on the
  axis). Write the Kraus operators and verify the action on the Bloch coordinates.
- No-broadcasting: a channel cannot produce, from one system, a second system with
  the same state unless the state is classical (its density operators commute);
  proved for pure states from no-cloning (Chapter~\ref{ch:24}), stated in the
  general form.
- The Holevo quantity $\chi=S(\sum_ip_i\rho_i)-\sum_ip_iS(\rho_i)$; the Holevo bound says that
  $\chi$ limits the classical information that can be extracted from a quantum
  channel's outputs. Computed twice: for two orthogonal states with weights one
  half, $\chi=1$ bit; for two non-orthogonal states, $\chi<1$, with the value
  computed at a given overlap. State the Holevo--Schumacher--Westmoreland theorem
  that the capacity of a channel for classical messages is the regularised
  $\chi$; no proof, and say so.
- The quantum capacity: state the theorem of Lloyd, Shor and Devetak that the
  capacity is the regularised coherent information, and the one case we can check:
  a pure-loss channel below a threshold has zero capacity (stated, with the reason
  in one sentence). No proof.
- Information causality: Pawłowski et al.'s principle --- the information gained
  by a receiver about a set of bits cannot exceed the classical communication
  sent --- is satisfied by quantum theory and violated by models with
  correlations beyond Tsirelson's bound; say it is one of the operational
  principles that aim to derive the formalism, that none of them has yet done so
  completely, and cite the paper. This is the one place in the book that points
  at the reconstruction programme; be modest about its status.
- Warning box: "a qubit carries one bit." A qubit can carry one bit of classical
  information only after a measurement that selects a basis; without a shared
  basis, the Holevo bound and the no-cloning theorem limit what can be read. Or:
  "a classical channel can transmit a quantum state", refuted by Chapter 24.

**Prove.** Trace distance of two pure states and the optimal guessing probability;
the contraction factors for the two channels on the Bloch vector; Holevo for the
orthogonal case.

**Exercises (four to six).** Depolarising channel on a given Bloch vector. Trace
distance between two given states. Holevo quantity for two orthogonal states.
No-broadcasting for pure states. Optimal discrimination of $\ket0$ and $\ket+$.
Check the action of amplitude damping on $\ket1$.

**Do not.** Claim the Holevo bound is the capacity (it is the bound; the theorem
is about the regularised quantity). Do not write that a quantum channel can send
information faster than light.

---

## Chapter 24 --- No-Cloning

**Words:** 2,900--4,000. **Citations:** Wootters \& Zurek, 1982; Dieks, 1982; Pati \& Braunstein, 2000; Bennett \& Brassard, 2014. **1932 box:** no.
**Display:** a table of what can and cannot be done with an unknown state (copy, delete, broadcast, swap, measure once), or a TikZ picture of a would-be copier with the no-go crossed out.

**The chapter must do.**
- The theorem, stated for a unitary interaction with an ancilla: there is no
  unitary $U$ on $\Hil\otimes\Hil$ and no ancilla state $\ket a$ with
  $U(\ket\psi\ket a)=\ket\psi\ket\psi$ for every state $\psi$. Proof by
  inner products: the left side preserves $\braket{\phi}{\psi}$, the right side
  gives $\braket{\phi}{\psi}^2$, so the overlap is $0$ or $1$ for all pairs;
  take two non-orthogonal states and the contradiction is explicit. Give the
  linearity proof as a second reading of the same fact.
- What the theorem allows: cloning of a fixed orthonormal basis is a controlled
  unitary and is allowed; copying a state you already know is a classical
  operation; swapping two systems is allowed. Write the explicit circuit for the
  basis copy and check it.
- No-deleting (Pati and Braunstein): there is no unitary with
  $U(\ket\psi\ket\psi)=\ket\psi\ket a$ for every $\psi$; proved by the same
  inner-product argument. Note what deletion would mean for the arrow of time in
  the theory, in one sentence.
- No-broadcasting: any process producing a joint state of two systems with both
  marginals equal to the input state must copy pure states and is therefore
  forbidden; proved for pure states, stated in general.
- The physical consequence: a state cannot be backed up. Consequence for
  measurement: the only way to learn an unknown state is to have many copies
  prepared independently, which is why tomography is a statistical procedure.
- Quantum key distribution: the Bennett--Brassard 1984 protocol described in its
  mathematical content: Alice sends states from one of two bases, Bob measures in
  a randomly chosen basis, they compare a subset publicly; an eavesdropper who
  intercepts must choose a basis and, having no copy of the state, disturbs the
  statistics in a fraction of cases. Compute that fraction for the intercept-resend
  attack (with the two bases chosen at random, the probability that the
  eavesdropper guesses the basis is one half and the resulting error rate is one
  quarter). Say that this is the mechanism and that a security proof is another
  matter. Cite the 2014 journal version of the 1984 paper.
- Teleportation and the reconciliation: the equations of teleportation in three
  lines (a Bell pair, a measurement in the Bell basis, two classical bits, a
  corrected state at the receiver); the original is destroyed in the process, so
  no-cloning is respected; the classical channel is what keeps the scheme from
  being a signalling device. State this clearly, because it is the point where
  readers usually think the theorems contradict each other.
- Approximate cloning: the best universal cloning fidelity is $5/6$ for two
  outputs from one qubit input; state it as a result of the literature with the
  citation, and do not prove it. [The source in the ledger is Bu\v{z}ek \& Hillery, 1996.]
- Warning box: "no-cloning forbids copying a known state." It forbids copying an
  unknown state of a single system; the basis states are copied by a controlled
  unitary, and a state that has been measured is no longer unknown.

**Prove.** No-cloning by inner products; the basis-copy circuit exists; no-deleting;
no-broadcasting for pure states; the intercept-resend error rate.

**Exercises (four to six).** Prove no-cloning with the inner-product argument for
two states. Write the controlled-NOT that copies $\ket0,\ket1$ and check it on
$\ket+$. Prove no-deleting. Show that a broadcasting map would clone pure states.
Check the intercept-resend error rate. Write the teleportation circuit and check
the correction step.

**Do not.** Say no-cloning makes quantum computing impossible, or that it is a
statement about the impossibility of copying files.

---

## Chapter 25 --- Errors, Codes and the Repair of Information

**Words:** 2,900--4,000. **Citations:** Shor, 1995; Knill \& Laflamme, 1997; Lindblad, 1976; Gorini, Kossakowski \& Sudarshan, 1976. **1932 box:** no.
**Display:** a table of the three-qubit code with its error states and syndromes, or a TikZ picture of the Shor code as a two-level concatenation.

**The chapter must do.**
- Noise as a channel: the Lindblad generator
  $\dot\rho=-\ii[H,\rho]+\sum_k\gamma_k(L_k\rho L_k^{*}-\tfrac12\{L_k^{*}L_k,\rho\})$
  repeated from Chapter~\ref{ch:21} and now read as the general Markovian noise;
  the thesis of the chapter: noise is a channel, and a channel can sometimes be
  inverted on a subspace.
- On a qubit, any single-qubit error is a combination of $\id$, $\sigma_x$,
  $\sigma_y$, $\sigma_z$; so a code only has to handle four errors per qubit.
  This is the reason quantum codes can exist at all: the error is a linear map,
  and linearity lets us correct a basis of errors.
- Why repetition is not available: no-cloning forbids making copies of an unknown
  state; the way out is to encode into an entangled subspace of several systems
  rather than to copy.
- The three-qubit bit-flip code: $\ket{0_L}=\ket{000}$,
  $\ket{1_L}=\ket{111}$; the code space; the four error spaces $\sigma_x$ on
  each qubit and no error, proved pairwise orthogonal; the syndrome measurement of
  $Z_1Z_2$ and $Z_2Z_3$ (neither disturbs the encoded state and both reveal which
  qubit flipped); the correction; proved in full.
- The phase-flip code: the same construction in the $\ket\pm$ basis; corrects
  $\sigma_z$ on one qubit.
- Shor's nine-qubit code: the two-level construction, the phase-flip code applied
  to each of the three qubits of a bit-flip code; the logical states written out
  in full; verify that it corrects $\sigma_x$, $\sigma_z$ on any one of the nine
  qubits, and hence any single-qubit error. Say in one sentence that smaller codes exist; do not state the minimum size and
  do not give a number for it.
- The Knill--Laflamme conditions: an error set $\{E_a\}$ is correctable on a
  code with projector $P$ if and only if
  $PE_a^{*}E_bP=c_{ab}P$ for all $a,b$; state the theorem; verify it for the
  three-qubit code; say what it means: the code cannot tell the errors apart from
  the outside, so the error acts on the logical state as a scalar multiple of the
  identity.
- The threshold theorem: stated: for a noise model with error rate below a fixed
  threshold, fault-tolerant coding makes the logical error rate arbitrarily
  small, at a cost that is polylogarithmic in the number of gates. No proof; say
  that the theorem is what makes the subject a theory of engineering and that this
  book does not develop it.
- What this means for the foundations: a quantum state can be protected, and
  quantum information behaves like information; the fact does not bear on the
  measurement problem; and it is the sharpest answer to the intuition that
  quantum states are too fragile to be an object of a mathematical theory.
- Warning box: "quantum error correction works by copying the state." It does not:
  it hides the state in a subspace whose structure makes every single-qubit error
  act as one of four orthogonal operations, which can then be identified.

**Prove.** The error spaces of the three-qubit code are orthogonal; the syndrome
operators reveal the error without disturbing the code space; the three-qubit code
corrects any single bit flip; the Knill--Laflamme conditions hold for this code;
the phase-flip code corrects any single phase flip.

**Exercises (four to six).** Verify that $\sigma_x$ on the first qubit takes
$\ket{0_L}$ to a state orthogonal to the code space. Compute the syndrome for a
given error. Verify the Knill--Laflamme conditions for the three-qubit code. Check
that $Z_1Z_2$ commutes with the code space. Write the logical $X$ and $Z$ for the
Shor code. Show that a phase flip on one qubit of the Shor code is corrected by
the outer code.

**Do not.** Say error correction makes quantum states classical, or that it solves
the measurement problem. Do not give numbers for the threshold without the source.
