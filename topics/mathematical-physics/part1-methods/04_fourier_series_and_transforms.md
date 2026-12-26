# Module 04: Fourier series and Fourier transforms

**Books:** RHB chapters 12 (Fourier series) and 13 (integral transforms); Körner, Fourier Analysis (USP list), for rigour; Stein and Shakarchi, Fourier Analysis (USP list), for convergence theory; Arfken, Weber and Harris, Fourier series and integral transforms chapters.  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Fourier methods diagonalise translation-invariant problems. That is why momentum space is the natural arena of QFT.
- Convergence is where physicists lose precision: pointwise versus mean-square, Gibbs phenomenon, differentiation of series. You need the statements, even if not all the proofs.
- The delta function enters here informally; Part II gives it a rigorous home as a distribution.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. State the Dirichlet conditions and what the Fourier series converges to at a jump.
2. Compute the Fourier transform of a Gaussian and of $e^{-a|x|}$.
3. State Parseval's theorem for series and for transforms and say what each means physically.
4. Explain the Gibbs phenomenon in one paragraph.

## Prerequisites

Modules 01 to 03.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Fourier series

**A: read**
- RHB 12.1 to 12.4 (pp. 415 to 422): Dirichlet conditions, coefficients, symmetry, discontinuous functions.
- RHB 12.5 to 12.8 (pp. 422 to 426): non-periodic functions, integration and differentiation, complex form, Parseval.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute a Fourier series using symmetry to save work
- you can state when termwise differentiation is allowed
- you can state the mean-square convergence result and Parseval's identity

### Session 2: Fourier transforms

**A: read**
- RHB 13.1 (pp. 433 to 453): transform pairs, uncertainty principle, delta function, convolution, correlation, Parseval, higher dimensions.
- Körner (selected chapters on convergence of Fourier series) or Stein and Shakarchi, ch. 2 to 3, for the rigorous statements.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the Gaussian transform and the uncertainty relation $\Delta x\,\Delta k\ge1/2$
- you can use the convolution theorem to solve a constant-coefficient ODE or PDE
- you can explain the Riemann-Lebesgue lemma and what it implies for decay

### Session 3: Laplace transforms and initial-value problems

**A: read**
- RHB 13.2 (p. 453): Laplace transforms of derivatives and integrals.
- RHB 25.5 (p. 884): the inverse Laplace transform by contour integration (Module 10 returns to it).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can solve a linear ODE with initial conditions by Laplace transform
- you can say how Fourier and Laplace transforms relate

## Progress

- [ ] Session 1: Fourier series
- [ ] Session 2: Fourier transforms
- [ ] Session 3: Laplace transforms and initial-value problems
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Fourier series, Dirichlet conditions, Parseval.
- Fourier transform pairs, convolution theorem, uncertainty principle.

**Should**
- Gibbs phenomenon and Fejér summation as the cure.
- Laplace transform for initial-value problems.

**Could**
- Correlation functions and power spectra (RHB 13.1) as an inference link (Part V).

## Derivations to see once (no shortcuts)

- The inversion theorem for a Gaussian by completing the square.
- Parseval from orthonormality of $e^{inx}$.
- The Gibbs overshoot value from the sine integral.

## Pitfalls

- Differentiating a Fourier series term by term when the function has a jump.
- Mixing conventions for the $2\pi$ factors in the transform pair.
- Treating the delta function as an ordinary function inside a nonlinear expression.

## Gate questions

1. Why does smoothness of $f$ imply fast decay of $\hat f$ and vice versa?
2. What goes wrong with pointwise convergence at a jump and what is the replacement statement?
3. Why is momentum space natural for translation-invariant equations?

## One-page cheat sheet contents

Transform pair in your chosen convention; convolution theorem; Parseval; Gaussian transform; uncertainty relation; Laplace table for derivatives.

## Connections

- Forward link: Module 22 (distributions), Module 23 (Fourier analysis on distributions), Module 08 (Green's functions via Fourier inversion).
- Your electrodynamics guide Module 02 has the working version of this material.
