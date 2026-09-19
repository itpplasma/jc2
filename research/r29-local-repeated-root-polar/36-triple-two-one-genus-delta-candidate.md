# R29 note 36 — `[3,2,1]` simple-zero genus/delta candidate

19 September 2026. **AUTHOR-PROOF candidate; independent review pending.**
This is a proposed exclusion of the remaining simple-zero double-root
allocations in the fixed normalized packet-13 `q=3, ell=0, r=2` source.
It does not promote any evidence or assert unrestricted JC2. The source
context was read at main `3c620c798ff48ac4b70d2dff01e4d3830d65cf54`.
Companion algebraic replay: `check_triple_root_3_2_1_genus_delta_candidate.py`.

## Candidate and first gap

FULL-SCOPE GOAL: exclude a critical-point-free source in the two remaining
`[3,2,1]` allocations `(ord_a B,ord_c B)=(0,1),(1,1)`, conditional on the
packet-13 source reconstruction and its 24-unit opposite-face polar budget.

ESTABLISHED INPUTS: `A0=(u-a)^3(u-c)^2(u-d)`,
`h=c-a`, `q=d-c`, `h*q*(h+q)!=0`,
`B(c+t)=m*t+b*t^2`, `m!=0`, `lambda!=0`. The reviewed first-band rules give
`I_a=2` if `m!=b*h` and `I_a=3` if `m=b*h`; `I_d=0`.

FIRST OPEN STEP: independent audit of the genus/delta argument below. No
additional mathematical hypothesis is knowingly omitted. The proof uses the
submersion hypothesis in its reducedness and component-count steps; it does
not assert an unconditional contact cap for arbitrary sources.

FAILURE CRITERION: a reduced fiber in this literal family, under the assumed
submersion condition, with either a horizontal component missed below, more
than two branches at `(s,u)=(infinity,infinity)`, or a failure of the stated
critical-value/delta identity would defeat the argument. Merely finding a
long-contact source with affine critical points would not do so.

## 1. One fiber chosen by the critical value

Retain the literal packet-13 bands, using global coefficient names here:

```text
Psi(s,u)=A0(u)+s*B0(u)+s^2*C0(u)+s^3*D0(u)+s^4*E0(u),
A0=u^6+a5*u^5+a4*u^4+a3*u^3+a2*u^2+a1*u+a0,
B0=b0+b1*u+b2*u^2,
C0=c0+c1*u+c2*u^2-2*a4*u^3-2*a5*u^4-2*u^5,
D0=d0-b2*u,
E0=u^4+a5*u^3+a4*u^2-(c2+a3)*u-(c1+a2),
P(x,y)=x^4*Psi(1/x,y),  lambda=b1+d0.
```

Assume for contradiction that `P` has no affine critical point. At the
double root let `u=c+t(s)` be the unique formal critical graph
`Psi_u=0`, `t(0)=0`; its existence uses
`Psi_uu(0,c)=-2*h^3*q!=0`. Put

```text
phi(s)=Psi(s,c+t(s)),  K=[s^4]phi(s),
f_K(s,u)=Psi(s,u)-K*s^4.
```

Let `C_K` be the closure of `f_K=0` in `P1_s x P1_u`. This is the closure
of the affine fiber `P=K` after `s=1/x`: neither `P-K` nor `f_K` has a
component on the omitted line. Indeed `P(0,y)-K=E0(y)-K` is monic of
degree four, and `f_K(0,u)=A0(u)` is monic of degree six.

Submersion makes `P-K` reduced, since a repeated factor would divide both
partial derivatives. Localization and the absence of an `s` factor make
`f_K`, and hence `C_K`, reduced as well.

The bidegree is exactly `(4,6)` for every `K`: the `s^4` coefficient is
`E0-K`, monic of degree four, and the `u^6` coefficient is `1`. Its
bihomogenization has no boundary component. The divisor exact sequence
`0 -> O(-4,-6) -> O -> O_C -> 0`, together with
`chi(O(i,j))=(i+1)(j+1)`, gives

```text
p_a(C_K)=15.                                             (1)
```

## 2. The unique point over `u=infinity` has delta six

In the bihomogenization, restriction to `u=infinity` is the fourth power
of the homogeneous coordinate vanishing at `s=infinity`. Thus the only
point there is `p_infinity=(infinity,infinity)`.

Use `X=1/s=x`, `V=1/u=1/y`. Its local equation is

```text
H(X,V)=V^6*(P(X,1/V)-K).
```

Direct substitution of the literal source, without imposing any contact
equation, gives

```text
H(X,X^2)=X^12*(-K+lambda*X+(a1+c0)*X^2+b0*X^3+a0*X^4),
H_V(X,X^2) in X^8*C[X],
H_VV(0,0)=2.                                             (2)
```

The unique `V`-critical graph therefore has
`V_*(X)=X^2+O(X^8)`. Taylor expansion about `V=X^2` shows that replacing
`X^2` by `V_*(X)` changes `H` only by `O(X^16)`. Its critical value is

```text
eta(X)=H(X,V_*(X))=-K*X^12+lambda*X^13+O(X^14).            (3)
```

For completeness, parameter Morse splitting here needs only a unit square
root: subtract the critical graph, factor
`H(X,V_*(X)+z)-eta(X)=z^2*U(X,z)` with `U(0,0)!=0`, and replace `z` by
`z*sqrt(U)`. Thus the completed local curve is `Y^2+eta(X)=0`.

