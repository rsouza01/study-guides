# Module 21: The spectral theorem for self-adjoint operators; Schrödinger operators

**Books:** Reed and Simon vol. I, chapter VIII (spectral theorem for unbounded operators) and vol. II, chapter X (Kato-Rellich); Kreyszig chapter 11; Blanchard and Brüning, Schrödinger-operator chapters; Appel (USP list).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- The spectral theorem lets you define $f(H)$ for any Borel function $f$, which is how $e^{-itH}$, resolvents and propagators are defined.
- Kato-Rellich gives the standard criterion for the self-adjointness of $-\Delta+V$.
- The discrete, continuous and essential spectrum structure is the classification of bound and scattering states.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. State the spectral theorem in multiplication-operator form.
2. Define the discrete and essential spectrum.
3. State the Kato-Rellich theorem and apply it to the hydrogen atom.
4. Explain how the spectral measure gives probabilities for an observable.

## Prerequisites

Modules 15 to 20.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Spectral theorem

**A: read**
- Reed and Simon vol. I, ch. VII and VIII: functional calculus, spectral measures, multiplication-operator form.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the theorem in projection-valued-measure form and in multiplication-operator form
- you can compute $f(A)$ for a multiplication operator

### Session 2: Spectrum classification

**A: read**
- Reed and Simon vol. I, ch. VII.3 and vol. IV (outline): point, continuous, essential spectrum; Weyl's theorem on essential spectrum stability.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can distinguish discrete from essential spectrum and give an example of each
- you can say why bound states below the continuum correspond to the discrete spectrum

### Session 3: Perturbation of self-adjoint operators; Schrödinger operators

**A: read**
- Reed and Simon vol. II, ch. X.2 (Kato-Rellich theorem), and X.4 (Coulomb and other examples).
- RHB 22.6 and Module 12 of this guide for the physicist's perturbation theory.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state Kato-Rellich and verify its hypothesis for the Coulomb potential
- you can say what relative boundedness means

## Progress

- [ ] Session 1: Spectral theorem
- [ ] Session 2: Spectrum classification
- [ ] Session 3: Perturbation of self-adjoint operators; Schrödinger operators
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Spectral theorem (two forms); functional calculus; Kato-Rellich.

**Should**
- Discrete versus essential spectrum; Weyl's theorem.

**Could**
- Scattering theory outline (wave operators), connecting to the Lippmann-Schwinger equation in Module 18.

## Derivations to see once (no shortcuts)

- The multiplication-operator form from the projection-valued measure.
- Self-adjointness of hydrogen via Kato-Rellich.
- $e^{-itH}$ defined by the functional calculus.

## Pitfalls

- Assuming eigenfunction expansions exist for continuous spectrum without generalised eigenfunctions.
- Taking relative boundedness for boundedness.
- Confusing 'spectral measure' with 'probability density'.

## Gate questions

1. How does the spectral theorem justify writing $f(H)$?
2. What does relative boundedness give that boundedness does not?
3. What is the physical meaning of the essential spectrum?

## One-page cheat sheet contents

Spectral theorem forms; functional calculus; spectrum classification; Kato-Rellich with Coulomb check.

## Connections

- Backward: Module 20. Forward: Module 37 (Hamiltonians in QFT), Module 55 (stellar eigenproblems).
- Bridge: QM-for-QCD Module 02 postulates.
