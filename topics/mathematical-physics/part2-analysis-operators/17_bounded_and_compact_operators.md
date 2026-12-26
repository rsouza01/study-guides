# Module 17: Bounded and compact operators; the spectral theorem for compact self-adjoint operators

**Books:** Kreyszig, chapters 7 to 9 (spectral theory in normed spaces, compact operators, bounded self-adjoint operators); Reed and Simon vol. I, chapters VI and VII (bounded operators, spectral theorem); Blanchard and Brüning, the chapters on operators.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- The spectral theorem for compact self-adjoint operators is the rigorous version of 'a symmetric matrix has a basis of eigenvectors'.
- Compact operators are exactly the ones whose behaviour looks finite-dimensional: Green function operators, Fredholm integral operators.
- This module is where you stop trusting the matrix analogy blindly and learn where it holds.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define a compact operator and show that integral operators with continuous kernels are compact.
2. State the spectral theorem for compact self-adjoint operators.
3. Show that the spectrum of a bounded operator is non-empty and closed (complex case).
4. Give an example of a bounded self-adjoint operator with no eigenvalues.

## Prerequisites

Modules 14 to 16.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Bounded operators and the spectrum

**A: read**
- Kreyszig ch. 7: spectrum and resolvent, spectral radius; Reed and Simon vol. I, ch. VI.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can define the resolvent set and spectrum and show the spectrum is closed
- you can compute the spectrum of a multiplication operator and a shift operator

### Session 2: Compact operators and the Riesz-Schauder theory

**A: read**
- Kreyszig ch. 8: compact linear operators, spectral properties, operator equations (Fredholm alternative).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can show that compactness gives a discrete spectrum accumulating only at zero
- you can state the Fredholm alternative

### Session 3: Self-adjoint operators and spectral theorem (compact case)

**A: read**
- Kreyszig ch. 9: bounded self-adjoint operators; Reed and Simon vol. I, ch. VI and VII, first sections.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can prove the spectral theorem for compact self-adjoint operators
- you can state the continuous-spectrum generalisation (Module 21)

## Progress

- [ ] Session 1: Bounded operators and the spectrum
- [ ] Session 2: Compact operators and the Riesz-Schauder theory
- [ ] Session 3: Self-adjoint operators and spectral theorem (compact case)
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Spectrum and resolvent; compact operators; spectral theorem (compact self-adjoint); Fredholm alternative.

**Should**
- Hilbert-Schmidt operators; trace class (definition).

**Could**
- Polar decomposition.

## Derivations to see once (no shortcuts)

- The spectral theorem for compact self-adjoint operators by the maximum-of-the-Rayleigh-quotient argument.
- Compactness of Hilbert-Schmidt operators.
- Spectrum of the shift on $\ell^2$.

## Pitfalls

- Believing every self-adjoint operator has eigenvectors.
- Confusing spectrum with set of eigenvalues.
- Forgetting that compactness is lost for the identity.

## Gate questions

1. Why does compactness force a discrete spectrum away from zero?
2. What is the difference between point and continuous spectrum?
3. Why is the Fredholm alternative the infinite-dimensional version of rank-nullity?

## One-page cheat sheet contents

Spectrum definitions; spectral theorem (compact); Fredholm alternative; Hilbert-Schmidt criterion.

## Connections

- Forward: Modules 18, 19, 21.
- Backward: Module 07 (Sturm-Liouville first pass).
