# Module 03: Special functions: gamma, Bessel, Legendre, Hermite, Laguerre, hypergeometric

**Books:** RHB chapter 18 (special functions) in full; Arfken, Weber and Harris, chapters on the gamma function, Bessel functions, Legendre functions and spherical harmonics, more special functions; Bender and Orszag for asymptotics of these (Module 11); Szegő for orthogonal polynomials (optional).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Hydrogen, the harmonic oscillator, the sphere and the cylinder each produce one of these families. You will meet them again in QM for QCD, in electrodynamics and in stellar pulsation.
- Generating functions and recurrence relations are the working tools. Learn them as tools, not as a catalogue.
- Gamma and Beta functions reappear in dimensional regularisation (Module 41) and in phase-space integrals.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Derive $\Gamma(z+1)=z\Gamma(z)$ from the integral definition and evaluate $\Gamma(1/2)$.
2. Use the generating function of Legendre polynomials to prove $P_n(1)=1$ and the recurrence $(n+1)P_{n+1}=(2n+1)xP_n-nP_{n-1}$.
3. Write down Bessel's equation, its two independent solutions, and the behaviour of each at $x\to0$.
4. Prove the orthogonality of Hermite polynomials from the differential equation.

## Prerequisites

Modules 01 and 02.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Gamma, Beta and related functions

**A: read**
- RHB 18.12 (p. 635): gamma function and related functions (digamma, Beta, incomplete gamma).
- Arfken, Weber and Harris, gamma function chapter: Stirling's series and the reflection formula.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the functional equation and the value at one half
- you can state Stirling's formula and its leading correction
- you can write a Beta integral as a ratio of gamma functions

### Session 2: Legendre, associated Legendre and spherical harmonics

**A: read**
- RHB 18.1 to 18.3 (pp. 577 to 595): Legendre polynomials, associated Legendre functions, spherical harmonics.
- RHB 18.4 (p. 595): Chebyshev functions, for the approximation-theory link (Module 53).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the generating function and the Rodrigues formula
- you can state the addition theorem and the completeness relation for $Y_{\ell m}$
- you can explain why $\ell$ must be an integer on the sphere (regularity at the poles)

### Session 3: Bessel and spherical Bessel functions

**A: read**
- RHB 18.5 to 18.6 (pp. 602 to 616): Bessel functions of integer and non-integer order, properties, spherical Bessel functions.
- Arfken, Weber and Harris, Bessel chapter: Hankel functions and zeros.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the small-argument and large-argument behaviour of $J_\nu$ and $Y_\nu$
- you can explain why spherical Bessel functions are elementary
- you can use the Bessel orthogonality relation with a Dirichlet boundary condition

### Session 4: Laguerre, Hermite, hypergeometric and confluent hypergeometric

**A: read**
- RHB 18.7 to 18.9 (pp. 616 to 628): Laguerre, associated Laguerre, Hermite.
- RHB 18.10 to 18.11 (pp. 628 to 635): hypergeometric and confluent hypergeometric functions as the common parent.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can identify each family as a special case of the confluent hypergeometric equation
- you can write the three-term recurrence of an orthogonal family and say why one exists
- you can name the physical problem that produces each family

## Progress

- [ ] Session 1: Gamma, Beta and related functions
- [ ] Session 2: Legendre, associated Legendre and spherical harmonics
- [ ] Session 3: Bessel and spherical Bessel functions
- [ ] Session 4: Laguerre, Hermite, hypergeometric and confluent hypergeometric
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Gamma and Beta; Stirling.
- Legendre and spherical harmonics with the addition theorem.
- Bessel and spherical Bessel.
- Hermite and Laguerre as eigenfunctions.

**Should**
- Hypergeometric and confluent hypergeometric as the unifying equations.
- Generating functions and Rodrigues formulae.

**Could**
- Chebyshev functions (return in Module 53); elliptic integrals, if a use arises.

## Derivations to see once (no shortcuts)

- The generating function of Legendre polynomials from the Coulomb potential.
- $\Gamma(1/2)=\sqrt\pi$ via the Gaussian integral.
- The Bessel recurrence $J_{\nu-1}+J_{\nu+1}=(2\nu/x)J_\nu$ from the series.

## Pitfalls

- Normalisation conventions differ between books ($Y_{\ell m}$ phases, Laguerre definitions): check before using a formula.
- Using integer-order formulas for $Y_\nu$ with non-integer order.
- Assuming every orthogonal family has a weight of 1.

## Gate questions

1. Why do orthogonal polynomials satisfy a three-term recurrence?
2. Which boundary conditions select $\ell\in\mathbb N$ for the Legendre equation?
3. How does the confluent hypergeometric equation contain Hermite, Laguerre and Bessel as cases?

## One-page cheat sheet contents

Gamma identities and Stirling; Legendre generating function and recurrence; $Y_{\ell m}$ orthonormality and addition theorem; Bessel behaviours and zeros; Hermite and Laguerre weights and norms.

## Connections

- Forward link: Modules 06 and 07 (separation of variables, Sturm-Liouville); Module 41 (gamma functions in dimensional regularisation).
- Your QM-for-QCD guide uses these families as results; here you meet where they come from.
