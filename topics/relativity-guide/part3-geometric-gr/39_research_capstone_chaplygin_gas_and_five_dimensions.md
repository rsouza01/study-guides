# Module 39: Research capstone: can the dark sector be a five-dimensional Chaplygin gas? (Part III, optional)

**Primary sources:** the papers in the reading map (cited by arXiv number; full references in Appendix section 7); Schutz ch. 12 and Carroll ch. 8 for the background cosmology  
**Second voice:** Overduin and Wesson, *Kaluza-Klein gravity*; your own Kaluza-Klein reduction from Module 38  
**Time:** 4 weeks (7 sessions). No gate depends on this module.

## Why this matters

This is your old PhD proposal turned into a sequence of checks: *could dark matter and dark energy be projections of a five-dimensional geometry, with the four-dimensional dark sector behaving as a Chaplygin gas?* Each check is useful even if the next one fails, so the module ends in a verdict you can defend, whichever way it goes.

Where the idea stands, in one paragraph (read the sources before you trust it):

- The **generalized Chaplygin gas** (GCG), $p=-A/\rho^{\alpha}$, behaves as dust at early times and as a cosmological constant at late times, so one fluid could be both dark matter and dark energy. It has a brane origin: for $\alpha=1$ it is the equation of state of a Nambu-Goto $d$-brane (Bento, Bertolami, Sen).
- As a **unified fluid with adiabatic perturbations** it was ruled out: Sandvik, Tegmark, Zaldarriaga and Waga report that 99.999% of the previously allowed parameter space is excluded, leaving essentially $\Lambda$CDM. The reason is the sound speed, not the background.
- A loophole exists: **non-adiabatic (entropy) perturbations** can remove the oscillations and instabilities (Reis, Waga, Calvão, Jorás). That needs a second degree of freedom in the fluid, which is exactly what an extra dimension might supply, and it is the open part of your idea.
- The five-dimensional side is **induced-matter theory** (Wesson, Overduin): a 5D vacuum can look like 4D matter. The Campbell-Magaard theorem (Dahia and Romero worked on it in Brazil) says this is too permissive on its own: almost any 4D matter content can be embedded.

My honest prior, which is not a result: the capstone will end at "closes only with an extra ingredient", and you will know exactly which ingredient. Success means that knowledge, not a working model.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. From the continuity equation and $p=-A/\rho^{\alpha}$, find $\rho(a)$ and the limits $a\to0$ and $a\to\infty$.
2. Write the adiabatic sound speed of the GCG and say why a large value ruins structure formation.
3. Say why a five-dimensional vacuum that does not depend on $y$ can only induce traceless four-dimensional matter.

## Prerequisites

Modules 08 (perfect fluid), 16 (Einstein equations), 22 (Friedmann equations), 30 (Killing vectors), 35 (action), 38 (Kaluza-Klein reduction). Module 34 helps for the circle bundle but is not required.

## Reading map (exact locations)

**Textbooks (pinned, uploaded editions):**

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §12.3 (cosmological dynamics), re-read | 353 to 361 | 371 to 379 |
| Carroll, *Spacetime and Geometry* | §8.4 to 8.5 (scale factor evolution; redshifts and distances), re-read | 338 to 349 | 353 to 364 |
| Your Module 38 notes | the Kaluza-Klein reduction of the five-dimensional Ricci scalar | n/a | n/a |

**Papers (cited by arXiv number; not pinned to pages):**

