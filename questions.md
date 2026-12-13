# Probing Questions on the Foundations of Quantum Information

The aim is to question every assumption, definition, and convention, mathematical or physical. For each one, ask: *Is it necessary? Is it sufficient? What breaks if we drop or change it? Is it a fact about nature or a choice of description?*

Nested items are follow-up questions to their parent.

---

## 1. Scalars: why the complex numbers?

- Why are amplitudes complex numbers and not real numbers, quaternions, or elements of some other field or ring?
  - What exactly goes wrong in real-amplitude quantum theory? Is the failure in local tomography, in how composite systems behave, or in the experimental predictions?
    - Can a real-vector-space theory reproduce every single-system prediction? If so, what does the complex structure actually buy us?
    - How should we read the recent experiments said to rule out real quantum theory? What assumptions (for example independent sources, or the tensor-product rule) do they depend on?
  - What does quaternionic quantum mechanics look like, and why does it run into trouble with tensor products?
  - Could amplitudes live in a finite field, or in the $p$-adic numbers? What survives (superposition, interference) and what disappears (ordering, positivity)?
- Is the *order* structure of $\mathbb{R}$ (used for probabilities) logically separate from the *field* structure of $\mathbb{C}$ (used for amplitudes)?
  - Where exactly does completeness (Cauchy sequences converge) enter? Is it physically testable, or a mathematical convenience?

## 2. Vector spaces and Hilbert spaces

- Why is the state space a *vector space* at all? What physical principle requires linear superposition?
  - Is linearity of quantum mechanics exact or approximate? What would nonlinear modifications (Weinberg, Gisin) imply for signalling and causality?
  - Is the superposition principle a fact about states, or about how we describe our ignorance?
- Why a *Hilbert* space and not a Banach space, a module, or an ordered vector space?
  - Which physical predictions use completeness? In finite dimensions it holds automatically. Does anything in quantum *information* really need infinite dimensions?
  - Is separability (a countable basis) a physical assumption? What about quantum field theory, where non-separable spaces turn up?
- Why do physical states correspond to *rays* (projective space) and not vectors?
  - Is global phase truly unobservable, or only unobservable inside a closed system?
  - What structure does projective Hilbert space have in its own right: Fubini–Study metric, symplectic form, Kähler geometry? Could we start from that geometry instead?
- What role does dimension play?
  - Is the dimension of a system a physical observable? Can it be certified device-independently?
  - Is there an operational meaning to "a qubit" apart from a 2-dimensional Hilbert space?

## 3. Inner product, norm, and distance

- **Characterize inner product, norm, and distance.** What is the minimal structure needed for each, and how do they relate?
  - When does a norm come from an inner product (parallelogram law, Jordan–von Neumann)? Why should a physical norm satisfy the parallelogram law?
  - Can a metric always be obtained from a norm? Which physically relevant distances (trace distance, fidelity-based, Bures, relative entropy) are metrics and which are not?
    - Relative entropy is not symmetric and violates the triangle inequality. Why is it still the "right" measure for so many tasks?
  - Is the inner product physically meaningful, or only its squared modulus $|\langle\phi|\psi\rangle|^2$?
    - Wigner's theorem: transformations preserving $|\langle\phi|\psi\rangle|^2$ are unitary or antiunitary. What does this say about which structure is fundamental?
- Why the $\ell^2$ norm and not $\ell^p$ for some $p \neq 2$?
  - Aaronson's argument: only $p=1$ and $p=2$ allow nontrivial norm-preserving linear maps. How robust is this? What changes in the nonlinear or infinite-dimensional case?
  - Classical probability uses $\ell^1$; quantum theory uses $\ell^2$. Is there a principled interpolation, or are these the only two options?
- Which distance between quantum states is "correct"?
  - Trace distance: its operational meaning is optimal single-shot discrimination (Helstrom). Is single-shot the right setting?
  - Fidelity: why is it not a metric itself, and why are its derived quantities (Bures distance, Bures angle) metrics?
  - Are all monotone (contractive under CPTP maps) Riemannian metrics equally valid (Petz classification)? What singles out one?
  - Should distinguishability be the basis for a distance, or should it be something else (for example, resource cost of converting one state to another)?

## 4. States

- What *is* a quantum state: a physical object, a state of knowledge, a betting rule, or a compression of the preparation procedure?
  - What do the PBR theorem, Hardy's excess-baggage theorem, and similar results actually rule out, and under which assumptions (preparation independence, ontological models)?
  - Is a pure state "more fundamental" than a mixed state, or is mixedness basic (for example via purification)?
