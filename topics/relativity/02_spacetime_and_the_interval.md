# Module 02: Spacetime diagrams and the invariant interval (Part I)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §1.4 to 1.7  
**Second voice:** Carroll §1.2 (pp. 3 to 12)  
**Time:** 1 to 2 weeks (3 to 4 sessions).

## Why this matters

The whole of relativity, special and general, rests on one idea: **the interval $\Delta s^2=-\Delta t^2+\Delta x^2+\Delta y^2+\Delta z^2$ is the same for all inertial observers.** Schutz derives this from the two postulates (§1.6), then uses spacetime diagrams (§1.4 to 1.5) and invariant hyperbolae (§1.7) to read off simultaneity, causality and the geometry of the light cone. Drawing the diagrams is not decoration: it is how you will later think about horizons, geodesics and causal structure (Part III).

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Events $A=(0,0,0,0)$ and $B=(5,3,0,0)$ (metres): compute $\Delta s^2$, classify the separation and give the proper time.
2. Draw the $\bar t$ and $\bar x$ axes of an observer moving at $v=0.5$ relative to $O$, and the locus $\Delta s^2=-1\ \mathrm{m}^2$.
3. Why does linearity of the coordinate transformation follow from homogeneity of spacetime?
4. Show that two events with $\Delta s^2>0$ can be simultaneous in some frame.

## Prerequisites

Module 01. Complete the diagnostic of the EM guide's Module 13 if you have not: it should be effortless.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §1.4 to 1.5 (spacetime diagrams; constructing another observer's coordinates) | 5 to 9 | 23 to 27 |
| Schutz, *A First Course in GR* (2nd ed.) | §1.6 (invariance of the interval) | 9 to 14 | 27 to 32 |
| Schutz, *A First Course in GR* (2nd ed.) | §1.7 (invariant hyperbolae) | 14 to 17 | 32 to 35 |
| Carroll, *Spacetime and Geometry* | §1.2 (space and time, separately and together) | 3 to 12 | 18 to 27 |

## Topic checklist

- Events, worldlines, the light cone; the diagram of $O$ and the construction of $\bar t$ and $\bar x$ axes for $\bar O$ with calibration by invariant hyperbolae.
- The invariance of $\Delta s^2$: Schutz's two-step proof (null intervals first, then the general case via linearity), including why $M_{\alpha\beta}$ may be taken symmetric.
- Timelike, spacelike, null separations; proper time as the interval along a timelike worldline.
- Relativity of simultaneity from the diagram; the causal structure of the cone.
- Invariant hyperbolae $-t^2+x^2=\pm a^2$ and their asymptotes $t=\pm x$.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 1: **3, 5, 6, 8, 10, 11.** (Do 3 with a ruler: all twelve parts.)
- **Core (complete the module):** Schutz Ch. 1: **7, 9.**
- **Stretch:** Carroll Ch. 1: **1** (a Lorentz transformation in a different parametrisation), **3** (events seen in different orders by different observers).
- **Skip on the first pass:** Ch. 1 exercise 1 and 2 were done in Module 01.

## Derive from scratch (book closed)

1. Schutz's proof that $\Delta s^2$ is invariant: from the null case $\Delta s^2=0\Leftrightarrow\Delta\bar s^2=0$ and linearity to $\Delta\bar s^2=k\Delta s^2$ with $k=1$ (§1.6, exercises 6 to 8).
2. Why $M_{\alpha\beta}$ contributes only through its symmetric part (exercise 6).
3. The asymptotes of the invariant hyperbolae (exercise 11).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. $A=(0,0,0,0)$ and $B=(5,3,0,0)$ m.  
   *Answer:* $\Delta s^2=-25+9=-16\ \mathrm{m}^2$: timelike; proper time $4$ m (so a clock moving from $A$ to $B$ ticks $4$ m of time, $v=0.6$).
2. Events at $(0,0,0,0)$ and $(2,5,0,0)$: classify. Find the speed of the frame in which they are simultaneous.  
   *Answer:* $\Delta s^2=-4+25=21>0$: spacelike. Simultaneous in a frame with $v=\Delta t/\Delta x=0.4$.
3. A photon is emitted at $(0,0)$ and absorbed at $(3,3)$; compute $\Delta s^2$.  
   *Answer:* $0$: null separation.
4. On the invariant hyperbola $-t^2+x^2=-1\ \mathrm{m}^2$, where does it cross the $t$ axis? What is the slope $dt/dx$ at $t=\sqrt2$, and what does it mean?  
   *Answer:* It crosses at $t=1$ m. At $t=\sqrt2$: $x=1$ and $dt/dx=x/t=1/\sqrt2$: the tangent is the line of simultaneity of the frame with $v=1/\sqrt2\approx0.707$ (this is exactly the tool Schutz uses in §1.8).

## Pitfalls

- Using the Euclidean formula for distance in the diagram: the interval has a minus sign, so ruler-length on the page means nothing; use the hyperbolae to calibrate.
- Treating the $\bar t$ axis as perpendicular to $\bar x$ in the page sense: they are symmetric about the $45^\circ$ line instead.
- Forgetting that the invariance proof needs *homogeneity* (linearity), not just the null-cone statement.

## Gate questions

1. Prove the invariance of the interval (Schutz §1.6) from scratch.
2. Draw the diagram of $O$ and $\bar O$ with calibration marks and read off a case of relativity of simultaneity.
3. State what is invariant and what is frame-dependent: interval, time difference, length, simultaneity.

## One-page cheat sheet contents

The interval and its classification; the light-cone picture; invariant hyperbolae; the two-step proof outline.

## Connections to your other guides

EM guide Module 13 (the same material in Jackson's notation); Module 14 uses the interval to introduce the Lorentz group.