| Source | What to read | Used in session |
| --- | --- | --- |
| Kamenshchik, Moschella, Pasquier, gr-qc/0103004 | the whole letter: the Chaplygin gas in FRW | 1 |
| Bento, Bertolami, Sen, gr-qc/0202064 | the whole letter: the generalized gas, $d$-brane origin, background fits | 1, 6 |
| Jackiw, physics/0010042 | the part on the Chaplygin gas and the Born-Infeld scalar as a parametrization-invariant $d$-brane (find it in the contents) | 1, 6 |
| Bilić, Tupper, Viollier, astro-ph/0111325 and astro-ph/0207423 | the inhomogeneous gas; the brane-in-a-bulk picture | 6 |
| Sandvik, Tegmark, Zaldarriaga, Waga, astro-ph/0212114 | section II (the model), section III (perturbations and the matter power spectrum), the closing section on why the flaw is generic | 3 |
| Reis, Waga, Calvão, Jorás, astro-ph/0306004 | the whole letter: entropy perturbations as the loophole | 3 |
| Ma and Bertschinger, astro-ph/9506072 | the conformal Newtonian gauge equations for a general fluid | 3 |
| Overduin and Wesson, gr-qc/9805018 | Kaluza's mechanism and induced matter (not pinned to sections) | 4, 6 |
| Dahia and Romero, gr-qc/0109076 and gr-qc/0111058 | the statement of the Campbell-Magaard theorem and its extensions | 6 |
| DESI Collaboration, DR2 Results II, arXiv:2503.14738 | the BAO distance measurements and the dark-energy section | 2, 7 |

**Not pinned:** for linear perturbation theory beyond Ma-Bertschinger (Dodelson, Weinberg, Mukhanov, Baumann or whichever you own), send me the book and I will pin chapters and exercises. The cosmology textbooks I could cite were not uploaded.

## Topic checklist

- The GCG as a fluid: $\rho(a)$, $w(a)$, adiabatic sound speed $c_s^2=\partial p/\partial\rho$, the $\Lambda$CDM limit $\alpha=0$, and the original gas $\alpha=1$.
- The Born-Infeld scalar with constant potential as a field-theory realization of the gas, and why its sound speed cannot be tuned.
- Adiabatic versus non-adiabatic pressure perturbations; the pressure-gradient (Jeans) term; why $\delta p=0$ rescues the clustering.
- The Kaluza-Klein action with the radion $\phi$: Jordan frame, Einstein frame, the $\phi^3F^2$ coupling.
- The cylinder condition ($\partial_y g_{\mu\nu}=0$), the warped-product Ricci tensor, and the induced stress-energy.
- Induced matter without the cylinder condition; the Campbell-Magaard theorem and what it does and does not imply.
- Compact versus non-compact fifth dimension: charge quantization and the Kaluza-Klein tower versus induced matter.

## Notation

$\alpha$ is the GCG exponent in this module, never an index. Indices are $\mu,\nu=0,\dots,3$. $A_s\equiv A/\rho_0^{1+\alpha}$ is the dimensionless gas parameter (value of $-w$ today). $\phi$ is the radion, $\vartheta$ the Born-Infeld scalar. Signature $(-,+,+,+)$, $G=c=1$ unless stated, derivatives as $\partial_\mu$ and $\nabla_\mu$, and $\Box=\nabla^\mu\nabla_\mu$.

## Problems (mine, not from a book; each one is used in a session)

**P1. The gas as a background.** Solve $\dot\rho+3H(\rho+p)=0$ for $p=-A/\rho^{\alpha}$ and show

$$\rho(a)=\rho_0\left[A_s+(1-A_s)\,a^{-3(1+\alpha)}\right]^{1/(1+\alpha)},\qquad w(a)=-\frac{A_s}{A_s+(1-A_s)\,a^{-3(1+\alpha)}}.$$

Find $w$ for $a\to0$ and $a\to\infty$, the scale factor at which $\ddot a=0$ (that is $w=-1/3$), and show that $\alpha=0$ is $\Lambda$CDM with $\Omega_\Lambda=A_s$. (Hint: set $u=\rho^{1+\alpha}$ and the equation becomes linear in $u$ and $\ln a$.)

**P2. A field-theory realization.** Take $\mathcal L=-V\sqrt{1+g^{\mu\nu}\partial_\mu\vartheta\,\partial_\nu\vartheta}$ with $V$ constant. For a homogeneous $\vartheta(t)$ show $\rho=V/\sqrt{1-\dot\vartheta^2}$ and $p=-V\sqrt{1-\dot\vartheta^2}$, hence $p=-V^2/\rho$ (the gas with $\alpha=1$, $A=V^2$), and $c_s^2=\partial p/\partial\rho=-w$. Explain in a sentence why a Lagrangian that depends only on $\vartheta$ through $\partial_\mu\vartheta\,\partial^\mu\vartheta$ always gives a barotropic fluid.

