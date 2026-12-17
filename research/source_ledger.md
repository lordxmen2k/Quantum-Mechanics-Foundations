# Source ledger

One row per source cited in the book. The master file is
research/sources.tsv; this file and the printed Sources chapter at
the back of the book are generated from it by build/gen_sources.py,
so they cannot disagree.

Every row was checked against Crossref (https://api.crossref.org/works/<doi>)
before it was entered: the title, the first authors, the year, the
container, the volume and the pages were read from the resolver's own
record rather than from a citation in another paper. Identifiers that
resolved to a different work are recorded in research/corrections.md.

| # | Source | Identifier | What it supports |
|---|---|---|---|
| 1 | Heisenberg (1925). *Über quantentheoretische Umdeutung kinematischer und mechanischer Beziehungen*. Zeitschrift für Physik 33, 879-893. | doi:10.1007/BF01328377 | Matrix mechanics; the first formulation. |
| 2 | Born (1926). *Zur Quantenmechanik der Stoßvorgänge*. Zeitschrift für Physik 37, 863-867. | doi:10.1007/BF01397477 | The statistical reading of the wave function. |
| 3 | Schrödinger (1926). *Quantisierung als Eigenwertproblem*. Annalen der Physik 384, 361-376. | doi:10.1002/andp.19263840404 | Wave mechanics as an eigenvalue problem. |
| 4 | Heisenberg (1927). *Über den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik*. Zeitschrift für Physik 43, 172-198. | doi:10.1007/BF01397280 | The uncertainty paper. |
| 5 | Robertson (1929). *The Uncertainty Principle*. Physical Review 34, 163-164. | doi:10.1103/PhysRev.34.163 | The general inequality for two observables. |
| 6 | Stone (1932). *On One-Parameter Unitary Groups in Hilbert Space*. Annals of Mathematics 33, 643-648. | doi:10.2307/1968538 | Unitary groups and their generators. |
| 7 | von Neumann (1932). *Mathematische Grundlagen der Quantenmechanik*. Springer, Berlin , . | doi:10.1007/978-3-642-61409-5 | The 1932 text. The DOI is the Springer reprint of 1996, which reproduces it. |
| 8 | Einstein, Podolsky & Rosen (1935). *Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?*. Physical Review 47, 777-780. | doi:10.1103/PhysRev.47.777 | The argument from correlations. |
| 9 | Schrödinger (1935). *Die gegenwärtige Situation in der Quantenmechanik*. Die Naturwissenschaften 23, 807-812. | doi:10.1007/BF01491891 | Entanglement and the cat. |
| 10 | Birkhoff & von Neumann (1936). *The Logic of Quantum Mechanics*. Annals of Mathematics 37, 823-843. | doi:10.2307/1968621 | The lattice of projections as a logic. |
| 11 | Shannon (1948). *A Mathematical Theory of Communication*. Bell System Technical Journal 27, 379-423. | doi:10.1002/j.1538-7305.1948.tb01338.x | The classical measure of information. |
| 12 | Bohm (1952). *A Suggested Interpretation of the Quantum Theory in Terms of Hidden Variables. I*. Physical Review 85, 166-179. | doi:10.1103/PhysRev.85.166 | A nonlocal hidden-variable theory. |
| 13 | Stinespring (1955). *Positive functions on C*-algebras*. Proceedings of the American Mathematical Society 6, 211-216. | doi:10.1090/S0002-9939-1955-0069403-4 | Dilation of completely positive maps. |
| 14 | Everett (1957). *Relative State Formulation of Quantum Mechanics*. Reviews of Modern Physics 29, 454-462. | doi:10.1103/RevModPhys.29.454 | The universal wave function. |
| 15 | Gleason (1957). *Measures on the Closed Subspaces of a Hilbert Space*. Indiana University Mathematics Journal 6, 885-893. | doi:10.1512/iumj.1957.6.56050 | Measures on projections are tracial. |
| 16 | Bell (1964). *On the Einstein Podolsky Rosen paradox*. Physics Physique Fizika 1, 195-200. | doi:10.1103/PhysicsPhysiqueFizika.1.195 | The inequality. |
| 17 | Bell (1966). *On the Problem of Hidden Variables in Quantum Mechanics*. Reviews of Modern Physics 38, 447-452. | doi:10.1103/RevModPhys.38.447 | Contextuality and the no-go argument. |
| 18 | Kochen & Specker (1967). *The Problem of Hidden Variables in Quantum Mechanics*. Journal of Mathematics and Mechanics 17, 59-87. | doi:10.1512/iumj.1968.17.17004 | Valuations on projections fail in dimension three. |
| 19 | Clauser, Horne, Shimony & Holt (1969). *Proposed Experiment to Test Local Hidden-Variable Theories*. Physical Review Letters 23, 880-884. | doi:10.1103/PhysRevLett.23.880 | The testable inequality. |
| 20 | Davies & Lewis (1970). *An operational approach to quantum probability*. Communications in Mathematical Physics 17, 239-260. | doi:10.1007/BF01647093 | Effects and instruments. |
| 21 | Zeh (1970). *On the interpretation of measurement in quantum theory*. Foundations of Physics 1, 69-76. | doi:10.1007/BF00708656 | The environment as the trace over which states decohere. |
| 22 | Kraus (1971). *General state changes in quantum theory*. Annals of Physics 64, 311-335. | doi:10.1016/0003-4916(71)90108-4 | Operations and their representation. |
| 23 | Freedman & Clauser (1972). *Experimental Test of Local Hidden-Variable Theories*. Physical Review Letters 28, 938-941. | doi:10.1103/PhysRevLett.28.938 | The first experiment. |
| 24 | Clauser & Horne (1974). *Experimental consequences of objective local theories*. Physical Review D 10, 526-535. | doi:10.1103/PhysRevD.10.526 | The assumptions made precise. |
| 25 | Choi (1975). *Completely positive linear maps on complex matrices*. Linear Algebra and its Applications 10, 285-290. | doi:10.1016/0024-3795(75)90075-0 | The matrix criterion for complete positivity. |
| 26 | Gorini, Kossakowski & Sudarshan (1976). *Completely positive dynamical semigroups of N-level systems*. Journal of Mathematical Physics 17, 821-825. | doi:10.1063/1.522979 | The same generator, finite dimension. |
| 27 | Lindblad (1976). *On the generators of quantum dynamical semigroups*. Communications in Mathematical Physics 48, 119-130. | doi:10.1007/BF01608499 | The Markovian generator. |
| 28 | Cirel'son (1980). *Quantum generalizations of Bell's inequality*. Letters in Mathematical Physics 4, 93-100. | doi:10.1007/BF00417500 | The quantum bound, 2 square root of 2. |
| 29 | Zurek (1981). *Pointer basis of quantum apparatus: Into what mixture does the wave packet collapse?*. Physical Review D 24, 1516-1525. | doi:10.1103/PhysRevD.24.1516 | The pointer basis. |
| 30 | Aspect, Grangier & Roger (1982). *Experimental Realization of Einstein-Podolsky-Rosen-Bohm Gedankenexperiment: A New Violation of Bell's Inequalities*. Physical Review Letters 49, 91-94. | doi:10.1103/PhysRevLett.49.91 | The time-varying analyser experiment. |
| 31 | Dieks (1982). *Communication by EPR devices*. Physics Letters A 92, 271-272. | doi:10.1016/0375-9601(82)90084-6 | The same theorem, independently. |
| 32 | Wootters & Zurek (1982). *A single quantum cannot be cloned*. Nature 299, 802-803. | doi:10.1038/299802a0 | The no-cloning theorem. |
| 33 | Griffiths (1984). *Consistent histories and the interpretation of quantum mechanics*. Journal of Statistical Physics 36, 219-272. | doi:10.1007/BF01015734 | Probabilities of histories. |
| 34 | Joos & Zeh (1985). *The emergence of classical properties through interaction with the environment*. Zeitschrift für Physik B 59, 223-243. | doi:10.1007/BF01725541 | A model of the environment. |
| 35 | Ghirardi, Rimini & Weber (1986). *Unified dynamics for microscopic and macroscopic systems*. Physical Review D 34, 470-491. | doi:10.1103/PhysRevD.34.470 | Spontaneous localisation. |
| 36 | Mermin (1990). *Simple unified form for the major no-hidden-variables theorems*. Physical Review Letters 65, 3373-3376. | doi:10.1103/PhysRevLett.65.3373 | The three-by-three square. |
| 37 | Peres (1990). *Incompatible results of quantum measurements*. Physics Letters A 151, 107-108. | doi:10.1016/0375-9601(90)90172-K | The same square, independently. |
| 38 | Zurek (1991). *Decoherence and the Transition from Quantum to Classical*. Physics Today 44, 36-44. | doi:10.1063/1.881293 | The review for physicists. |
| 39 | Hardy (1992). *Quantum mechanics, local realistic theories, and Lorentz-invariant realistic theories*. Physical Review Letters 68, 2981-2984. | doi:10.1103/PhysRevLett.68.2981 | A contradiction without inequalities. |
| 40 | Mermin (1993). *Hidden variables and the two theorems of John Bell*. Reviews of Modern Physics 65, 803-815. | doi:10.1103/RevModPhys.65.803 | Bell and Kochen-Specker in one frame. |
| 41 | Shor (1995). *Scheme for reducing decoherence in quantum computer memory*. Physical Review A 52, R2493-R2496. | doi:10.1103/PhysRevA.52.R2493 | The first quantum error-correcting code. |
| 42 | Bužek & Hillery (1996). *Quantum copying: Beyond the no-cloning theorem*. Physical Review A 54, 1844-1852. | doi:10.1103/PhysRevA.54.1844 | The best universal cloning is approximate, with fidelity 5/6. |
| 43 | Knill & Laflamme (1997). *Theory of quantum error-correcting codes*. Physical Review A 55, 900-911. | doi:10.1103/PhysRevA.55.900 | The conditions a code must meet. |
| 44 | Coffman, Kundu & Wootters (2000). *Distributed entanglement*. Physical Review A 61, 052306. | doi:10.1103/PhysRevA.61.052306 | Monogamy of entanglement. |
| 45 | Pati & Braunstein (2000). *Impossibility of deleting an unknown quantum state*. Nature 404, 164-165. | doi:10.1038/404130b0 | No deletion. |
| 46 | Tegmark (2000). *Importance of quantum decoherence in brain processes*. Physical Review E 61, 4194-4206. | doi:10.1103/PhysRevE.61.4194 | Decoherence times, computed. |
| 47 | Busch (2003). *Quantum States and Generalized Observables: A Simple Proof of Gleason's Theorem*. Physical Review Letters 91, 120403. | doi:10.1103/PhysRevLett.91.120403 | Gleason's theorem for effects. |
| 48 | Zurek (2003). *Decoherence, einselection, and the quantum origins of the classical*. Reviews of Modern Physics 75, 715-775. | doi:10.1103/RevModPhys.75.715 | Einselection set out. |
| 49 | Schlosshauer (2005). *Decoherence, the measurement problem, and interpretations of quantum mechanics*. Reviews of Modern Physics 76, 1267-1305. | doi:10.1103/RevModPhys.76.1267 | What decoherence does and does not solve. |
| 50 | Spekkens (2005). *Contextuality for preparations, transformations, and unsharp measurements*. Physical Review A 71, 052108. | doi:10.1103/PhysRevA.71.052108 | A general definition of noncontextuality. |
| 51 | Klyachko, Can, Binicioğlu et al. (2008). *Simple Test for Hidden Variables in Spin-1 Systems*. Physical Review Letters 101, 020403. | doi:10.1103/PhysRevLett.101.020403 | The five-ray inequality. |
| 52 | Kirchmair, Zähringer, Gerritsma et al. (2009). *State-independent experimental test of quantum contextuality*. Nature 460, 494-497. | doi:10.1038/nature08172 | The square tested in an ion trap. |
| 53 | Pawłowski, Paterek, Kaszlikowski et al. (2009). *Information causality as a physical principle*. Nature 461, 1101-1104. | doi:10.1038/nature08400 | A principle weaker than quantum theory. |
| 54 | Colbeck & Renner (2012). *Is a System's Wave Function in One-to-One Correspondence with Its Elements of Reality?*. Physical Review Letters 108, 150402. | doi:10.1103/PhysRevLett.108.150402 | The independent answer. |
| 55 | Pusey, Barrett & Rudolph (2012). *On the reality of the quantum state*. Nature Physics 8, 475-478. | doi:10.1038/nphys2309 | The state cannot be a probability distribution over reality. |
| 56 | Bennett & Brassard (2014). *Quantum cryptography: Public key distribution and coin tossing*. Theoretical Computer Science 560, 7-11. | doi:10.1016/j.tcs.2014.05.025 | The 1984 protocol, in print. |
| 57 | Fuchs, Mermin & Schack (2014). *An introduction to QBism with an application to the locality of quantum mechanics*. American Journal of Physics 82, 749-754. | doi:10.1119/1.4874855 | Probability as personal. |
| 58 | Giustina, Versteegh, Wengerowsky et al. (2015). *Significant-Loophole-Free Test of Bell's Theorem with Entangled Photons*. Physical Review Letters 115, 250401. | doi:10.1103/PhysRevLett.115.250401 | A photon test that closes both loopholes. |
| 59 | Hensen, Bernien, Dréau et al. (2015). *Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres*. Nature 526, 682-686. | doi:10.1038/nature15759 | The first loophole-free violation. |
| 60 | Shalm, Meyer-Scott, Christensen et al. (2015). *Strong Loophole-Free Test of Local Realism*. Physical Review Letters 115, 250402. | doi:10.1103/PhysRevLett.115.250402 | A second photon test. |
| 61 | Rosenfeld, Burchardt, Garthoff et al. (2017). *Event-Ready Bell Test Using Entangled Atoms Simultaneously Closing Detection and Locality Loopholes*. Physical Review Letters 119, 010402. | doi:10.1103/PhysRevLett.119.010402 | An atomic test, event-ready. |
| 62 | Frauchiger & Renner (2018). *Quantum theory cannot consistently describe the use of itself*. Nature Communications 9, 4289. | doi:10.1038/s41467-018-05739-8 | Agents reasoning about agents. |
| 63 | von Neumann (2018). *Mathematical Foundations of Quantum Mechanics*. Princeton University Press , . | doi:10.23943/princeton/9780691178561.001.0001 | Beyer's English translation, reissued with a new introduction by N. A. Wheeler. |

63 sources.
