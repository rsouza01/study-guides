# Module 01, Block C: check exercises

Self-check for Block C (Lagrange multipliers and the Gaussian integral). Notes, books, your cheat sheet and a calculator or CAS are all fair game. Write the system of equations yourself first; the machine may solve it.

## Read first

- Stewart 14.8, Lagrange Multipliers. Start with the tangent-gradient argument: at a constrained extremum the level curve of $`f`$ is tangent to the constraint curve, so $`\nabla f=\lambda\,\nabla g`$.
- Boas 4.9 (p. 214), Lagrange multipliers, as a second view.
- Stewart 15.3 for the polar-coordinates evaluation used in exercise 6.

**Notation:** the constraint is written $`g(x,y)=0`$ or $`g(x,y)=c`$, and the multiplier $`\lambda`$ is defined by $`\nabla f=\lambda\,\nabla g`$. For a problem with one constraint in two variables you get three equations in three unknowns: $`\partial_x f=\lambda\,\partial_x g`$, $`\partial_y f=\lambda\,\partial_y g`$ and the constraint itself.

## Setting up and solving

1. Find the point of the circle $`x^2+y^2=1`$ nearest to $`(2,1)`$, and its distance from $`(2,1)`$. Minimize the squared distance $`f=(x-2)^2+(y-1)^2`$. Then find the point of the circle farthest from $`(2,1)`$. This is the same problem as skip-test item 4 and E5 of the old list.

2. Maximize $`f=xy`$ subject to $`x+y=c`$, with $`c>0`$, using a multiplier. Call the maximum value $`f^*(c)`$. Compute $`\mathrm{d}f^*/\mathrm{d}c`$ and compare it with $`\lambda`$. In words: what does $`\lambda`$ measure?

3. Find the maximum and minimum of $`f=x+2y`$ on the ellipse $`\frac{x^2}{4}+y^2=1`$. Say which point gives which, and check by sketching the line $`x+2y=\text{const}`$ touching the ellipse.

4. Find all points where $`f=x^2+y^2`$ has a critical value on the hyperbola $`xy=1`$. Show that one of the two signs of $`\lambda`$ gives no solution. Then show that $`f`$ has no maximum on the curve, for instance with the parametrization $`x=t`$, $`y=1/t`$. What does this tell you about a critical point found by the method?

## The geometry, in your own words

5. (Optional, old D5.) Show that at a constrained extremum $`\nabla f`$ and $`\nabla g`$ are parallel. Use a parametrization $`\mathbf r(s)`$ of the constraint curve through the point, and think about what $`f`$ does along the curve and what $`g`$ does along the curve. Add a sketch of the constraint curve with two level curves of $`f`$, one crossing it and one touching it.

## Gaussian integral (Stewart 15.3)

6. Let $`I=\int_{-\infty}^{\infty}e^{-x^2}\,dx`$. Write $`I^2`$ as a double integral over the plane and evaluate it in polar coordinates to show $`I=\sqrt\pi`$. Then deduce $`\int_{-\infty}^{\infty}e^{-ax^2}\,dx=\sqrt{\pi/a}`$ for $`a>0`$. Where did the Jacobian $`r`$ from Block A show up?

## Done when

- You can explain why $`\nabla f`$ and $`\nabla g`$ are parallel at a constrained extremum, with a sketch of the two curves (exercise 5).
- For a given problem you can write the system $`\nabla f=\lambda\,\nabla g`$ plus the constraint, and say how many equations and unknowns it has.
- You can say what $`\lambda`$ measures, in words (exercise 2).
- You know that the method finds critical points, and you can say what else to check before calling one a maximum or a minimum (exercise 4).

## Expected results

<details>
<summary>Open only after you have tried</summary>

1. Nearest point $`(2,1)/\sqrt5`$, at distance $`\sqrt5-1`$. Farthest point $`-(2,1)/\sqrt5`$, at distance $`\sqrt5+1`$.
2. $`x=y=\lambda=c/2`$, so $`f^*(c)=c^2/4`$ and $`\mathrm{d}f^*/\mathrm{d}c=c/2=\lambda`$. The multiplier is the rate at which the optimal value changes when the constraint constant changes.
3. $`\lambda=\pm\sqrt2`$. Maximum $`2\sqrt2`$ at $`(\sqrt2,\,1/\sqrt2)`$ and minimum $`-2\sqrt2`$ at $`(-\sqrt2,\,-1/\sqrt2)`$.
4. $`\lambda=2`$ gives $`x=y`$ and the points $`(1,1)`$ and $`(-1,-1)`$, where $`f=2`$. The sign $`\lambda=-2`$ gives $`y=-x`$, which contradicts $`xy=1`$. On the curve $`f=t^2+1/t^2`$ grows without bound, so $`f=2`$ is the minimum and there is no maximum. The curve is not closed and bounded, so nothing guarantees a maximum exists.
5. Along the curve $`h(s)=f(\mathbf r(s))`$ has $`h'=0`$ at an extremum, so $`\nabla f\cdot\mathbf r'=0`$. Also $`g`$ is constant along the curve, so $`\nabla g\cdot\mathbf r'=0`$. In two dimensions both gradients are perpendicular to the same tangent direction, so they are parallel.
6. $`I^2=\int\!\!\int e^{-(x^2+y^2)}\,dx\,dy=\int_0^{2\pi}\!\int_0^\infty e^{-r^2}\,r\,dr\,d\theta=\pi`$, so $`I=\sqrt\pi`$. Substituting $`u=\sqrt a\,x`$ gives $`\sqrt{\pi/a}`$. The extra factor $`r`$ is the Jacobian of polar coordinates.

</details>

## Progress

- [ ] 1
- [ ] 2
- [ ] 3
- [ ] 4
- [ ] 5
- [ ] 6
