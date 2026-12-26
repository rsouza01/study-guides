# Module 24: Sobolev spaces and weak solutions of PDEs

**Books:** Reed and Simon vol. II (Sobolev spaces, selected); Blanchard and Brüning (USP list), chapters on Sobolev spaces and variational methods; Kreyszig (Lax-Milgram, applications); Evans, Partial Differential Equations, chapters 5 and 6 (from memory, unverified).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Weak solutions are what finite-element and spectral solvers actually compute. Understanding them clarifies what a numerical TOV or Poisson solver is approximating.
- Lax-Milgram gives existence and uniqueness for elliptic problems from a coercivity estimate, with no eigenfunction expansion required.
- The direct method in the calculus of variations ties Module 09 to Hilbert-space theory.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define $H^1(\Omega)$ and $H^1_0(\Omega)$.
2. State the Poincaré inequality and use it to get coercivity for the Dirichlet Laplacian.
3. State Lax-Milgram.
4. Explain how a weak solution of Poisson's equation is defined.

## Prerequisites

Modules 09, 15, 22, 23.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Sobolev spaces

**A: read**
- Evans ch. 5 or Blanchard and Brüning: weak derivatives, $H^k$, density of smooth functions, trace theorem, Sobolev embedding (statements).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can define $H^1$ and say why it is a Hilbert space
- you can state the embedding $H^1\subset L^2$ and when $H^s\subset C^0$

### Session 2: Weak solutions and Lax-Milgram

**A: read**
- Evans ch. 6 (elliptic equations: weak solutions, Lax-Milgram, Poincaré inequality); Kreyszig for the abstract theorem.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can set up the weak form of Poisson's equation and apply Lax-Milgram
- you can say what the Poincaré inequality contributes

### Session 3: Regularity, variational methods and applications

**A: read**
- Blanchard and Brüning: direct methods in the calculus of variations; Evans ch. 6.3 (regularity, statements).
- Part V Module 55 for TOV and Lane-Emden examples.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state elliptic regularity and what smoothness of data buys
- you can set up a Ritz-Galerkin approximation and say why it converges

## Progress

- [ ] Session 1: Sobolev spaces
- [ ] Session 2: Weak solutions and Lax-Milgram
- [ ] Session 3: Regularity, variational methods and applications
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Weak derivative; $H^1$; Poincaré; Lax-Milgram; weak solution of Poisson.

**Should**
- Regularity (statements); Galerkin approximations.

**Could**
- Variational inequalities; non-linear elliptic problems (Lane-Emden preview).

## Derivations to see once (no shortcuts)

- Weak form of Poisson's equation by multiplying and integrating by parts.
- Coercivity from Poincaré.
- Céa's lemma outline.

## Pitfalls

- Treating weak derivatives as pointwise derivatives.
- Forgetting that boundary conditions are encoded in the choice of space.
- Applying Lax-Milgram to a non-coercive form.

## Gate questions

1. Why is a weak solution the natural notion for finite-element methods?
2. What does coercivity buy?
3. How does Sobolev embedding turn weak into classical solutions?

## One-page cheat sheet contents

Definitions of $H^k$; Poincaré; Lax-Milgram; weak formulation recipe; Galerkin statement.

## Connections

- Forward: Modules 53, 54, 55 (spectral and finite-element methods, TOV).
- Backward: Module 09 (calculus of variations).
