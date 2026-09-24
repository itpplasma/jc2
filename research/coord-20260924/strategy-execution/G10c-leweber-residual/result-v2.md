# G10c v2 — Canonical coefficients and the Le–Weber E/D residual

24 September 2026. **Repaired author result; conditional input; new review requested; no status promotion.**

This v2 repairs the v1 full-normalizer ledger after the independent REPAIR
review. The v1 files and review are retained unchanged. The correction is to
count the common strong D once among actual missing primes: regularity and
nonconstancy of both target coordinates put its generic image in the affine
target curve locus. The revised scalar ledger is still only formal; no global
normalizer or source realization is claimed.

## Claim and disposition

Assume the G10b residual profile for an actual polynomial Keller pair is
available, pending its fresh review: a target-polar P-dicritical divisor E
has P nonconstant, Q pole order q, a G09 failure, and is a one-vertex,
noncritical P-bamboo; a distinct strongly non-equisingular P-dicritical D is
Q-dicritical, with both restriction degrees at least two.

On one common blowup model, write `k_C=ord_C(dP wedge dQ)`. The exact
additional restrictions are

* at E, with `alpha=-v_E(x)`, `beta=-v_E(y)`, `M=max(alpha,beta)`,
  `delta=q-M`,
  `k_E=-q-1`, `v_E((P_x,P_y))=delta`, and
  `v_E(P_y)=q-alpha`, `v_E(P_x)=q-beta`;
* the reviewed `xy` floor gives `0<delta<=min(alpha,beta)`, hence
  `q>=M+1>=2` and `k_E<=-M-2<=-3`;
* the noncritical map `P|E:P^1->P^1` has degree one. Therefore E contributes
  exactly q to G08's generic P-fibre Q-pole degree, and `mu>=q`;
* at D, `k_D>=0`, since P and Q are both regular at its generic point. In the
  actual-source profile, this makes D an actual missing-prime divisor: its
  valuation is centered on an affine target curve, not at target infinity.
  For generic P-fibres transverse to D, `k_D` is the vanishing order of the
  derivative of Q along that fibre at each of the `deg(P|D)` points.

These are stronger source-side restrictions than the Le–Weber case labels
alone. They do **not** rule out coexistence: the canonical recurrence permits
a negative coefficient on the polar singleton E and a nonnegative coefficient
on the separate common strong D. G08's full-normalizer identities leave a
compatible signed degree ledger. The data below are compactification-level
controls, not a globally glued rational map, actual finite normalizer, or
polynomial Keller source.

## Primary-source scope

I checked the local primary PDF `literature/le-weber-1994.pdf` directly:
printed pp. 376–377 for the minimal compactification and bamboo definition,
pp. 378–379 for the proposition and Main Theorem, and p. 380 for the
canonical-divisor proposition and corollary. The paper says that
`div(dphi wedge dpsi)` is supported at infinity and that its coefficients are
computed by the blowup sequence. Its corollary excludes a *strong*
P-dicritical with negative coefficient, or one with positive coefficient and
P-restriction degree one. E is not strong in the residual profile. D is
strong and common, so its coefficient is nonnegative; the corollary does not
exclude it when both degrees are at least two. The Main Theorem leaves exactly
the relevant common-dicritical cases untreated.

The G10b application is used here only as a conditional profile. Its attached
scoped review is not treated as promotion of that adapter or of G09.

## Exact coefficient calculations

At the generic point of E choose a normal coordinate s and a parameter t on E.
Since `P=p_0(t)+O(s)` with `p'_0` not identically zero and
`Q=s^(-q)h(s,t)`, `h(0,t)!=0`, the leading term of `dP wedge dQ` has order
`-q-1`. The other wedge term has order at least `-q`, so cancellation cannot
change it. Thus

```text
k_E = -q-1.
```

For both source coordinates polar, the G10 derivation gives
`v_E(P_y)=q-alpha` and `v_E(P_x)=q-beta`. Their minimum is
`q-M=delta>0`. Since `P|E` is nonconstant, E is a P-dicritical P1. The
G10b survivor is noncritical for the compactified P-map on E; in
characteristic zero an unramified P1-to-P1 map has degree one.