- Why are mixed states represented by density operators (positive, trace one)?
  - Different ensembles give the same density matrix. Is that lack of uniqueness physical, or a sign that ensembles are the wrong concept?
  - Positivity: is it a physical requirement or a consequence of the Born rule? Could "negative probabilities" (quasi-probability distributions) be a legitimate starting point?
- How do states extend to infinite dimensions and algebraic settings?
  - Why normal states vs. singular states? Do singular states have any operational meaning?
  - Is defining a state as a positive linear functional on an algebra (C*-algebraic approach) more fundamental than vectors in a Hilbert space?

## 5. Observables

- Why are observables self-adjoint operators?
  - Is self-adjointness needed for real eigenvalues, or just sufficient? What about PT-symmetric / pseudo-Hermitian theories?
  - Why should the *values* of an observable be its eigenvalues? Is the spectral theorem physics or bookkeeping?
- What is the right algebraic structure on observables?
  - The product $AB$ of two observables isn't an observable when they don't commute. Is the Jordan product $\tfrac12(AB+BA)$ more natural? Why do Jordan algebras almost force us back to complex Hilbert spaces (Jordan–von Neumann–Wigner)?
  - What does the commutator $[A,B]$ represent physically, and why is it tied to dynamics (Lie algebra structure)?
- Do observables have values before measurement?
  - What do the Kochen–Specker and Bell theorems assume (non-contextuality, locality, free choice, single outcomes)? Which assumption should we give up?
  - Is contextuality the key resource behind quantum advantage? How should it be quantified?

## 6. Measurement and the Born rule