If `K!=0`, its order is 12: two smooth branches with intersection six.
If `K=0`, its order is 13 because `lambda!=0`: one branch of type
`Y^2+X^13=0`, whose delta is six. Consequently

```text
delta_infinity=6,
number of local branches at p_infinity = 2 if K!=0, 1 if K=0.  (4)
```

These assertions also follow directly from the normalizations of
`Y^2+X^12` and `Y^2+X^13`. No division by `lambda` occurs: it is the
nonzero coefficient deciding the order in (3).

## 3. Submersion excludes every horizontal component

A horizontal component `u=alpha` means `P(x,alpha)=K` identically.
Thus `A0(alpha)=0`, so `alpha` is one of `a,c,d`, and `P_x(x,alpha)=0`.
Submersion would require `P_y(x,alpha)` to be a nonzero constant: every
nonconstant complex polynomial in `x` has a zero.

At `d`, the coefficient of `x^4` in `P_y(x,d)` is
`A0'(d)=(h+q)^3*q^2!=0`, which rules this out. At `c`, the coefficient of
`x^3` is `B0'(c)=m!=0`, while the `x^4` coefficient vanishes. At `a`:

- if `m!=b*h`, then `B0(a)=h*(b*h-m)!=0`, so it cannot be a horizontal
  component at all;
- if `m=b*h`, then `B0'(a)=-m!=0` is the `x^3` coefficient of
  `P_y(x,a)`, and the same critical-point contradiction applies.

There is therefore no horizontal component in either allocation.

On the normalization of every remaining projective irreducible component,
`u` is a nonconstant function and hence has a pole. Every component meets
`p_infinity`; distinct global components require distinct local branches
there. If `R` is the number of irreducible components, (4) yields

```text
R<=2, and R=1 when K=0.                                 (5)
```

The normalization exact sequence gives

```text
15 = sum_i genus(C_i^normal) + sum_p delta_p - R + 1.
```

All genera are nonnegative. Subtracting (4), and using (5), gives the
uniform bound needed below:

```text
sum_(p!=p_infinity) delta_p <= 15+2-1-6 = 10.             (6)
```

This use of delta is the finite normalization quotient; its definition
and normalization exact sequence are given in
[Stacks, Section 33.39](https://stacks.math.columbia.edu/tag/0C3Q) and
[Lemma 33.41.2](https://stacks.math.columbia.edu/tag/0C1R). Taking Euler
characteristics gives the displayed genus formula, including reducible
fibers. Irreducibility is not assumed.

## 4. The double-root contact spends delta

On the smooth critical graph,

```text
G(s,c+t(s)) = 4*phi(s)-s*phi'(s)
            = sum_n (4-n)*[s^n]phi(s)*s^n.               (7)
```

Its order is exactly the polar contribution `N=I_c`. The order is finite
under submersion: otherwise `Psi_u` and `4*Psi-s*Psi_s` share the algebraic
component carrying this graph, which meets `s!=0` and supplies affine
critical points. If `N>=5`, (7), `phi(0)=0`, and the definition of `K`
give

```text
phi(s)-K*s^4 = s^N*unit.                                (8)
```

Parameter Morse splitting at `(0,c)` is valid because
`Psi_uu(0,c)!=0`. It identifies the completed local fiber with
`T^2+s^N=0`. For even `N=2j` this has two smooth branches meeting to
order `j`; for odd `N=2j+1` its normalization quotient has basis given
by the `j` odd gaps of the semigroup `<2,2j+1>`. In both cases

```text
delta_(0,c)=floor(I_c/2).                               (9)
```

On the shared allocation `m=b*h`, put `v=u-a`. The quadratic part of
`f_K` at `(0,a)` is

```text
s*(B0'(a)*v+C0(a)*s),   B0'(a)=-m!=0.
```

Its two tangent lines are distinct, independent of `C0(a)` and `K`.
This is an ordinary node, so

```text
delta_(0,a)=1  on m=b*h.                                (10)
```

## 5. Contradiction with the fixed polar budget

Under submersion the 24-unit budget requires `I_a+I_c=24`, since `I_d=0`.

- On `m!=b*h`, `I_a=2` requires `I_c>=22`. Equation (9) then contributes
  at least 11 away from `p_infinity`, contradicting (6).
- On `m=b*h`, `I_a=3` requires `I_c>=21`. Equations (9)-(10) contribute
  at least `10+1=11` away from `p_infinity`, again contradicting (6).

Thus the proposed argument excludes both remaining simple-zero allocations
in the stated fixed cell. It treats `H5=0` and `H5!=0` simultaneously,
without using any `C2` pivot, large contact numerator, norm, or saturation.
It does not infer emptiness from any gcd. The factors `h+q` and `lambda`
remain nonzero hypotheses and are never divided out.

## Verification and next action

The checker reconstructs the full source independently of the long-contact
checkers, verifies the exact identities (2), and replays the corner critical
value on dense rational samples for both `K` strata. It also checks the
position-honest derivative and node identities. These computations support
the algebra; they do not independently prove the normalization or component
arguments.

Exact next action: freeze this note and checker with the base commit and
patch digest, then obtain independent Luna review of (i) the compactified
fiber/component/genus argument and (ii) both local delta calculations and
the literal packet-13 crosswalk. Promotion belongs to the coordinator.
No further `g_n` expansion is needed if this candidate passes those scopes.
