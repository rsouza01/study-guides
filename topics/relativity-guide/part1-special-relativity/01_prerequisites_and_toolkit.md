# Module 01: Prerequisites, conventions and the toolkit (Part I, special relativity)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §1.1 to 1.3 and Appendix A  
**Second voice:** Carroll §1.1 to 1.2 (the motivation, in a more modern voice)  
**Time:** 1 week (2 to 3 sessions). A calibration module: pass the skip-test and move on.

## Why this matters

General relativity is built from three habits you must own before the first physical idea: **geometrized units** ($c=1$ so that time and length are measured in the same unit), **index notation with the summation convention**, and **linear algebra** (matrices as maps, inverses, eigenvalues). Schutz's first three sections give the physical starting point (inertial observers and the two postulates), and his Appendix A is a four-page linear-algebra summary that is the cleanest statement of what is assumed. This module also fixes conventions once, so that no later module has to argue about signs: **signature $(-,+,+,+)$**, Greek indices run over $0,1,2,3$, Latin over $1,2,3$, and $\partial_\mu=\partial/\partial x^\mu$ (Schutz writes $V^\alpha{}_{,\beta}$ for $\partial_\beta V^\alpha$ and $V^\alpha{}_{;\beta}$ for $\nabla_\beta V^\alpha$; this guide writes the operators explicitly).

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Convert $G$ to geometrized form, i.e. compute $G/c^2$ in m/kg, and find the length $GM_\odot/c^2$ in metres.
2. Show that the $2\times2$ matrix $\Lambda(\phi)=\begin{pmatrix}\cosh\phi&\sinh\phi\\ \sinh\phi&\cosh\phi\end{pmatrix}$ has determinant $1$ and satisfies $\Lambda(\phi_1)\Lambda(\phi_2)=\Lambda(\phi_1+\phi_2)$.
3. Write out $V^\alpha W_\alpha$ and $\delta^\alpha{}_\alpha$ in four dimensions, and say which indices are free and which dummy in $A^{\mu}{}_{\nu}B^{\nu}=C^\mu$.
4. State the two postulates of special relativity and say in one sentence why Maxwell's equations forced them on us.
5. Find the eigenvalues of $\eta=\mathrm{diag}(-1,1,1,1)$ and of $\begin{pmatrix}2&1\\1&2\end{pmatrix}$.

## Prerequisites

Linear algebra (Schutz Appendix A summarises exactly what is used); multivariable calculus (your Stewart track); Newtonian mechanics and electromagnetism at the level of your mechanics and EM guides. If the EM guide's Module 13 (special relativity kinematics) is already done, this module is a one-session refresh.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §1.1 to 1.3 (fundamental principles, inertial observers, new units) | 1 to 5 | 19 to 23 |
| Schutz, *A First Course in GR* (2nd ed.) | Appendix A (summary of linear algebra) | 374 to 377 | 392 to 395 |
| Carroll, *Spacetime and Geometry* | §1.1 Prelude and §1.2 Space and Time, Separately and Together | 1 to 12 | 16 to 27 |

## Topic checklist

- The principle of relativity and the constancy of $c$; why Galilean addition of velocities fails for light.
- Inertial observers: a lattice of synchronised clocks and rods; events as the basic objects; coordinates as labels.
- Geometrized units: $c=1$, so $1\ \mathrm{s}=2.998\times10^{8}\ \mathrm{m}$; mass measured in metres via $G/c^2$ when needed.
- Einstein summation, free versus dummy indices, Kronecker delta; the notation $\partial_\mu$ for partial derivatives.
- Linear algebra: matrices as linear maps, inverses, determinants, eigenvalues and eigenvectors, symmetric matrices diagonalised by orthogonal transformations (Schutz App. A).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 1 (printed p. 28): **1(a), 1(b), 1(d), 1(f); 2(a), 2(c), 2(e); 4.**
- **Core (complete the module):** Schutz Ch. 1: **1(c), 1(e), 1(g), 1(h); 2(b), 2(d).**
- **Stretch:** Carroll Ch. 1 (printed p. 45): **5** (units for particle physicists: mass in energy units).
- **Skip on the first pass:** Everything about spacetime diagrams (Schutz Ch. 1 exercises 3 and 5) waits for Module 02.

## Derive from scratch (book closed)

1. Why a relativity principle plus the constancy of $c$ is inconsistent with Galilean transformations (one paragraph, no equations beyond $x'=x-Vt$).
2. How to convert any SI quantity to geometrized units using $c$ as a unit conversion factor (Schutz's worked example for $10\ \mathrm{J}$ in exercise 1).
3. The composition rule $\Lambda(\phi_1)\Lambda(\phi_2)=\Lambda(\phi_1+\phi_2)$ from the addition formulas for $\cosh$ and $\sinh$ (a warm-up for rapidity in Module 03).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Compute $G/c^2$ and $GM_\odot/c^2$ ($M_\odot=1.989\times10^{30}$ kg).  
   *Answer:* $G/c^2=7.426\times10^{-28}\ \mathrm{m\,kg^{-1}}$ and $GM_\odot/c^2=1476.7$ m, so the Schwarzschild radius of the Sun is $2.95$ km.
2. Express $1\ \mathrm{GeV}/c^2$ in kg.  
   *Answer:* $1.783\times10^{-27}$ kg.
3. Show that $\Lambda(\phi)$ has $\det=\cosh^2\phi-\sinh^2\phi=1$, and compose $\phi_1=0.5$, $\phi_2=0.7$.  
   *Answer:* The product is $\Lambda(1.2)$ because $\cosh(a+b)=\cosh a\cosh b+\sinh a\sinh b$ and likewise for $\sinh$.
4. Let $\eta=\mathrm{diag}(-1,1,1,1)$. What are $\eta^2$, $\det\eta$, and the eigenvalues?  
   *Answer:* $\eta^2=I$, $\det\eta=-1$, eigenvalues $-1,1,1,1$.
5. In $A^{\mu}{}_{\nu}B^{\nu}=C^\mu$ which indices are free? How many equations does it represent?  
   *Answer:* $\mu$ is free ($4$ equations), $\nu$ is a dummy index summed over.

## Pitfalls

- Signature: Schutz and Carroll use $(-,+,+,+)$; Jackson's chapter 11 and your EM guide may use $(+,-,-,-)$. Convert explicitly when moving between books.
- Dropping $c$ and then forgetting to restore it: always re-insert factors of $c$ by dimensional analysis at the end of a calculation.
- Treating $x^\mu$ as a vector in general; it is only a vector in Cartesian-like (inertial) coordinates.

## Gate questions

1. Convert a quantity from SI to geometrized units without a table.
2. Explain what a free index is, and why it must match on both sides of an equation.
3. State the signature and the reason it matters for the sign of the interval.

## One-page cheat sheet contents

The two postulates; conversion factors ($1\ \mathrm{s}=3\times10^8$ m, $G/c^2$, $GM_\odot/c^2=1.477$ km); index conventions; the $\Lambda(\phi)$ composition law; the signature.

## Connections to your other guides

EM guide Module 13 (special relativity kinematics) covers the same ground in Jackson's convention; mechanics guide Module 13 (relativistic mechanics).