- Why are probabilities given by $|\langle\phi|\psi\rangle|^2$, or more generally $\operatorname{tr}(\rho E)$?
  - Gleason's theorem derives this from non-contextual probability assignments on projections, for dimension $\geq 3$. Why does it fail in dimension 2, and does the POVM version (Busch) fix it honestly?
  - Do "derivations" of the Born rule (Deutsch–Wallace decision theory, Zurek's envariance) assume what they prove?
  - Is the Born rule exact? How would we test for small deviations?
- Why are general measurements POVMs?
  - Naimark dilation says every POVM is a projective measurement on a larger system. Are POVMs fundamental, or derived?
  - Which measurements are physically realizable? Is every POVM implementable in principle, including in infinite dimensions?
- What happens to the state after measurement?
  - Is the Lüders rule (projection postulate) a law of physics, an update of knowledge, or a convention? Is it derivable from anything?
  - Instruments: why should state change be completely positive?
  - Is "collapse" a physical process? How do decoherence, many-worlds, QBism, relational QM, and objective collapse models each answer this? Which differences are experimentally testable?
- What counts as a "measurement" and who or what is an "observer"?
  - Wigner's friend and its extended versions (Frauchiger–Renner, Brukner): which assumptions are actually in conflict?

## 7. Composite systems and the tensor product

- Why are composite systems described by the tensor product $\mathcal H_A \otimes \mathcal H_B$?
  - Can this be derived from operational principles (local tomography, no-signalling, associativity)?
  - In quantum field theory, subsystems are often defined by *commuting algebras* rather than tensor factors. Are the two equivalent (Tsirelson's problem, MIP* = RE)? What does the failure of equivalence mean physically?
- Is the split into subsystems given by nature or chosen by us?
  - How does entanglement depend on the choice of tensor product structure? Is there a preferred factorization ("quantum mereology")?
  - For identical particles (bosons, fermions), the tensor structure is restricted. What is "entanglement" between indistinguishable particles?
- Why is the state space of a composite much larger than the product of its parts?
  - What does the exponential growth in dimension actually mean physically? Is it "real" or only representational?

## 8. Entanglement and nonlocality

- What is entanglement, as opposed to correlation?
  - Separable vs. entangled states: why is "separable" defined as a convex combination of products? Is convexity the right closure?
  - Why is deciding separability NP-hard? What does that complexity tell us about the structure of state space?
- How are entanglement and nonlocality related?
  - Werner states are entangled but admit local hidden-variable models. Is entanglement or Bell nonlocality the fundamental resource?
  - Why does nature stop at the Tsirelson bound $2\sqrt2$ and not reach the no-signalling maximum of 4 (PR boxes)? Do principles like information causality, macroscopic locality, or non-trivial communication complexity explain the gap?
- How should entanglement be measured?
  - Why are there so many inequivalent entanglement measures? Which axioms (monotonicity, convexity, additivity) are essential?
  - In the many-copy limit, why does entanglement entropy alone fully characterize pure bipartite states, while mixed states have bound entanglement and irreversibility?

## 9. Dynamics and channels

- Why is the time evolution of a closed system unitary?
  - Does unitarity follow from preserving probability (Wigner), from reversibility, or from something else?
  - Why is the generator (Hamiltonian) self-adjoint, and why does Stone's theorem make time continuous? Is continuous time an assumption?
- Why are open-system dynamics completely positive and trace-preserving (CPTP)?
  - Why *completely* positive and not just positive? This rests on the possibility of an arbitrary, uncorrelated ancilla. What if initial system–environment correlations exist?
  - Is the Markovian (Lindblad) form fundamental or a coarse-grained approximation? What does non-Markovianity mean operationally?
- Stinespring dilation: is every channel "really" unitary on a bigger system? Is the Church of the Larger Hilbert Space a metaphysical commitment?
- What about time itself?
  - Is time an operator? (Pauli's objection.) Can we define quantum information without a background time (indefinite causal order, process matrices)?

## 10. Information and entropy

- What is "quantum information," and what is information *about*?
  - Is information physical (Landauer), or is physics informational ("it from bit")? Is either claim well defined?
- Why is von Neumann entropy $S(\rho) = -\operatorname{tr}\rho\log\rho$ the right quantity?
  - Its operational meanings (Schumacher compression, thermodynamics) differ. Why do they coincide?
  - Rényi entropies, min/max-entropies, and smooth entropies: when do they matter more than von Neumann entropy (one-shot vs. asymptotic)?
  - Strong subadditivity is surprisingly hard to prove. What deep structure does it reflect?
- Why can conditional entropy be negative? What does negative conditional entropy mean (state merging)?
- What do the no-cloning, no-broadcasting, and no-deleting theorems really assume (linearity, a fixed state space)? Are they theorems about nature or about the formalism?

## 11. Probability and logic

- Is quantum theory a generalization of probability theory, of logic, or neither?
  - Quantum logic (Birkhoff–von Neumann): the lattice of subspaces is non-distributive. Is this a statement about reasoning or about propositions?
  - Should quantum probability be understood through non-commutative measure theory? What is classical about the Kolmogorov axioms that fails here?
- What interpretation of probability does quantum theory need: frequentist, Bayesian, propensity?
  - Can single-case probabilities be given meaning without an ensemble?

## 12. Reconstructions and alternative frameworks

- **Which definitions give a consistent formulation of quantum mechanics?** Which axiom sets are equivalent, and which are strictly weaker or stronger?
  - What is the landscape of generalized probabilistic theories (GPTs)? Where do classical and quantum theory sit, and what else is in there?
  - Compare reconstruction programmes (Hardy; Chiribella–D'Ariano–Perinotti; Masanes–Müller; Dakić–Brukner): which axiom does the real work of singling out quantum theory?
    - Purification as a postulate: is it physically motivated or chosen because it works?
    - Continuous reversibility: would a theory with only discrete reversible dynamics be self-consistent?
  - Categorical quantum mechanics: what does the abstract structure (dagger compact categories) capture, and what does it leave out?
- What is the minimal formal content of quantum theory, with no interpretation added?
  - Is there a canonical "operational" formulation (preparations, transformations, measurements, outcomes) everyone agrees on?

## 13. Infinite dimensions, continuity, and limits

- Can all of quantum information theory be done in finite dimensions? Where do unbounded operators, continuous spectra, and domain issues actually change the physics?
  - Canonical commutation relations $[x,p]=i\hbar$ cannot hold for bounded operators. Is the Weyl form the "real" definition?
  - Stone–von Neumann uniqueness fails for infinitely many degrees of freedom. What are the consequences of inequivalent representations?
- Are limits, the continuum, and real numbers physically real, or idealizations?
  - Could a fully discrete or finitist quantum theory reproduce all observations?

## 14. Physics vs. mathematics

- For each axiom: is it derived from experiment, from a principle (symmetry, causality, consistency), or from mathematical convenience?
  - Which assumptions do no-go theorems rely on that are rarely stated explicitly?
  - Are some "physical" assumptions really choices of representation (for example, a gauge or basis choice)?
- How is quantum theory tested as a *framework*, not just as particular models?
  - What experiments would falsify the Hilbert space structure itself, rather than a particular Hamiltonian?
- Is quantum theory complete? What would a deeper theory have to reproduce, and what could it change?

## 15. Computation and complexity

- Where does quantum computational advantage come from: entanglement, interference, contextuality, the size of Hilbert space, or none of these alone?
  - Why are stabilizer circuits classically simulable (Gottesman–Knill) despite generating entanglement? What does that say about "resources"?
- Does the extended Church–Turing thesis have physical content? Is BQP a fact about nature?
- Is there a physical limit to how much quantum information a system can hold or process (Bekenstein bound, Holevo bound)? How do these bounds relate?
