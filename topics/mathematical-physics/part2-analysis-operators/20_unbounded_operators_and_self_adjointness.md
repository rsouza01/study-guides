# Module 20: Unbounded operators: domains, self-adjointness, extensions and Stone's theorem

**Books:** Reed and Simon vol. I, chapter VIII (unbounded operators) and vol. II, chapter X (self-adjointness); Kreyszig, chapter 10; Blanchard and Brüning (USP list), operator chapters; TUM mathematical-QFT notes, section on observables as self-adjoint operators (from the search results).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Position, momentum and Hamiltonians are unbounded operators. 'Hermitian' is not enough: you need self-adjoint, which fixes the domain.
- Self-adjoint extensions explain physical subtleties: particle on a half-line, point interactions, the $1/r^2$ potential, anomalies in the singular potentials that appear in nuclear and QFT models.
- Stone's theorem says self-adjoint operators are exactly the generators of unitary one-parameter groups, which is why time evolution is $e^{-iHt/\hbar}$.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define the adjoint of an unbounded operator and its domain.
2. Show that $-i\,d/dx$ on $[0,1]$ with domain $C_0^\infty$ is symmetric but not self-adjoint.
3. State the basic criterion for self-adjointness (deficiency indices).
4. State Stone's theorem.

## Prerequisites

Modules 15, 17 and 19.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Closed, symmetric and self-adjoint operators

**A: read**
- Reed and Simon vol. I, ch. VIII (closed operators, adjoints, symmetric versus self-adjoint, basic criterion).
- Kreyszig ch. 10 for a gentler introduction.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the difference between symmetric and self-adjoint and give a counterexample
- you can apply the basic criterion in a worked example

### Session 2: Deficiency indices and self-adjoint extensions

**A: read**
- Reed and Simon vol. II, ch. X.1 to X.2 (von Neumann's theory of extensions, first sections).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute deficiency indices of $-i\,d/dx$ on a half-line and on an interval
- you can describe the family of extensions on the interval and their physical meaning (boundary conditions)

### Session 3: Stone's theorem and the unitary group

**A: read**
- Reed and Simon vol. I, ch. VIII.4 (Stone's theorem); Blanchard and Brüning, the section on one-parameter unitary groups.
- TUM lecture notes on mathematical QFT, section on symmetries as unitary operators.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state Stone's theorem and the converse
- you can explain why time evolution requires self-adjointness

## Progress

- [ ] Session 1: Closed, symmetric and self-adjoint operators
- [ ] Session 2: Deficiency indices and self-adjoint extensions
- [ ] Session 3: Stone's theorem and the unitary group
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Domains; adjoint; symmetric versus self-adjoint; deficiency indices; Stone's theorem.

**Should**
- Examples: momentum on interval and half-line; point interactions.

**Could**
- Essential self-adjointness criteria (Nelson).

## Derivations to see once (no shortcuts)

- The adjoint of $-i\,d/dx$ with its domain.
- Deficiency indices of the momentum operator on $[0,1]$.
- Stone's theorem in outline: the generator from the group.

## Pitfalls

- Treating a formal differential expression as an operator without specifying the domain.
- Believing a symmetric operator can be exponentiated.
- Confusing closure with extension.

## Gate questions

1. Why does $-i\,d/dx$ on $[0,1]$ have a one-parameter family of self-adjoint extensions?
2. Why is self-adjointness needed for the spectral theorem?
3. What does Stone's theorem say about the Hamiltonian?

## One-page cheat sheet contents

Definitions; basic criterion; deficiency indices; extension families; Stone statement.

## Connections

- Backward: Modules 17 and 19. Forward: Modules 21 and 37 (observables in QFT).
- Your QM-for-QCD guide uses these operators without domains; here the domains.
