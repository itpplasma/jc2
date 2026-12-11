# Output degrees on every affine line are proportional to the total degrees

2026-12-11. AUTHOR CANDIDATE, not independently reviewed. Completes the
discriminant attempt recorded in PLAN.md on 11 December.

Let F=(P,Q) have constant Jacobian κ≠0 and μ>1, and write
deg P : deg Q = r : s in lowest terms.

**Claim.** For every affine line L there is an integer k_L ≥ 1 with

$$
  (\deg P|_L,\ \deg Q|_L) = k_L\,(r,s).                         \tag{1}
$$

In particular deg_u P : deg_u Q = r : s in every coordinate system, and on
v = c the degree loss deg_u Q − deg Q|_{v=c} is a multiple of s.

**Proof.** Choose affine coordinates u,w with L = {w=0} and give u,w the
weights 1,t with t ≤ 1.

1. By B13 both restrictions to L have degree at least 2, so
   deg_t G ≥ deg G|_L ≥ 2 for G = P,Q and all t ≤ 1.
2. The t-leading part of {P,Q}=κ has weight deg_t P + deg_t Q − 1 − t ≥ 2 > 0.
   Hence the t-leading forms P_t, Q_t have zero bracket and are algebraically
   dependent.
3. For all but finitely many t both leading forms are monomials. Dependent
   monomials have proportional exponent vectors, so
   deg_t P / deg_t Q is the ratio of two lattice vectors from a finite set.
4. deg_t P and deg_t Q are continuous and positive on (−∞,1]. Their ratio is
   continuous with finitely many values, hence constant.
5. At t=1 the ratio is r:s. As t→−∞ the leading monomial of G is
   u^{deg G|_L}, so the ratio is deg P|_L : deg Q|_L. At t=0 it is
   deg_u P : deg_u Q. ∎

The same face-by-face argument shows that every factor of every leading
form h on a face with t<0 contributes a multiple of s to the loss in (1). So
the suggested per-root test holds automatically.

## Test on genuine automorphisms

`check.py` composes two shears with random affine maps (degrees 2 to 9) and
restricts to 180 lines, 72 of them with a degree drop, including lines
parallel to the linear factors of the top form. Equation (1) held on all lines
where both restrictions are nonconstant with degree sum at least 2.

## Verdict

(1) uses only the Jacobian identity and nonconstant restrictions. Genuine
automorphisms therefore satisfy it on every such line. It is an automatic
identity and removes no hypothetical Keller source. The discriminant of the
forced coordinate v over ℂ(P,Q) reproduces the genus formula and leaves the
collision term free. Both arrows are parked. Reopening needs profile data that
fixes r:s together with the boundary orders of v−c, which no recorded profile
supplies.