**P3. Sound speed and Jeans scale.** Show $c_s^2=-\alpha\,w$ for the GCG, so today $c_s^2=\alpha A_s$. For $A_s=0.7$ and $H_0=70$ km/s/Mpc compute $c_s$ and the Jeans-like length $c_s c/H_0$ for $\alpha=1$, $10^{-3}$, $10^{-5}$. Say which scales of the matter power spectrum each case damages.

**P4. Perturbations and the loophole.** Using the conformal Newtonian gauge equations of Ma and Bertschinger for a single fluid with background $w(a)$:

- (a) Write the density and velocity-divergence equations with $\delta p=c_s^2\,\delta\rho$ (adiabatic).
- (b) In the sub-horizon, quasi-static limit show that a pressure term of order $k^2c_s^2/a^2$ appears next to the gravitational source, so perturbations grow only for $k$ below a Jeans wavenumber $k_J$ (find it) and oscillate above it. Do not use the CDM growth equation: it assumes $p=0$.
- (c) Now set $\delta p=0$ and show the pressure-gradient term disappears, so the fluid clusters like dust even though its background pressure is not zero.
- (d) Explain why (c) needs a second degree of freedom (an entropy perturbation) and why the Born-Infeld scalar of P2 cannot provide it.

**P5. Kaluza-Klein with a radion.** Start from $ds_5^2=g_{\mu\nu}dx^\mu dx^\nu+\phi^2(dy+A_\mu dx^\mu)^2$ and the result of Module 38, $R_5=R_4-\tfrac14\phi^2F_{\mu\nu}F^{\mu\nu}-\tfrac2\phi\Box\phi$.

- (a) For $y$ of period $L$ show $S=\frac{L}{16\pi G_5}\int d^4x\sqrt{-g}\,\big(\phi R-\tfrac14\phi^3F_{\mu\nu}F^{\mu\nu}\big)$ up to a boundary term.
- (b) Rescale $g_{\mu\nu}=\phi^{-1}\tilde g_{\mu\nu}$ and show $S=\frac{L}{16\pi G_5}\int d^4x\sqrt{-\tilde g}\,\big[\tilde R-\tfrac32\,\partial_\mu\ln\phi\,\partial^\mu\ln\phi-\tfrac14\phi^3\tilde F_{\mu\nu}\tilde F^{\mu\nu}\big]$.
- (c) Say what the factor $\phi^3$ means physically, and what $G_4$ is in terms of $G_5$ and $L$.

**P6. The cylinder condition and induced matter.** Take $ds_5^2=g_{\mu\nu}(x)dx^\mu dx^\nu+\phi(x)^2dy^2$ with nothing depending on $y$.

- (a) Show $R^{(5)}_{\mu\nu}=R_{\mu\nu}-\phi^{-1}\nabla_\mu\nabla_\nu\phi$ and $R^{(5)}_{yy}=-\phi\,\Box\phi$ (use the frame $e^y=\phi\,dy$ and Module 32, then confirm once with computer algebra).
- (b) Impose $R^{(5)}_{AB}=0$ and write the 4D equations as $G_{\mu\nu}=8\pi T^{\rm ind}_{\mu\nu}$. Show $8\pi T^{\rm ind}_{\mu\nu}=\phi^{-1}\nabla_\mu\nabla_\nu\phi$ and that $T^{\rm ind}$ is traceless.
- (c) For flat FRW with $\phi=\phi(t)$ show $\rho_{\rm ind}=3p_{\rm ind}$, $a\propto t^{1/2}$ and $\phi\propto1/a$, and identify the five-dimensional metric as a Kasner solution.
- (d) Conclude what the simplest five-dimensional vacuum can induce, and what that means for the proposal.

