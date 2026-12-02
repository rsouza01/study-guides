# Module 04: Vectors, the four-velocity and the scalar product (Part I)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §2.1 to 2.3  
**Second voice:** Carroll §1.4 (pp. 15 to 18)  
**Time:** 1 week (3 sessions).

## Why this matters

Schutz defines a four-vector as a geometric object (an arrow in spacetime, a displacement) **independent of any coordinates**, with components that transform by the Lorentz matrix. This is the first step towards Part III: *vectors are not triples of numbers; they are objects, and components are bookkeeping.* The four-velocity $U^\alpha$ (unit tangent to a worldline) and the scalar product give the invariants (proper time, rest mass) that replace the three-dimensional intuition of Newtonian mechanics.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Boost $A=(5,-1,0,1)$ to a frame moving at $v=0.6$ along $x$ and verify that $A\cdot A$ is unchanged.
2. Compute the four-velocity of a particle moving at speed $v$ along $x$ and verify $U\cdot U=-1$.
3. Explain why the components of $\mathbf{e}_{\bar\alpha}$ transform with the inverse matrix.
4. Prove that a timelike vector cannot be orthogonal to a null vector.

## Prerequisites

Module 03 (Lorentz matrix, rapidity).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §2.1 (definition of a vector) | 33 to 36 | 51 to 54 |
| Schutz, *A First Course in GR* (2nd ed.) | §2.2 (vector algebra) | 36 to 41 | 54 to 59 |
| Schutz, *A First Course in GR* (2nd ed.) | §2.3 (the four-velocity) | 41 to 42 | 59 to 60 |
| Carroll, *Spacetime and Geometry* | §1.4 (vectors) | 15 to 18 | 30 to 33 |

## Topic checklist

- A vector as a geometric object: the displacement between two events; its components $A^\alpha$ in an observer's basis $\{\mathbf e_\alpha\}$.
- Transformation of components, $A^{\bar\alpha}=\Lambda^{\bar\alpha}{}_\beta A^\beta$, and of basis vectors, $\mathbf e_{\bar\alpha}=\Lambda^\beta{}_{\bar\alpha}\mathbf e_\beta$ (the inverse matrix).
- Vector algebra: addition, scalar multiplication, linear independence, the zero vector is zero in all frames.
- The scalar product $\mathbf A\cdot\mathbf B=\eta_{\alpha\beta}A^\alpha B^\beta$ and the classification of vectors as timelike, spacelike, null.
- Four-velocity $\mathbf U=d\mathbf x/d\tau$, $\mathbf U\cdot\mathbf U=-1$, components $(\gamma,\gamma\mathbf v)$.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 2 (printed p. 50): **1, 2, 4, 8, 12, 14, 15.**
- **Core (complete the module):** Schutz Ch. 2: **5, 6, 7, 9, 10, 11, 13, 16, 17, 18.**
- **Stretch:** Carroll Ch. 1: **7** (tensor and vector contraction practice).
- **Skip on the first pass:** Schutz Ch. 2 exercise 3 (routine proof); exercise 35 until Module 05.

## Derive from scratch (book closed)

1. The transformation law for basis vectors from the invariance of $\mathbf A$ (Ex. 7 and 10).
2. Components of the four-velocity from $\mathbf U=d\mathbf x/d\tau$ and $d\tau=dt/\gamma$.
3. Why $\mathbf U\cdot\mathbf U=-1$ for every worldline (Ex. 17).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Boost $A=(5,-1,0,1)$ by $v=0.6$ along $x$.  
   *Answer:* $\bar A=(\gamma(5+0.6),\gamma(-1-3),0,1)=(7,-5,0,1)$; $A\cdot A=-25+1+1=-23$ in both frames.
2. Four-velocity at $v=0.6$ along $x$.  
   *Answer:* $U=(1.25,0.75,0,0)$ and $U\cdot U=-1.5625+0.5625=-1$.
3. Is $(1,1,0,0)$ orthogonal to $(0,1,1,0)$? Classify both.  
   *Answer:* $A\cdot B=0\cdot(-1)+1\cdot1=1\neq0$: not orthogonal. $(1,1,0,0)$ is null; $(0,1,1,0)$ is spacelike.
4. Show that the sum of two orthogonal spacelike vectors is spacelike.  
   *Answer:* $(A+B)^2=A^2+B^2+2A\cdot B=A^2+B^2>0$.
5. If $\mathbf U\cdot\mathbf A=0$ for a four-velocity $\mathbf U$, what does $\mathbf A$ look like in the rest frame of $\mathbf U$?  
   *Answer:* $A^0=0$: purely spatial.

## Pitfalls

- Transforming basis vectors with $\Lambda$ instead of $\Lambda^{-1}$: components and basis go in opposite ways, so that the vector itself is invariant.
- Calling $x^\alpha$ a vector in non-inertial coordinates (only displacements are).
- Dropping the minus sign in $\mathbf A\cdot\mathbf A=-(A^0)^2+\dots$.

## Gate questions

1. Explain in words what it means for a vector to be coordinate-independent.
2. Derive $\mathbf U\cdot\mathbf U=-1$ and the components of $\mathbf U$.
3. Transform a vector between two frames and verify the invariant norm.

## One-page cheat sheet contents

Transformation laws for components and basis; the scalar product; the four-velocity and its invariants.

## Connections to your other guides

EM guide Module 13 and 15 (four-vectors, $k^\mu$, $A^\mu$); mechanics guide Module 13.