At D, both compactified target functions are regular at the generic point.
Their differentials are regular there, so `k_D>=0`. If the residual profile
comes from the stated actual Keller source, the valuation center is the curve
`(P|D,Q|D)` in the finite affine target, hence D is an actual missing prime
for the finite normalizer. This classification is source-global; the local
model below illustrates it but does not prove global realization. In local coordinates
`(s,t)` with D given by `s=0`, write
`P=p_0(t)+O(s)`, `Q=q_0(t)+O(s)`. If `p'_0(t)` is generically nonzero, then
on `P=lambda` the normal derivative of Q has order exactly `k_D` at each
generic intersection with D. This is a ramification statement, not a degree
one restriction. Neither `deg(P|D)>=2` nor `deg(Q|D)>=2` determines `k_D`.

On a point blowup of the common model, the coefficient recurrence is

```text
smooth point on C: k_new=k_C+1
crossing C1 cap C2: k_new=k_C1+k_C2+1.
```

It has no term coupling coefficients on disjoint branches. The starting
coefficient on the original line at infinity is `-3` for `dx wedge dy`.

## A branchwise blowup and local-equation control

This control records compatible local data on two branches of one blowup tree.
It is not an asserted global pair.

For E, blow up a smooth point of the line at infinity L, then the crossings
`L cap A` and `L cap B`, then a smooth basepoint on the resulting component C.
Mark L,A,B,C as P-polar and E as the final P-dicritical twig. The coefficient
and source-coordinate pole orders propagate as follows:

| Component | Creation | `k` | `(-v(x),-v(y))` |
|---|---|---:|---:|
| L | original line at infinity | -3 | (1,1) |
| A | smooth point of L | -2 | (1,1) |
| B | crossing L cap A | -4 | (2,2) |
| C | crossing L cap B | -6 | (3,3) |
| E | smooth basepoint on C | -5 | (3,3) |

For example, in coordinates `u=T/X`, `v=Y/X-1` at `[1:1:0]`, the successive
charts give `u=s^3(d_0+s t)`, `v=s` at E. Then

```text
x = 1/(s^3(d_0+s t)),       y = (1+s)/(s^3(d_0+s t)),
dx wedge dy = s^(-5)(d_0+s t)^(-3) ds wedge dt.
```

Thus `alpha=beta=3`, `k_E=-5`. There is no local full-Jacobian obstruction to
the residual orders: set `P=t+3s^4t^5/d_0^4`. In coordinates `(s,w=P)`, the
coefficient of `dx wedge dy` has zero `s^(-1)` residue: the `15t^4d_0^(-7)
s^(-1)` term is cancelled by the `s^4 P_t` correction. It therefore has a
meromorphic primitive Q satisfying `dP wedge dQ=dx wedge dy`, with leading
term `d_0^(-3)s^(-4)/4`. Hence `q=4`, `M=3`, `delta=1`, and the gradient
orders are both one. P restricts to `t` on E and is noncritical there. This
is a local meromorphic compactification control only; it asserts no global
polynomial P,Q.

For the scalar ledger below, a disjoint Q-polar branch E' can be taken as a
symmetric copy of this blowup branch, with P and Q exchanged and orientation
chosen so `dP wedge dQ=dx wedge dy`. It has `p_E'=4`, `d_Q(E')=1`, and a
generic linear source pole of order three. This specifies only the branchwise
valuation/degree data needed by the ledger, not a common global pair.

For D, use a separate branch over `[1:0:0]`. Four successive free blowups at
the zero of the y-residue give `x=s^(-1)`, `y=s^3t` and `k_D=1` (the sequence
of coefficients is `-3,-2,-1,0,1`). The local maps

```text
P=t^2+s^2,       Q=t^2+s^2-t/2
```