**P7. Charge-to-mass ratio.** At $\phi=1$ in the Einstein frame compare $-\frac1{64\pi G}F_{\mu\nu}F^{\mu\nu}$ with the Gaussian Maxwell term $-\frac1{16\pi}F^{\rm c}_{\mu\nu}F^{{\rm c}\,\mu\nu}$ and show $A^{\rm c}=A/(2\sqrt G)$. A mode with momentum $p_y=n/R$ along the circle ($L=2\pi R$) carries charge $q=n\cdot2\sqrt G/R$ in Gaussian units with $c=1$. Show $q/m=2\sqrt G$ for $m=n/R$, evaluate $e/(m_e\sqrt G)$ for the electron, and give the mass of the lightest mode that carries charge $e$.

**P8. What the embedding theorem says.** State the Campbell-Magaard theorem (any analytic four-dimensional Lorentzian metric is locally the $y=0$ slice of a five-dimensional Ricci-flat metric). Explain why "a five-dimensional vacuum induces a fluid with equation of state $X$" is not a prediction by itself. List the extra conditions that could turn it into one (for example restrictions on the $y$-dependence, a bulk cosmological constant, a brane with tension, compactness and stability of the fifth dimension, a radion potential).

## Sessions

### Session 1: the gas as a background

**A: read**

- Kamenshchik, Moschella, Pasquier; Bento, Bertolami, Sen (both short).
- Schutz §12.3 and Carroll §8.4 for the $w$-dependence of $a(t)$.

**B: do**

- P1 and P2, by hand.
- Schutz Ch. 12 **15** (the $\rho\propto a^{-3(1+w)}$ derivation) as the warm-up for P1.

**Done when:** you can explain, from your own derivation, why $p=-A/\rho^\alpha$ interpolates between dust and a cosmological constant, and where the brane or scalar-field origin enters.

### Session 2: fitting the background (code)

**A: read**

- Schutz Ch. 12 **10** and **13** (distance-redshift and angular diameter distance) as reminders; Carroll Ch. 8 **4** (best-fit density parameters).
- The DESI DR2 BAO section for the distance measurements.

**B: do**

- Code project C1: $\rho(a)$, $H(z)$, $d_L(z)$, transition redshift and age for the GCG, checked against $\Lambda$CDM at $\alpha=0$.
- Code project C2: fit $(\alpha,A_s,H_0)$ to a public Type Ia supernova compilation and the DESI DR2 BAO distances (check the data releases yourself for the format). Plot $\chi^2$ over the $(\alpha,A_s)$ plane.

**Done when:** you can state, with your own plot, how well the *background alone* constrains $\alpha$ (the answer should be: weakly, with a $\Lambda$CDM-like valley).

### Session 3: perturbations and the loophole

**A: read**

- Sandvik et al. sections II and III, and the closing section.
- Reis et al. (short).
- Ma and Bertschinger, the conformal Newtonian gauge equations.

**B: do**

- P3 and P4.
- Optional code project C3 (see below).

**Done when:** you can say in your own words what Sandvik et al. assumed, what Reis et al. changed, and which term in the perturbation equation decides everything.

### Session 4: Kaluza-Klein with a radion

**A: read**

- Your Module 38 reduction; Overduin and Wesson on Kaluza's mechanism.

**B: do**

- P5 and P7.

**Done when:** you can say what the radion does in the 4D theory, why it must be stabilized or tamed, and why a compact fifth dimension predicts a charge-to-mass ratio that the electron violates by $10^{21}$.

### Session 5: the simplest five-dimensional vacuum

**A: read**

- Overduin and Wesson, the induced-matter part.

**B: do**

- P6.

**Done when:** you can state the no-go for the simplest version (cylinder condition, vacuum, no $A_\mu$: radiation-like matter only) and name the assumption you would drop first.

### Session 6: beyond the cylinder condition, and the brane picture

**A: read**

- Dahia and Romero on Campbell-Magaard.
- Bilić, Tupper, Viollier and Jackiw for the brane and light-cone origin of the gas.

