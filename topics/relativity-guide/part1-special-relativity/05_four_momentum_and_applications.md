# Module 05: Four-momentum, conservation laws and particle kinematics (Part I)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §2.4 to 2.7  
**Second voice:** Carroll §1.9 (pp. 30 to 37), first half  
**Time:** 1 to 2 weeks (3 to 5 sessions). Lots of exercises; they are the point.

## Why this matters

Four-momentum $\mathbf p=m\mathbf U$ unifies energy and momentum; conservation of $\mathbf p$ in a collision, together with the invariant $\mathbf p\cdot\mathbf p=-m^2$, solves essentially every kinematics problem in a line. This is the section where "relativity" becomes a calculational tool you will use for photons, particle thresholds and Compton scattering, and it is the template for how GR treats energy and momentum of test particles (Module 15). The photon section (§2.7) sets up $\mathbf p=h\boldsymbol\nu$ null vectors.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. A particle has $p=(5,3,0,0)$ (in units of mass, $c=1$): find $m$ and $v$.
2. Threshold kinetic energy for $pp\to ppp\bar p$ on a fixed target.
3. Prove that $e^+e^-\to\gamma$ is forbidden by four-momentum conservation.
4. Derive the Compton shift $\lambda'-\lambda=\frac{h}{mc}(1-\cos\theta)$ from four-momentum conservation.

## Prerequisites

Module 04.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §2.4 (the four-momentum) | 42 to 44 | 60 to 62 |
| Schutz, *A First Course in GR* (2nd ed.) | §2.5 (scalar product) | 44 to 46 | 62 to 64 |
| Schutz, *A First Course in GR* (2nd ed.) | §2.6 (applications: decays, collisions, thresholds) | 46 to 49 | 64 to 67 |
| Schutz, *A First Course in GR* (2nd ed.) | §2.7 (photons) | 49 to 50 | 67 to 68 |
| Carroll, *Spacetime and Geometry* | §1.9 (energy and momentum), up to the dust stress-energy tensor | 30 to 33 | 45 to 48 |

## Topic checklist

- $\mathbf p=m\mathbf U=(E,\mathbf p)$, $E=\gamma m$, $\mathbf p=\gamma m\mathbf v$, $E^2=m^2+|\mathbf p|^2$; conservation of $\mathbf p$ in collisions.
- Frame-independent evaluation of energy: $E=-\mathbf p\cdot\mathbf U_{\rm obs}$ (the heart of Module 15).
- Particle decays (two-body decay energies), thresholds via $s=-(\mathbf p_1+\mathbf p_2)^2$.
- Photons: $\mathbf p=(h\nu)(1,\mathbf n)$, null; Doppler shift and aberration; Compton scattering.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 2: **19, 22, 23, 24, 25, 27, 30.**
- **Core (complete the module):** Schutz Ch. 2: **20, 21, 26, 28, 29, 31, 32.**
- **Stretch:** Schutz Ch. 2: **33** (cosmic rays and the microwave background: threshold for Compton / pair processes).
- **Skip on the first pass:** Schutz Ch. 2: **34, 35** (routine proofs; do 34 if you want the practice).
- **Second voice (optional):** Carroll Ch. 1: **5** (units for particle physicists).

## Derive from scratch (book closed)

1. The invariant $\mathbf p\cdot\mathbf p=-m^2$ and $E=\gamma m$ from $\mathbf p=m\mathbf U$.
2. The threshold for creating a particle of mass $M$ in a fixed-target collision (use the invariant $s$).
3. The Compton shift (Ex. 32), including the energy of the recoiling electron.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. $p=(5,3,0,0)$: rest mass and speed.  
   *Answer:* $m^2=25-9=16$, $m=4$; $v=p/E=3/5=0.6$.
2. Threshold kinetic energy of a proton beam for $pp\to ppp\bar p$ on a proton at rest.  
   *Answer:* $s=2m^2+2mE=(4m)^2$ gives $E=7m$, so the kinetic energy is $6m_p=5.63$ GeV.
3. $\pi^0\to\gamma\gamma$ at rest: photon energy.  
   *Answer:* $E=m_\pi/2=67.5$ MeV each, back to back.
4. Compton wavelength shift for a $90^\circ$ scatter off an electron.  
   *Answer:* $\Delta\lambda=h/(m_ec)=2.426$ pm.
5. Why can a free electron not absorb a photon?  
   *Answer:* Four-momentum conservation would require $(\mathbf p_e+\mathbf p_\gamma)^2=-m^2$, which gives $\mathbf p_e\cdot\mathbf p_\gamma=0$; impossible for a timelike and a null vector with positive energies.

## Pitfalls

- Using $E=\tfrac12mv^2$ in thresholds; always use the invariant.
- Mixing units: keep $c=1$ throughout and restore $c$ at the end.
- Forgetting that photons are null: $\mathbf p\cdot\mathbf p=0$, no rest frame.

## Gate questions

1. Solve a two-body decay and a threshold problem with invariants only.
2. Derive the Compton formula from four-momentum conservation.
3. Explain why energy depends on the observer but $\mathbf p\cdot\mathbf p$ does not.

## One-page cheat sheet contents

$E^2=m^2+p^2$; $E_{\rm obs}=-\mathbf p\cdot\mathbf U_{\rm obs}$; threshold formula; Compton shift; photon four-momentum.

## Connections to your other guides

Mechanics guide Module 13 (relativistic mechanics, reparametrisation); EM guide Module 16 (particle dynamics).