satisfy `dP wedge dQ=-s ds wedge dt=dx wedge dy`. On D, `P=t^2` and
`Q=t^2-t/2`, both degree two. P has a surface critical point at `(s,t)=(0,0)`
on D, so D is strongly non-equisingular; Q is also critical on D at
`(0,1/4)`. The Jacobian is nonzero off the boundary `s=0`. The positive
coefficient `k_D=1` is allowed by Le–Weber's corollary because the restriction
degrees are not one. More specifically, `P-Q=t/2`, so the restriction maps D
birationally onto the affine parabola parametrized by `(t^2,t^2-t/2)`; its
residue degree is `f_D=1`. The local surface map is the finite double cover
`t=2(P-Q)`, `s^2=P-4(P-Q)^2`, branched along D. Thus its generic normal
index is `e_D=2`, matching `k_D=e_D-1=1`; the local degree at each point of
this smooth branch is 2, so its local Euler excess is zero. A generic source
linear form has pole order `m_D=1` because `x=s^(-1)` and `y=s^3t`; the
restriction degrees are `n_P(D)=n_Q(D)=2`. These checks establish geometric
consistency of D's corrected labels with this local branch. They do not glue
this branch to E, E', or a polynomial source.

These independent branches show why the canonical divisor formula itself
does not couple the required signs. Their local maps and valuations are not
claimed to glue to one rational map on the entire surface.

## Full-normalizer ledger and remaining freedom

G08 must retain all target-polar divisors and actual missing primes. The
following integer ledger satisfies its displayed identities while keeping
the roles separate:

| Data | Choice |
|---|---|
| `H_P` | E only: `q_E=4`, `d_P(E)=1`, generic linear pole `m_E=3`, `u_E=-1` |
| `H_Q` | a disjoint symmetric Q-dicritical E': `p_E'=4`, `d_Q(E')=1`, `m_E'=3`, `u_E'=-1` |
| common strong D | `d_P(D)=d_Q(D)=2`, `k_D=1`; D is in neither target-polar set and is counted once as a missing prime below |
| actual missing primes | D: `e=2,f=1,m=1,n_P=n_Q=2`; one Z: `e=f=m=n_P=n_Q=1`; zero Euler excess stipulated for both |
| normalizer degree | `mu=1+e_D+e_Z=1+2+1=4` |
| source-coordinate degrees | `deg_z P=deg_z Q=(mu+u_E d_P(E))+(2+1)=(4-1)+3=6` (symmetrically for Q) |

The target-polar pole identities read `sum_H_P q_C d_P(C)=4=mu` and
`sum_H_Q p_C d_Q(C)=4=mu`. In the full signed source-degree identity, each
polar contribution is `mu+u_E d_P(E)=4-1=3`; the actual missing-prime
contribution is `m_D f_D n_P(D)+m_Z f_Z n_P(Z)=2+1=3`, giving degree six.
The Q identity is symmetric. The Euler budget is `1+e_D+e_Z=4`; the local
excess terms are set to zero. D appears exactly once among actual missing
primes and in neither polar set. Its two restriction degrees do not enter the
target-polar pole sums. The D branch above supports its listed local labels;
the additional Z labels and simultaneous realization of all branches remain
formal ledger data, not an existence claim. None of the cited scalar
identities adds a D-term to E's target-polar contribution.

This is a scoped no-go for exclusion by the cited coefficient, gradient, and
full-normalizer scalar identities alone: after correctly counting D as a
missing prime, the formal ledger remains arithmetically consistent, and D's
local branch labels are geometrically consistent with its displayed map. It
is not an admission theorem for the source profile or a counterexample. The
remaining gap is global realization of the corrected ledger, including the
additional Z branch and its simultaneous compatibility with E and E'.

## Provenance

Base: `baabf6758a012b6841e4b931ce729b1131c8a92f`. Primary PDF:
`literature/le-weber-1994.pdf`, SHA256
`a12ff5c987b2a9a6993959a610ef64b9f7cb30345773d815e8bd9854f9b93d82`.
The v1 packet and its REPAIR review remain unchanged. This v2 does not edit
PLAN, proof graph, registry, route ledger, or G10b.
