# Module 22: Distributions: test functions, Schwartz space, tempered distributions

**Books:** Blanchard and Brüning (USP list), the distribution chapters; Appel (USP list), distributions chapters; Reed and Simon vol. I, ch. V and ch. IX in vol. II (Fourier transform); Braga, Notas de Física-Matemática (USP list); Klauber Module M2 in your repository for the physics-level version.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- The delta function, the Feynman propagator, principal values and fundamental solutions are all distributions. This module gives you the definitions that make them legal.
- Schwartz space and its dual are where Fourier transforms of $x^n$, $\delta$ and $1/(x\pm i\varepsilon)$ make sense.
- Distributions are also the framework in which quantum fields are defined (Module 37).

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define a distribution and the derivative of a distribution.
2. Show that $\delta'$ acts as $-\varphi'(0)$.
3. Define the principal value and prove the Sokhotski-Plemelj formula.
4. Define tempered distributions and their Fourier transform.

## Prerequisites

Modules 04, 15, 16.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Test functions and distributions

**A: read**
- Blanchard and Brüning, opening chapters: test function spaces, distributions, operations (derivative, multiplication by smooth function, translation).
- Reed and Simon vol. I, ch. V.1 to V.3.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can define a distribution and check continuity
- you can differentiate $|x|$ and the Heaviside function in the distributional sense

### Session 2: Important distributions and singular kernels

**A: read**
- Blanchard and Brüning: delta, principal value, finite part; Sokhotski-Plemelj.
- Klauber Module M2 (in your repository) for the physics-level versions.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can prove $1/(x\mp i\varepsilon)=\mathrm{P}(1/x)\pm i\pi\delta(x)$ as distributions
- you can say why a product of distributions is not generally defined

### Session 3: Schwartz space and tempered distributions

**A: read**
- Reed and Simon vol. I, ch. V.3 and vol. II, ch. IX.1: Schwartz space, tempered distributions.
- Appel, the chapter on tempered distributions and Fourier transform.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can characterise Schwartz functions and the continuity of the Fourier transform on $\mathcal S$
- you can name two non-tempered distributions and say why

## Progress

- [ ] Session 1: Test functions and distributions
- [ ] Session 2: Important distributions and singular kernels
- [ ] Session 3: Schwartz space and tempered distributions
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Test functions; distributions; derivative; delta and principal value; Schwartz space; tempered distributions.

**Should**
- Convolution of distributions; support and singular support.

**Could**
- Wave-front sets (mention only).

## Derivations to see once (no shortcuts)

- The derivative of the Heaviside function.
- Sokhotski-Plemelj from the $\varepsilon$ limit.
- Why $\delta(x)^2$ is undefined.

## Pitfalls

- Multiplying two distributions with coincident singularities.
- Treating a delta function as a limit that can be exchanged with anything.
- Forgetting test-function topology.

## Gate questions

1. Why must the test functions be smooth with compact support?
2. Why do we need tempered distributions to take Fourier transforms?
3. What does the $i\varepsilon$ prescription mean as a distribution?

## One-page cheat sheet contents

Definitions; derivative rules; Sokhotski-Plemelj; Schwartz seminorms; tempered criterion.

## Connections

- Backward: Module 04. Forward: Modules 23, 37.
- Klauber Module M2 gives the physics workflow built on the formalism taught here.