**B: do**

- P8.
- Write one page: *what would a five-dimensional mechanism have to supply?* (see the checklist below).

**Done when:** your page lists the requirements as questions you could answer by calculation.

### Session 7: the verdict and the gate

**A: read**

- Your page from session 6; the gate questions below.

**B: do**

- Write the verdict note (3 to 4 pages): a referee's report on your own proposal.
- Answer the gate questions with a cheat sheet.

**Done when:** a stranger could read the note and know what is established, what is open, and what you would compute next.

## The requirements checklist (for session 6)

A five-dimensional origin for a unified dark sector would have to supply all of these. Turn each into a calculation:

1. **Background:** an effective fluid with $w$ going from $0$ to about $-1$, matching distances (C2).
2. **Perturbations:** an effective sound speed small enough on the scales of the matter power spectrum, or intrinsic entropy perturbations with $\delta p\approx0$ (P4). Ask whether the radion or the $y$-dependence can provide that second degree of freedom.
3. **Small-scale clustering:** behaviour like a collisionless component in galaxies and clusters (rotation curves, lensing), not only in linear theory. A projected fluid is the wrong object unless something makes it clump.
4. **CMB:** the acoustic peaks and the late-time integrated Sachs-Wolfe effect.
5. **The radion:** a light scalar with gravitational-strength coupling is excluded by solar-system tests of the PPN parameter $\gamma$ (Cassini), so the radion needs a mass or screening.
6. **Compact or not:** compact dimension means a charge tower and the $10^{21}$ problem of P7; non-compact means induced matter and the ambiguity of P8.

## Code projects

1. **C1, background.** $\rho(a)$, $H(z)$, $d_L(z)$, $z_t$, $H_0t_0$ for the GCG; verify the $\alpha=0$ limit against $\Lambda$CDM numerically.
2. **C2, fit.** A $\chi^2$ scan over $(\alpha,A_s)$ with supernovae and BAO. Compare $\chi^2$ with $\Lambda$CDM. DESI's evolving-dark-energy hint is formulated for a *separate* dark-energy component ($w_0w_a$); for a unified fluid you must refit the full background, not translate by eye.
3. **C3 (optional), perturbations.** Integrate the linear equations of P4 for adiabatic and $\delta p=0$ initial conditions and compare the growth at $k\sim0.1\,h$/Mpc with $\Lambda$CDM for $\alpha=10^{-3}$.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the problems above; work them first, then compare.

1. For $A_s=0.7$, what are $w_0$ and the transition redshift for $\alpha=1$, and how do they compare with $\Lambda$CDM with $\Omega_m=0.3$?  
   *Answer:* $w_0=-0.7$ for every $\alpha$; $z_t=0.293$ for $\alpha=1$ ($z_t=0.408$ for $\alpha=0.5$) against $z_t=0.671$ for $\Lambda$CDM and for $\alpha=0$.
2. Age of the universe in units of $1/H_0$ for $A_s=0.7$?  
   *Answer:* $H_0t_0=0.837$ for $\alpha=1$ (about $11.7$ Gyr for $H_0=70$), against $0.964$ for $\Lambda$CDM and for $\alpha=0$ (about $13.5$ Gyr).
3. Sound speed today and the Jeans-like length $c_sc/H_0$ for $A_s=0.7$, $H_0=70$?  
   *Answer:* $c_s^2=\alpha A_s$. $\alpha=1$: $c_s=0.84c$, length $3.6$ Gpc (about $0.8$ of the Hubble radius $c/H_0=4.3$ Gpc). $\alpha=10^{-3}$: $c_s=0.026c$, $113$ Mpc. $\alpha=10^{-5}$: $c_s=2.6\times10^{-3}c\approx790$ km/s, $11$ Mpc. Even tiny $\alpha$ puts the pressure scale inside the range of the matter power spectrum, which is why the surviving range is so narrow. (The numbers are for illustration; read the exact bound in Sandvik et al.)
