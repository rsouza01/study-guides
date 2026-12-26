# Module 02: Ordinary differential equations: existence, linear systems, Frobenius series

**Books:** RHB chapters 14 (first-order ODEs), 15 (higher-order ODEs), 16 (series solutions); Coddington and Levinson (USP list), existence and uniqueness chapters; Arfken, Weber and Harris, chapter on ordinary differential equations; Bender and Orszag chapter 3 for local analysis, as a preview.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Every special function in the next module is the answer to a second-order ODE with singular points. Frobenius is the machine that produces them.
- The existence and uniqueness theorem (Picard) is the first place where a fixed-point argument does real work. Part II proves it via Banach's contraction theorem.
- Wronskians and variation of parameters feed Green's functions (Module 08).

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Solve $y''+2\gamma y'+\omega^2y=f(t)$ by variation of parameters for a general $f$.
2. Classify the singular points of Legendre's equation $(1-x^2)y''-2xy'+\ell(\ell+1)y=0$.
3. State the indicial equation at a regular singular point and the three cases for the roots.
4. Explain why $y'=\sqrt{|y|}$, $y(0)=0$ has more than one solution.

## Prerequisites

Module 01.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: First-order and higher-order equations

**A: read**
- RHB 14.1 to 14.2 (pp. 469 to 480): general solution, separable, exact, linear, Bernoulli.
- RHB 15.1 (p. 492): constant coefficients, complementary function, particular integral, Laplace transform method.
- RHB 15.2 (p. 503): variable coefficients, variation of parameters, canonical form for second-order equations.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can write the general solution of a constant-coefficient linear ODE and justify each piece
- you can solve an inhomogeneous equation by variation of parameters and say what the Wronskian does in it
- you can put a second-order equation into canonical (normal) form

### Session 2: Series solutions and Frobenius

**A: read**
- RHB 16.1 to 16.3 (pp. 531 to 544): ordinary and singular points, series about an ordinary point, regular singular points with the three indicial cases.
- RHB 16.4 to 16.5 (pp. 544 to 550): second solution by the Wronskian method, polynomial solutions.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can classify the singular points of a second-order equation including the point at infinity
- you can carry out a Frobenius expansion and find the recurrence relation
- you can say when a logarithm appears in the second solution and why

### Session 3: Existence, uniqueness and non-linear behaviour

**A: read**
- Coddington and Levinson, ch. 1 (existence and uniqueness by successive approximations): read the statement and the Picard iteration argument.
- RHB 15.3 (p. 518): reduction of order for non-linear equations.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the Lipschitz condition and what it guarantees
- you can give an example where uniqueness fails and say which hypothesis is violated
- you can describe Picard iteration as repeated application of an integral operator

## Progress

- [ ] Session 1: First-order and higher-order equations
- [ ] Session 2: Series solutions and Frobenius
- [ ] Session 3: Existence, uniqueness and non-linear behaviour
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Variation of parameters; Wronskian and Abel's identity.
- Regular singular points; indicial equation; the three cases.
- Picard existence and uniqueness (statement and idea).

**Should**
- Canonical form; reduction of order.
- Laplace transform solution of constant-coefficient initial-value problems.

**Could**
- Clairaut and other special first-order types (RHB 14.3).

## Derivations to see once (no shortcuts)

- Abel's identity for the Wronskian.
- The Frobenius recurrence for Bessel's equation.
- Picard iteration for $y'=y$ giving the exponential series.

## Pitfalls

- Treating the point at infinity as ordinary without a change of variable.
- Forgetting that Frobenius needs a regular, not irregular, singular point.
- Confusing existence with uniqueness in the Picard theorem.

## Gate questions

1. What does the Wronskian being non-zero tell you, and what does it tell you if it vanishes at one point?
2. Why does Frobenius use $y=x^r\sum a_nx^n$ and not a plain power series?
3. Which condition makes Picard iteration a contraction?

## One-page cheat sheet contents

Variation of parameters formula; Wronskian and Abel; indicial equation and three cases; Picard theorem; Frobenius recurrence recipe.

## Connections

- Forward link: Module 03 (special functions), Module 08 (Green's functions), Module 14 (Banach fixed point proves Picard).
- Analytical-mechanics Module 01 Block D covers the oscillator at a lower level.
