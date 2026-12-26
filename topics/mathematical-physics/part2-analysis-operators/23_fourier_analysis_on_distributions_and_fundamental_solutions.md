# Module 23: Fourier analysis on distributions and fundamental solutions

**Books:** Blanchard and Brüning, the Fourier-transform-of-distributions chapter; Appel, Fourier analysis chapters; Reed and Simon vol. II, ch. IX; Braga, Notas (USP list); Stein and Shakarchi (USP list).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- The Fourier transform is an isomorphism of $\mathcal S$ and $\mathcal S'$. This is the statement behind 'go to momentum space'.
- Fundamental solutions of the Laplace, Helmholtz, heat, wave and Klein-Gordon operators are the Green functions of Module 08, now properly defined.
- The Paley-Wiener theorem connects support properties and analyticity, which is causality in QFT.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Compute the Fourier transform of $\mathrm P(1/x)$ and of the Heaviside function as tempered distributions.
2. Find the fundamental solution of the three-dimensional Laplacian.
3. State Malgrange-Ehrenpreis.
4. State Paley-Wiener for compactly supported distributions.

## Prerequisites

Modules 08, 22.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Fourier transform on $\mathcal S$ and $\mathcal S'$

**A: read**
- Reed and Simon vol. II, ch. IX.1; Blanchard and Brüning, Fourier chapter.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state inversion and Plancherel on $\mathcal S$ and extend them to $\mathcal S'$
- you can compute transforms of $\delta$, $1$, $e^{ikx}$, $\mathrm P(1/x)$

### Session 2: Convolution and fundamental solutions

**A: read**
- Blanchard and Brüning: convolution; fundamental solutions of constant-coefficient operators; Malgrange-Ehrenpreis (statement).
- Braga, the chapters on Green functions and distributions.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can find the fundamental solution of the Laplacian and the heat operator
- you can say why a fundamental solution is not unique and how boundary conditions fix a Green function

### Session 3: Paley-Wiener and causality

**A: read**
- Reed and Simon vol. II, ch. IX.3: Paley-Wiener; Appel, causality chapters.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the Paley-Wiener theorem and explain its relevance to retarded propagators
- you can connect it to the dispersion relations of Module 10

## Progress

- [ ] Session 1: Fourier transform on $\mathcal S$ and $\mathcal S'$
- [ ] Session 2: Convolution and fundamental solutions
- [ ] Session 3: Paley-Wiener and causality
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Fourier transform on $\mathcal S'$; convolution; fundamental solutions; Paley-Wiener statement.

**Should**
- Plancherel; Sobolev connection.

**Could**
- Hörmander's treatment of hypoellipticity.

## Derivations to see once (no shortcuts)

- Fourier transform of the Heaviside function.
- Fundamental solution of the Laplacian by Fourier inversion with regularisation.
- Plancherel from the inversion theorem on $\mathcal S$.

## Pitfalls

- Dividing by a polynomial that vanishes: needs a regularisation.
- Confusing a fundamental solution with a Green function with boundary data.
- Ignoring conventions for the $2\pi$.

## Gate questions

1. Why is the retarded propagator supported in the forward light cone, in Fourier terms?
2. How does the $i\varepsilon$ prescription choose between fundamental solutions?
3. What does Plancherel say about energy?

## One-page cheat sheet contents

Transform table for distributions; fundamental solutions; Paley-Wiener; Plancherel.

## Connections

- Forward: Modules 24, 37, 38.
- Backward: Modules 08 and 22.
