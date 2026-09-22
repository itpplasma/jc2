# Independent Luna audit of the frozen P1-CJ Jacobian packet

22 September 2026. This is an independent proof audit. It changes no
author file, `PLAN.md`, graph, ledger, index, commit, or remote ref.

## Frozen input and transitive provenance

The requested base is `30808f8615ca57143d7bc2371072a64bf546c833`. The two
author bytes audited here are:

```text
02-result.md       52edd979594ed404f311e0fc04d2e23608b6fb672e81cdd1f845f0827c9ebf36
check_jacobian.py  43c6786601f01a854f51203acc43bd1474b4070fcffe3d4b655a7e5328ce02f4
```

The handoff's concatenated addition-patch digest is
`28e5e27e56cca9a482eaef6adbd6deab992b918108836347847f95b2d1bada79`.
The transitive cluster-rank proof/review blobs named by the packet are
`fb78838494c41cb587c115356e3b56e0f59a25de` and
`92b858e4ce2d30649f5d4b44e66e38bf8ec7c35f`; the literature-registry blob is
`dbd4723bc9a3b849b583f43c12d10ce4f2502c2a`. I use those frozen blobs, not
later shared-checkout edits, for the dependency claims below.

## Verdict and scope split

```text
VERDICT: REPAIR
```

The load-bearing uniform exclusion in Section 1 is an
`INDEPENDENT-PASS-WITH-SCOPE`, conditional on the explicitly imported GGHV
preprint theorem and the reviewed CI-04d/cluster-rank source adapter. The
overall packet receives `REPAIR` because two concrete examples in the
optional Section 2 contradict its own local formula by one power of `u`.
That defect has an exact local correction and does not damage the Section-1
degree exclusion.

## 1. Uniform degree-99 exclusion: pass at the claimed scope

### Exact meaning of the degrees

The reviewed source adapter supplies the same retained plane
`X=Spec C[x,y]`, not a projection degree or a formal coefficient. On the
blowup-only model, the strict transform of the original line at infinity has
coefficient `99` in each polar divisor. At its generic point the valuation of
a polynomial is `ord_infinity(f)=-deg(f)`. Blowups at finitely many points do
not change that generic valuation, and the two contractions preserve the
functions on the retained `A^2`.

For a good pencil, the independent section has no common component with its
boundary section. In particular, the ratio has an actual pole of order `99`
at the generic point of the original infinity line. Therefore its ordinary
total polynomial degree is exactly `99`, not merely at most `99`. This use of
the coefficient is source-faithful provided the reviewed section-to-polynomial
adapter and its admissibility contract are retained.

### Field degree and noninvertibility

The diagonal blowup classes give a short independent arithmetic check. The
shared positive multiplicities contribute

```text
72^2 + 3*24^2 + 3*8^2 + 3*27^2 + 18^2 + 2*9^2 + 8*1^2 = 9785.
```

The two sixteen-point tail sets are disjoint. Thus

```text
F_P.F_Q = 99^2 - 9785 = 16,
F_P^2 = F_Q^2 = 99^2 - (9785+16) = 0.
```

The reviewed tail-rank proof constructs both base-point-free pencils on the
same marked surface. Positive mixed intersection forces the product map to
have two-dimensional image, and generic fibre intersection then gives degree
`16`. Boundary components with a zero pole coefficient can only contribute to
proper image subsets, so the generic affine fibre has the same degree. In
characteristic zero this is

```text
[C(x,y):C(P,Q)] = 16.
```

Consequently, if `J(P,Q)` were a nonzero constant, the pair would be a Keller
pair but not invertible: a polynomial inverse would identify the function
fields and force field degree `1`. The finite degree also implies that
`dP,dQ` are independent over `C(x,y)` (the extension is separable), so the
Jacobian cannot be identically zero. Hence the only remaining possibility is
that `J(P,Q)` is nonzero and nonconstant.

### GGHV applicability and the equal-degree convention

