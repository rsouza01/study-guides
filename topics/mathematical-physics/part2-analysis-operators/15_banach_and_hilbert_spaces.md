# Module 15: Banach and Hilbert spaces

**Books:** Kreyszig, chapters 2 and 3; Reed and Simon vol. I, chapters II and III; Blanchard and Brüning (USP list), the chapters on Hilbert space; Appel (USP list), the Hilbert-space chapter.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Quantum states live in Hilbert space. This is the module where the phrase 'wavefunction is an element of $L^2$' gets a definition.
- Orthonormal bases, projections and the Riesz representation theorem underlie both quantum mechanics and the Lax-Milgram theory of PDEs.
- Banach-space tools (open mapping, closed graph, uniform boundedness) are the quiet workhorses of operator theory.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Prove the parallelogram law characterises norms coming from inner products.
2. Prove the projection theorem for a closed subspace of a Hilbert space.
3. State Riesz representation and the Bessel inequality.
4. Show that $\ell^2$ is complete.

## Prerequisites

Module 14.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Normed and Banach spaces

**A: read**
- Kreyszig ch. 2: normed spaces, Banach spaces, finite-dimensional spaces, compactness and dimension, bounded linear operators, dual spaces.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can show that all norms on a finite-dimensional space are equivalent and that this fails in infinite dimensions
- you can state when a linear operator is continuous

### Session 2: Hilbert spaces and orthonormal sets

**A: read**
- Kreyszig ch. 3: inner-product spaces, orthogonal complements and direct sums, orthonormal sets and sequences, Riesz representation.
- Reed and Simon vol. I, ch. II.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can prove the projection theorem and Riesz representation
- you can characterise an orthonormal basis in three equivalent ways

### Session 3: The big theorems of Banach-space analysis

**A: read**
- Kreyszig ch. 4: Hahn-Banach, uniform boundedness, open mapping and closed graph theorems (statements and applications).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state each theorem and name one physical or mathematical use of it
- you can say why the closed graph theorem is the main tool for unbounded operators in Module 20

## Progress

- [ ] Session 1: Normed and Banach spaces
- [ ] Session 2: Hilbert spaces and orthonormal sets
- [ ] Session 3: The big theorems of Banach-space analysis
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Banach and Hilbert spaces; orthonormal bases; projection and Riesz theorems; $\ell^2$ and $L^2$ as examples.

**Should**
- Hahn-Banach, uniform boundedness, open mapping, closed graph (statements).

**Could**
- Weak convergence and weak compactness.

## Derivations to see once (no shortcuts)

- The projection theorem from the minimising-distance argument.
- Completeness of $\ell^2$.
- Bessel's inequality and Parseval's identity.

## Pitfalls

- Assuming every orthonormal set is a basis.
- Using finite-dimensional dimension arguments in infinite dimensions.
- Mixing real and complex Hilbert-space conventions for the inner product.

## Gate questions

1. Why does completeness make orthogonal projection exist?
2. What is the difference between a Schauder and a Hamel basis?
3. Why is $L^2$ the natural space for quantum states?

## One-page cheat sheet contents

Definitions; parallelogram law; projection theorem; Riesz; Bessel and Parseval; list of four big theorems.

## Connections

- Forward: Modules 16, 17, 19, 20.
- Your quantum-mechanics-for-QCD Module 01 uses these spaces informally.