4. Born-Infeld scalar with $\dot\vartheta=0.5$ (in units where $V=1$): $\rho$, $p$, $w$, $c_s^2$?  
   *Answer:* $\rho=1.155$, $p=-0.866$, $w=-0.75$, $c_s^2=0.75=-w$.
5. In the induced-matter solution of P6(c), what are the Kasner exponents?  
   *Answer:* $(\tfrac12,\tfrac12,\tfrac12,-\tfrac12)$: the metric $-dt^2+t\,d\vec x^2+t^{-1}dw^2$, with $\sum p=\sum p^2=1$. It is Ricci-flat (checked by computer algebra).
6. Charge-to-mass of a Kaluza-Klein mode versus the electron, and the mass of the lightest mode with charge $e$?  
   *Answer:* $q/(m\sqrt G)=2$ against $e/(m_e\sqrt G)=2.0\times10^{21}$. The lightest mode with charge $e$ has $m=e/(2\sqrt G)=\tfrac12\sqrt\alpha_{\rm em}\,m_{\rm Pl}\approx0.043\,m_{\rm Pl}\approx5\times10^{17}$ GeV, about $10^{21}$ times $m_e$.
7. In the Einstein frame, what is the coefficient of the radion kinetic term, and what is the Maxwell coupling?  
   *Answer:* $-\tfrac32(\partial_\mu\ln\phi)^2$ and $-\tfrac14\phi^3F^2$; with $\phi=1$ and $L=2\pi R$, $G_4=G_5/(2\pi R)$.

## Pitfalls

- Treating "the gas is excluded" as a statement about the background. It is a statement about adiabatic perturbations, and Reis et al. show where it can fail.
- Using the CDM growth equation for a fluid with pressure.
- Reading the DESI evolving-dark-energy hint as a test of a unified fluid without refitting it.
- Treating induced matter as a prediction: by Campbell-Magaard, almost any 4D matter embeds, so only extra structure makes it testable.
- Confusing Jordan and Einstein frames: in the Jordan frame the effective $G$ varies with $\phi$.
- The sign of $\Box\phi$: for a homogeneous field in FRW it is $-(\ddot\phi+3H\dot\phi)$ in this signature.
- Forgetting that the fifth dimension is non-compact in induced-matter theory, so charge quantization is not part of that story.
- Mixing $\alpha$ the GCG exponent with an index.

## Derive from scratch (once, with notes allowed)

1. $\rho(a)$, $w(a)$ and $c_s^2$ for the GCG (P1, P3).
2. The Chaplygin equation of state from the Born-Infeld scalar (P2).
3. The reduction of $R_5$ and the Einstein-frame action with the radion (P5).
4. The cylinder-condition result: $8\pi T^{\rm ind}_{\mu\nu}=\phi^{-1}\nabla_\mu\nabla_\nu\phi$, traceless, radiation-like in FRW (P6).

## Gate questions (about understanding, not recall)

1. Which of $\rho(a)$, $w(a)$, $c_s^2$ kills the unified-fluid idea, and why is the background not the problem?
2. What did Sandvik et al. assume, what did Reis et al. change, and why can a single scalar field not make that change?
3. Why does the cylinder condition force traceless induced matter, and what would you drop first to get dust or a cosmological constant?
4. State Campbell-Magaard and say what it implies for the induced-matter version of your proposal.
5. Pick the hardest item of the requirements checklist and say how you would calculate it.

## One-page cheat sheet contents

$\rho(a)$, $w(a)$, $c_s^2=-\alpha w$; the Born-Infeld derivation in three lines; the perturbation term and the $\delta p=0$ loophole; the Einstein-frame KK action; the cylinder-condition result with its Kasner solution; the requirements checklist.

## Connections to your other guides

Module 22 (Friedmann equations) and Module 38 (Kaluza-Klein reduction) feed this module directly. Galactic-dynamics guide: the small-scale clustering requirement (item 3 of the checklist). Differential-geometry track (Tapp-Tu-O'Neill): the circle bundle behind the compact case. Your Kaluza-Klein project: the same reduction, now with a radion.
