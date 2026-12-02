# Module 03: The Lorentz transformation and its consequences (Part I)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §1.8 to 1.13  
**Second voice:** Carroll §1.2 to 1.3 (pp. 3 to 15)  
**Time:** 1 to 2 weeks (3 to 4 sessions).

## Why this matters

From the invariance of the interval, Schutz extracts the standard results in the order a diagram makes natural: time dilation and Lorentz contraction (§1.8), the Lorentz transformation (§1.9), velocity composition (§1.10), and the paradoxes (§1.11, appendix §1.13). The one new idea to take away is the **velocity parameter (rapidity)**: boosts compose by *adding* rapidities, exactly as rotations compose by adding angles. This is the first appearance of the Lorentz group, and everything in Module 14 of your EM guide (generators, $\mathbf{A}_\pm$) grows from it.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Derive time dilation and length contraction from the Lorentz transformation, and the velocity-composition law $w=(u+v)/(1+uv)$.
2. Define rapidity by $v=\tanh\phi$ and show that boosts along $x$ add rapidities.
3. A muon of proper lifetime $2.2\ \mu$s moves at $0.99c$: how far does it travel on average in the lab?
4. Resolve the barn-and-pole paradox in one paragraph using relativity of simultaneity.

## Prerequisites

Module 02 (the interval and the diagrams).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §1.8 (particularly important results: time dilation, contraction) | 17 to 21 | 35 to 39 |
| Schutz, *A First Course in GR* (2nd ed.) | §1.9 to 1.10 (the Lorentz transformation; velocity composition) | 21 to 23 | 39 to 41 |
| Schutz, *A First Course in GR* (2nd ed.) | §1.11 to 1.12 (paradoxes and physical intuition) | 23 to 24 | 41 to 42 |
| Schutz, *A First Course in GR* (2nd ed.) | §1.13 Appendix: the twin 'paradox' dissected | 25 to 28 | 43 to 46 |
| Carroll, *Spacetime and Geometry* | §1.3 (Lorentz transformations) | 12 to 15 | 27 to 30 |

## Topic checklist

- Time dilation from the hyperbola construction (Fig. 1.14) and Lorentz contraction; the distinction between *proper* and *coordinate* quantities.
- The Lorentz transformation $\bar t=\gamma(t-vx)$, $\bar x=\gamma(x-vt)$ and its matrix form; the inverse by $v\to-v$.
- Velocity composition and rapidity: $\tanh$ addition; hyperbolic form of the boost.
- Paradoxes (twins, pole and barn): every one resolved by asking which events are simultaneous in which frame.
- The limits $|v|\ll1$ (Galilean recovered) and $|v|\to1$ (Exercises 14 and 15).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 1: **12, 13, 16, 17, 18, 20.**
- **Core (complete the module):** Schutz Ch. 1: **14, 15, 19, 21.**
- **Stretch:** Redo the twin paradox of §1.13 with rapidity and a spacetime diagram of your own; Carroll Ch. 1: **1, 3, 4** (4 is the superluminal-motion illusion in astrophysical jets).
- **Skip on the first pass:** None.

## Derive from scratch (book closed)

1. The Lorentz transformation from the invariance of the interval and the symmetry of the problem (Schutz §1.9, Ex. 16).
2. Velocity composition and its rapidity form (Ex. 18).
3. The proper time of a twin on an inertial outbound-and-return path versus the stay-at-home twin, using the interval directly (appendix §1.13).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Compose two velocities $u=v=0.9$.  
   *Answer:* $w=1.8/1.81=0.99448$.
2. Three successive boosts of $0.6$ along $x$: the resulting velocity?  
   *Answer:* Each has rapidity $\phi=\mathrm{artanh}\,0.6=\ln2$; total $3\ln2$; $v=\tanh(3\ln2)=\frac{8-1/8}{8+1/8}=0.96923$.
3. A traveller goes to a star $4.3$ ly away at $0.8c$ and straight back. Elapsed time for Earth and for the traveller.  
   *Answer:* Earth: $8.6/0.8=10.75$ yr. Traveller: $10.75/\gamma=10.75\times0.6=6.45$ yr.
4. A source approaches at $\beta=0.6$ emitting at frequency $\nu$. What frequency is received?  
   *Answer:* $\sqrt{(1+\beta)/(1-\beta)}\,\nu=2\nu$.
5. Muon, $\tau=2.197\ \mu$s, $v=0.99c$: mean decay length in the lab.  
   *Answer:* $\gamma=7.089$; lab lifetime $15.57\ \mu$s; distance $\beta\gamma c\tau=4.62$ km.

## Pitfalls

- Applying time dilation to the wrong clock: the moving clock is the one whose ticks are at *one* spatial location in its own frame.
- Treating length contraction as a statement about the object rather than about simultaneous measurement of endpoints.
- Resolving the twin 'paradox' by acceleration; it is resolved by the interval (the straight worldline has the *longest* proper time).

## Gate questions

1. Derive the Lorentz transformation and the velocity-composition law, and explain rapidity.
2. Resolve the barn-and-pole paradox and the twin paradox without mentioning acceleration as the cause.
3. Compute a relativistic Doppler shift and a decay length from scratch.

## One-page cheat sheet contents

The matrix form of the boost; $\gamma$, $\beta$, rapidity; time dilation, contraction, velocity composition; the muon numbers.

## Connections to your other guides

EM guide Module 14 (Lorentz algebra, rapidity as generator parameter) and Module 13 exercise bank; mechanics guide Module 13.
