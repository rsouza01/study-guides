# Module 14: Metric spaces, completeness, compactness and the contraction theorem

**Books:** Lima, Espaços Métricos (USP list); Kreyszig, Introductory Functional Analysis, chapter 1 (metric spaces); Reed and Simon vol. I, chapter I (preliminaries); Rudin, Principles of Mathematical Analysis or Real and Complex Analysis (USP list) for point-set topology.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Completeness is what makes limits of approximations legitimate. Every existence theorem in this course (Picard, Lax-Milgram, Hilbert projections) is a completeness argument.
- Banach's fixed-point theorem is the engine of ODE existence and of the iterative solvers you use in Part V.
- Compactness is what makes finite-dimensional intuition work in infinite dimensions, when it is available.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Prove that a convergent sequence in a metric space is Cauchy, and give a Cauchy sequence that does not converge in $\mathbb Q$.
2. State and prove Banach's fixed-point theorem.
3. Use it to prove local existence and uniqueness for $y'=f(t,y)$ with $f$ Lipschitz in $y$.
4. State the characterisation of compact subsets of $\mathbb R^n$ and explain why it fails in infinite dimensions.

## Prerequisites

Modules 01 and 02; undergraduate real analysis at the level of sequences, limits and open sets.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Metric spaces and convergence

**A: read**
- Kreyszig ch. 1, sections on metric spaces, open and closed sets, convergence, Cauchy sequences, completeness.
- Lima, the opening chapters on distance, continuity and open sets.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can prove that continuity can be phrased with open sets or with sequences
- you can complete a metric space and say what the completion contains

### Session 2: Compactness

**A: read**
- Kreyszig ch. 1, compactness; Rudin, compactness in $\mathbb R^n$; Lima, compact spaces.
- Reed and Simon vol. I, ch. I, sections on compactness and Arzelà-Ascoli.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the equivalence of sequential compactness and the open-cover property in metric spaces
- you can state Arzelà-Ascoli and say why it is the compactness theorem for function spaces

### Session 3: Contraction mapping and Picard

**A: read**
- Kreyszig ch. 5, Banach fixed-point theorem and its application to ODEs.
- Coddington and Levinson, ch. 1, to compare with your Module 02 sketch.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can prove the contraction theorem and use it for Picard existence and uniqueness
- you can say what the contraction constant controls in an iteration

## Progress

- [ ] Session 1: Metric spaces and convergence
- [ ] Session 2: Compactness
- [ ] Session 3: Contraction mapping and Picard
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Metric spaces, completeness, completion.
- Compactness and Arzelà-Ascoli.
- Banach fixed-point and Picard.

**Should**
- Baire category theorem (statement and two uses).

**Could**
- General topological spaces as in Schuller's lectures 4 and 5.

## Derivations to see once (no shortcuts)

- Banach's theorem from the geometric series bound.
- Picard-Lindelöf from the contraction theorem.
- The completion of a metric space by Cauchy sequences.

## Pitfalls

- Confusing closed and bounded with compact in infinite dimensions.
- Forgetting that contraction needs a complete space.
- Mixing pointwise and uniform convergence.

## Gate questions

1. Why is the fixed point unique?
2. What breaks if the space is not complete?
3. Why is the closed unit ball of $C[0,1]$ not compact?

## One-page cheat sheet contents

Metric, Cauchy, complete; contraction theorem with rate; Arzelà-Ascoli statement; Picard conditions.

## Connections

- Backward: Module 02 (Picard sketch). Forward: Modules 15, 17, 24.
- Optional video companion: Schuller, Geometric Anatomy of Theoretical Physics, lectures on topological spaces.