The cited primary source is Guccione--Guccione--Horruitiner--Valqui,
[arXiv:2204.14178v1, Theorem 2.1, printed p. 2](https://arxiv.org/pdf/2204.14178v1#page=2).
Its displayed statement is: a counterexample has either
`max(deg P,deg Q) >= 125`, or degree pair `(72,108)` or `(108,72)`. The
source introduction says it uses inherited notation/conventions, and its
small-case table lists `(66,99)` among the discarded cases; the theorem itself
is universal over a counterexample, not restricted to one unproved row. A pair
over `C` with constant nonzero Jacobian is in that scope after scaling one
coordinate if the source normalizes the constant to `1`.

The actual pair has `(deg P,deg Q)=(99,99)`. Its maximum is below `125` and
it is not either exceptional pair, so the theorem directly excludes it. Thus
the conclusion that `J` is nonconstant is already valid without a further
normalization.

For completeness, the packet's target changes are legal. On the good locus
the restriction scalar `alpha` on `C=v8` is nonzero for each generator. The
map

```text
(P,Q) |-> (P/alpha(P), Q/alpha(Q)-P/alpha(P))
```

is an invertible constant linear target change. It preserves the source,
`C[P,Q]`, field degree, and the Keller equation up to a nonzero scalar. The
fixed-part calculation identifies the difference with the `V` class of line
coefficient `66`, so the transformed degrees are `99` and at most `66`.

If one insists on the paper's intermediate convention `deg P<deg Q`, an
equal-degree pair can also be reduced without any hidden hypothesis. Let
`p_d,q_d` be the top homogeneous forms when both degrees are `d`. The top
degree part of a constant-Jacobian identity gives `J(p_d,q_d)=0`. Writing
`p_d=x^d p(y/x)` and `q_d=x^d q(y/x)` gives
`p q'-p' q=0`, hence `q_d=c p_d`. The shear `Q' = Q-cP` is polynomial,
preserves the constant Jacobian and the field, and strictly lowers the second
degree. A constant `Q'` is incompatible with field degree `16`; a linear
`Q'` would make the constant-Jacobian pair an automorphism (after taking
`Q'` as a source coordinate), again contradicting field degree `16`. Repeated
divisibility shears are likewise degree-decreasing, using the standard
relation `g_top=c f_top^k` when `deg g=k deg f`. Therefore there is no
equal-degree loophole in the imported theorem application.

Finally, a nonzero nonconstant polynomial in `C[x,y]` has a nonempty effective
principal divisor. The Section-1 conclusion is therefore precisely an
interior critical divisor on the actual retained plane, conditional only on
the named GGHV import and the reviewed source construction.

## 2. First bad bridge: optional coframe examples are off by one

The general local calculation is correct once `J(P,Q)` is explicitly read as
the coefficient in

```text
dP wedge dQ = J(P,Q) * omega_0,
omega_0 = u^k epsilon du wedge dv.
```

For `P=u^(-m)p`, `Q=u^(-n)q`, direct differentiation gives

```text
J(P,Q) = u^(-m-n-1-k) epsilon^(-1)
         * ((u*p_u-m*p)*q_v - p_v*(u*q_u-n*q)).
```

Since `k=lambda-1`, the Keller equation `J(P,Q)=kappa` requires

```text
(u*p_u-m*p)*q_v - p_v*(u*q_u-n*q)
    = kappa*epsilon*u^(m+n+1+k)
    = kappa*epsilon*u^(m+n+lambda).
```

However, the packet then says that `v14` with `(m,n,lambda)=(0,0,5)`
requires `u^4`, and that `v12` requires order one. Both statements conflict
with the displayed formula and with the frozen CI-04c labels:

```text
v14: exponent 0+0+5 = 5, so the right side is kappa*epsilon*u^5;
v12: lambda=2, so the right side has order 2, not order 1;
P-section: (m,n,lambda)=(0,2,-2), exponent 0, so the stated unit is correct.
```

The replacement is exactly the exponent `m+n+lambda` already displayed in
equation (3); only the two examples must be changed (and `J` should be
defined as the coefficient relative to `omega_0` to remove notation
ambiguity). This is a repair, not a failure of the uniform exclusion. The
global divisor identity

```text
R_actual = K_0 + 2F_P + 2F_Q + div(J(P,Q))
```

is consistent: `div(J)` is the divisor of the actual rational Jacobian
coefficient, including boundary poles and interior zeros. It cannot be
dropped merely from numerical effectivity of `K_0+2F_P+2F_Q`.

The checker’s local oracle correctly retains the differential `u^(-1)` and
tests a mutation that omits it, but it does not test the two printed `v14`
and `v12` examples; this is why the typo survives the 32 passing checks.

## 3. Bracket reduction: algebraically sound, source-conditional

At a fixed admissible common cluster, the reviewed rank proof supplies
`W=H^0(O(T))` of dimension `11`, identified with polynomial functions by its
boundary section. Modulo constants, `dim(W/C)=10`, so

```text
wedge^2(W/C) has dimension 45.
```

The map `f wedge g |-> J(f,g)` is well-defined because constants bracket to
zero. A constant-Jacobian pair is exactly a decomposable bivector whose image
is `kappa*1`, with `kappa != 0`, together with the marked tail equalities and
noncollision open conditions. Merely placing `1` in the linear span of all
brackets is insufficient; the Pluecker/decomposability equations must remain.
This formulation is correct and does not introduce arbitrary degree-99 forms.

The alpha-normalized cancellation is also legal: after scaling, `H=Q-P`
lies in the alpha kernel, whose fixed-part identification has line coefficient
`66`, and `J(P,Q)=J(P,H)` with degree bound `deg J <= 99+66-2=163` when the
Jacobian is nonzero. This is a conditional exact formulation, not an
independent emptiness proof; the imported GGHV theorem already supplies the
uniform fixture exclusion.

## 4. Explicit specialization and checker status

The displayed chart adapter is coherent at the level of the stated
valuation table. With `h=x*y^3-1`, the first coordinate arm starts at the
`x`-direction, uses the smooth `(y,h)` centre before `v6`, and at `v8` has

```text
h=s, y=s^3*t, x=(1+s)/(s^9*t^3).
```

This gives the listed `v8` valuations and
`s^3 M_n|_{v8}=(1+s)^(a_n)t^(-n)`. The second arm with successive zero jets
has `x=t*y^(-j)` for `j=0,1,2,3`, and the two node blowups give the listed
`v13,v14` rows. The omitted zero-multiplicity branches are pullbacks for the
common section class, as in the transitive marked-cluster contract.

The frozen checker was rerun with `python3 -B` and ended with 32 exact passes
and `FAILS 0 []`. Its exact checks cover the pole bounds and independence of
the 19 displayed sections, the integer cohomology certificate, the eight
actual roots and a mutation, literal degrees, all nine compact Jacobian
formulas, the full factorization, exact generic multiplicities, the coframe
identity, positive/negative polynomial controls, and nondecomposability.

I independently rebuilt `P,Q` from the formulas in the note and directly
differentiated them. The results were:

```text
deg(P)=deg(Q)=99, deg J=126,
coeff[x^34*y^92](J)=-362880,
J is divisible by x*(x*y^3-1)^6,
(J/x)|_(x=0)=2*y+36,
(J/(x*h^6))|_(h=0)=7*y.
```

Thus the explicit specialization is valid as exact algebraic mechanism
evidence: it exhibits an interior line and the smooth curve `xy^3=1`, with
generic multiplicities one and six. It is not a Keller pair, not a universal
coframe obstruction, and not a substitute for the GGHV application.

The remaining geometric statement that this specialization is a member of
the full CI-04d simultaneous family is conditional on the displayed local
chart-to-ledger adapter and the frozen cluster-rank source review. The scalar
checker cannot by itself certify every global centre/incidence convention,
the full omitted-boundary restoration, or the universal quantifier over
clusters. Those are not needed for the Section-1 imported exclusion.

## Required output record

```text
VERDICT: REPAIR
REVIEWED SCOPE: degree meaning; field degree/noninvertibility; GGHV v1
  applicability and equal-degree normalization; interior-divisor conclusion;
  local/global coframe equations; 45-dimensional decomposable bracket model;
  explicit specialization and checker.
FIRST BAD BRIDGE: the v14/v12 examples after equation (3) use lambda-1
  instead of m+n+lambda (off by one); the general equation itself is sound.
REPLACEMENT ARGUMENT: retain equation (3) as written and replace the examples
  by u^5 at v14 and u^2 at v12; define J by dP wedge dQ=J*omega_0.
CONDITIONAL SUFFIX THAT SURVIVES: all Section-1 uniform degree-99 exclusion;
  Section 3 bracket formulation; Section-4 exact polynomial control, with its
  source-family adapter conditional.
UNNECESSARY DEPENDENCIES: a raw GGHV census reconstruction or a new numerical
  solve is unnecessary; Theorem 2.1 directly excludes max degree 99.
NON-CLAIMS: no all-degree JC2 result, no Keller pair, no independent proof of
  the GGHV theorem, no promotion/gate/Lean/commit/push.
REOPENING CONDITION: correct the two examples, then refresh the transitive
  source adapter only if its ledger or marked-cluster hypotheses change.
```
