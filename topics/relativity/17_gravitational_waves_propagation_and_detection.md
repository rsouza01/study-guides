# Module 17: Gravitational waves I: propagation, polarisation and detection (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §9.1 to 9.2  
**Second voice:** Carroll §7.1 to 7.4 (pp. 274 to 300) and §7.7 (detection, pp. 315 to 320)  
**Time:** 2 weeks (4 to 6 sessions).

## Why this matters

From the linearised equations of Module 16 in vacuum, $\Box\bar h_{\mu\nu}=0$, you get plane waves travelling at $c$. The *gauge-fixed* solutions (the **transverse-traceless** gauge) carry exactly two independent polarisations ($+$ and $\times$), and the effect on free test masses is a time-dependent strain read off from the geodesic-deviation equation. This is the physics behind LIGO, Virgo and pulsar timing arrays (which is a NICER-adjacent subject). Schutz's treatment of detection (§9.2), including the proper-detector frame and the return-time analysis (Ex. 26, 27), is the part you will not find so cleanly elsewhere.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Write the plane-wave solution of $\Box\bar h_{\mu\nu}=0$ and the TT gauge conditions; count the physical degrees of freedom.
2. Describe the motion of a ring of free particles under a $+$ polarised wave using the geodesic-deviation equation.
3. Estimate the displacement of a 4 km interferometer arm for $h=10^{-21}$.
4. Explain why a free particle at fixed TT coordinates 'does not move' yet the proper distance between particles oscillates.

## Prerequisites

Module 16 (linearised equations, Lorenz gauge); Module 14 (geodesic deviation).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §9.1 (the propagation of gravitational waves) | 203 to 213 | 221 to 231 |
| Schutz, *A First Course in GR* (2nd ed.) | §9.2 (the detection of gravitational waves) | 213 to 227 | 231 to 245 |
| Carroll, *Spacetime and Geometry* | §7.1 to 7.2 (linearised gravity; degrees of freedom) | 274 to 286 | 289 to 301 |
| Carroll, *Spacetime and Geometry* | §7.4 (gravitational wave solutions) | 293 to 300 | 308 to 315 |
| Carroll, *Spacetime and Geometry* | §7.7 (detection of gravitational waves) | 315 to 320 | 330 to 335 |

## Topic checklist

- Plane waves $\bar h_{\mu\nu}=\mathrm{Re}\,[A_{\mu\nu}e^{ik_\alpha x^\alpha}]$ with $k^\alpha$ null; gauge freedom $\Rightarrow$ the TT gauge ($A_{\mu\nu}k^\nu=0$, $A^\mu{}_\mu=0$, $A_{0\mu}=0$): two independent amplitudes $A_+,A_\times$.
- Effects on free particles: geodesic deviation $\ddot\xi^i=\tfrac12\ddot h^{TT}_{ij}\xi^j$; the ring pattern of $+$ and $\times$ polarisations; helicity $\pm2$ circular polarisation (Ex. 14, 15).
- Detection: interferometers and bars; the proper detector frame; the return-time derivation (Ex. 26, 27); amplitude, frequency and wavelength ($\lambda=c/f=3000$ km at 100 Hz).
- Tensor harmonics on the polarisation space; Lorentz transformations of the wave amplitudes (Ex. 13, 16).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 9 (printed p. 248): **2, 5, 8, 9, 10, 11, 14, 15, 17, 21.**
- **Core (complete the module):** Schutz Ch. 9: **1, 3, 4, 6, 7, 12, 13, 16, 18, 19, 20, 22, 23, 26, 27.**
- **Stretch:** Carroll Ch. 7 (printed p. 320): **7** (detecting gravitational waves with free masses).
- **Skip on the first pass:** Schutz Ch. 9 exercises 24, 25 (heavy algebra) on the first pass.

Schutz Ch. 9 exercises 28 and 29 belong to Module 18 (generation); they are listed there.

## Derive from scratch (book closed)

1. That the TT gauge can always be reached for a vacuum plane wave (Ex. 5).
2. The deviation of nearby geodesics in the TT frame: $\delta x^i(t)=\left(\delta^i{}_j+\tfrac12h^{TT\,i}{}_j(t)\right)\delta x^j(0)$ (Ex. 11, 12).
3. The energy-independent fact that the proper-detector frame response is the second time-derivative of the metric perturbation (Ex. 22, 23).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Arm-length change of a 4 km arm for $h=10^{-21}$.  
   *Answer:* $\Delta L=hL/2=2\times10^{-18}$ m.
2. Wavelength of a $100$ Hz wave.  
   *Answer:* $c/f=2998$ km.
3. How many independent polarisation amplitudes does a vacuum plane wave have after fixing the gauge?  
   *Answer:* Two ($+$ and $\times$): from $10$ components, minus $4$ gauge conditions, minus $4$ residual gauge, leaves $2$.
4. For a $+$ wave with $h_{xx}=-h_{yy}=h\cos\omega t$ propagating along $z$, what happens to a ring of particles?  
   *Answer:* The $x$ separation oscillates as $(1+\tfrac h2\cos\omega t)$ and the $y$ separation as $(1-\tfrac h2\cos\omega t)$: an alternating ellipse (no net rotation).

## Pitfalls

- Thinking the particles 'move' in the TT gauge: coordinates are comoving, proper distances change.
- Mixing the TT gauge (convenient for propagation) with the proper detector frame (convenient for measurement).
- Dimension errors in strain: $h$ is dimensionless; $\Delta L/L=h/2$.

## Gate questions

1. Derive the TT-gauge plane wave and count the degrees of freedom.
2. Explain the effect on a ring of particles for both polarisations, and for circular polarisation.
3. Estimate the displacement for a given strain and arm length.

## One-page cheat sheet contents

TT gauge conditions; $+$ and $\times$ patterns; geodesic deviation formula; strain-to-displacement relation.

## Connections to your other guides

Compact-objects guide Module 13 (oscillations, tides, GWs); NICER-hands-on guide for the observational analogue of using timing data.
