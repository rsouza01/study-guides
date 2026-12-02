# Module 18: Gravitational waves II: generation, the quadrupole formula and energy loss (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §9.3 to 9.5  
**Second voice:** Carroll §7.5 to 7.6 (pp. 300 to 315)  
**Time:** 2 weeks (4 to 6 sessions).

## Why this matters

Sources: from $\Box\bar h_{\mu\nu}=-16\pi T_{\mu\nu}$ the far-field solution is the **quadrupole formula**
$$h^{TT}_{ij}=\frac{2G}{c^4r}\,\ddot I^{TT}_{ij}(t-r/c),$$
and the energy it carries gives the luminosity $L_{\rm GW}=\tfrac15\langle\dddot I_{ij}\dddot I_{ij}\rangle$ (in geometrised units). Applied to a binary this gives the orbital decay that confirmed GR with the Hulse-Taylor pulsar, and the chirp of LIGO events. This module is also where the energy of gravitational waves is shown to be well-defined (via averaging, Ex. 43), despite there being no local gravitational energy.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. State the quadrupole formula and compute the quadrupole tensor of a rotating dumbbell.
2. Show that a spherically symmetric motion produces no gravitational radiation.
3. Compute the gravitational luminosity of a circular binary and the Sun-Jupiter value.
4. Estimate the GW frequency at the ISCO for a $60\ M_\odot$ total-mass binary.

## Prerequisites

Module 17.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §9.3 (the generation of gravitational waves) | 227 to 234 | 245 to 252 |
| Schutz, *A First Course in GR* (2nd ed.) | §9.4 (the energy carried away by gravitational waves) | 234 to 242 | 252 to 260 |
| Schutz, *A First Course in GR* (2nd ed.) | §9.5 (astrophysical sources of gravitational waves) | 242 to 247 | 260 to 265 |
| Carroll, *Spacetime and Geometry* | §7.5 (production of gravitational waves) | 300 to 307 | 315 to 322 |
| Carroll, *Spacetime and Geometry* | §7.6 (energy loss due to gravitational radiation) | 307 to 315 | 322 to 330 |

## Topic checklist

- The retarded solution $\bar h_{\mu\nu}(t,\mathbf x)=4\int\frac{T_{\mu\nu}(t-|\mathbf x-\mathbf x'|,\mathbf x')}{|\mathbf x-\mathbf x'|}d^3x'$; the slow-motion expansion; conservation of $T^{\mu\nu}$ to eliminate components; the quadrupole formula for $\bar h_{ij}$.
- The reduced quadrupole $\bar I_{jk}=\int\rho\,(x_jx_k-\tfrac13r^2\delta_{jk})d^3x$ and its TT projection (Ex. 31 to 36); angular distribution (Ex. 36, 38).
- Energy flux, effective stress-energy tensor of the waves (Ex. 43), total power $L=\tfrac15\langle\dddot{\bar I}_{jk}\dddot{\bar I}_{jk}\rangle$ (Ex. 44 to 46); angular momentum loss (Ex. 47, 48).
- Binary systems: circular and elliptical orbits (Ex. 38, 39, 49); orbital decay; chirp mass; GW frequency $=2\times$ orbital frequency.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 9: **31, 33, 34, 35, 36, 40, 43, 49.**
- **Core (complete the module):** Schutz Ch. 9: **28, 29, 30, 32, 37, 38, 39, 41, 42, 44, 46, 47, 48.**
- **Stretch:** Schutz Ch. 9: **45** (the angular integral). Carroll Ch. 7: **6** (head-on collision), **8** (gravitational bremsstrahlung).
- **Skip on the first pass:** None.

## Derive from scratch (book closed)

1. The quadrupole formula from $\Box\bar h_{\mu\nu}=-16\pi T_{\mu\nu}$ (Ex. 28, 30, 41).
2. The luminosity of a circular binary, $P=\frac{32}{5}\frac{G^4m_1^2m_2^2(m_1+m_2)}{c^5a^5}$ (Ex. 38, 49 for the elliptical generalisation).
3. That spherically symmetric sources do not radiate (Ex. 40).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. GW power of the Sun-Jupiter system.  
   *Answer:* About $5.2$ kW ($m_1=M_\odot$, $m_2=1.9\times10^{27}$ kg, $a=7.78\times10^{11}$ m).
2. GW frequency at the ISCO ($r=6M$) for total mass $60\,M_\odot$.  
   *Answer:* $f_{\rm GW}=c^3/(6^{3/2}\pi GM)=4397\,\mathrm{Hz}/(M/M_\odot)=73$ Hz.
3. Chirp mass for two $30\,M_\odot$ black holes.  
   *Answer:* $\mathcal M_c=(m_1m_2)^{3/5}/(m_1+m_2)^{1/5}=26.1\,M_\odot$.
4. Why is there no dipole gravitational radiation?  
   *Answer:* Conservation of mass-energy (monopole) and of momentum (dipole): the lowest radiating multipole is the quadrupole.

## Pitfalls

- Using the quadrupole formula for non-slow-motion or non-weak-field sources (merger needs numerical relativity).
- Forgetting that $f_{\rm GW}=2f_{\rm orb}$.
- Confusing the quadrupole with its trace-free part.

## Gate questions

1. Derive the quadrupole formula from the linearised equation and say what is assumed.
2. Compute the power and the frequency for a circular binary.
3. Explain why there is no monopole or dipole radiation.

## One-page cheat sheet contents

Quadrupole formula; luminosity; circular-binary formulas; chirp mass; ISCO frequency.

## Connections to your other guides

Compact-objects guide Module 13 (tidal and GW physics); stellar-physics guide Module 15 (compact remnants and explosions).
