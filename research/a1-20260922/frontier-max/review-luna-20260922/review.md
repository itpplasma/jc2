# Independent Luna audit: joint period and arbitrary-jet control

Reviewer: Luna (fresh proof audit)  
Date: 2026-09-22  
Frozen base: `c09b0bb9736cc539cae319fd15c13e73a51c3f89`

Frozen inputs were rehashed before review:

| file | SHA-256 |
|---|---|
| `proof.md` | `4b825d72d9144b3ac3ef0bf9496d0ed1fe551e4d5fc6f9575cd29df716dea605` |
| `check_exact.py` | `bd1d0bffc0d47b858e6e5b2a88beb1f5708b721fc22f6a46c46fb9a72f58f95a` |

I read the committed repository and research instructions and the complete
`proof-audit` skill before review.  The cited W16 source-chart result was read
at SHA-256 `a299f68525a4040b600017768e811ad942c99e9161bc4b374ecf77b94cf5426d`
and its scoped Luna review at
`57e92fecc1c7bd5befe424cd92933c05cfa4109594daa2b5d2da1bb89dd151a7`.
That result is used only for the already reviewed same-carrier source-chart
adapter; no AR46 claim is used.

## Audit output

**VERDICT: REPAIR (scoped).**  The control theorem is mathematically sound at
its stated non-Keller scope after the local repair below.  The repaired result
is an independent pass with scope; it is not a Keller counterexample or a
universal W16/A1 theorem.

**REVIEWED SCOPE:** the actual smooth surface and source embedding; all-
parameter family identities; the all-target-moment theorem; the actual finite
normalizer/open immersion; finite target postcomposition; arbitrary fixed jet
order; normalized common face and unbounded composite degree gcd; and the
rational retained-pole/polynomiality theorem.

**FIRST BAD BRIDGE:** `proof.md:381–383` says that nonconstancy of the full
source Jacobian by itself prevents the displayed control from satisfying the
stronger W16 Laurent congruence modulo `H_face`.  Nonconstancy alone does not
imply that: a nonconstant Jacobian could be a constant unit plus a multiple of
`H_face`.

**EVIDENCE:** the clean-room oracle below passed 138 exact checks, including a
mutated nonzero moment, the zero-J rejection, the retained-pole mutation,
finite postcomposition through `ell=14`, and the corrected face restriction.
The supplied checker independently passed 131 checks.  The all-parameter
identities are established symbolically in the proof, not inferred from these
bounded replays.

## Replacement argument for the first bad bridge

For the degree-normalized chart put `z=u^3c_new`, and restrict to the face
factor `z=0`.  Then

    s=u^(-1)+u^2,  t=-u^2,  k=s^2t+1=-2u^3-u^6.

For the base family the source determinant on this restriction is

    E_old=1-(m+1)(v(k)/a)^m,

which is a nonconstant Laurent polynomial with constant term one.  For the
finite target postcomposition its target determinant is

    E_tar=1+2P Q^(2l)+3lP^3 Q^(3l-1)

on the same restriction.  Here `P` and `Q` have positive `u`-order, so `E_tar`
is a Laurent polynomial with constant term one.  Thus `E_old E_tar` is not a
constant: in `C[u,u^(-1)]` a product that were a unit would make each factor a
unit, while `E_old` is not a unit.  The `(z,u)` Jacobian is

    J_(z,u)(A,B)=u^(-2) E_old E_tar.

Since `H_face` contains `z`, setting `z=0` in the claimed congruence would
force `E_old E_tar` to be the constant `kappa`, which is impossible.  This
repairs the assertion that the displayed family fails the exact nonlinear
congruence; nonconstancy alone is not the reason.

There is a minor normalization wording issue at `proof.md:351–353`: after
independent target rescalings the jet constant is a nonzero constant, not
necessarily one.  The weakened control only needs nonzero constant.  If the
literal constant one is required, a reciprocal preliminary target rescaling
can normalize the common top coefficient while preserving the initial
Jacobian.

## Validated conclusions

### Actual source and finite normalizer

The two charts of

    V=Spec C[t,h,j,g]/(h^2-tj, tg-h(j+1), hg-j(j+1))

are correctly obtained by `s=g/(j+1)` and `u=h/j`, with
`j=ug-1`, `h=u(ug-1)`, `t=u^2(ug-1)`.  They cover; their overlap is
nonempty, so the displayed surface is smooth, integral, and has function
field `C(s,t)`.  The source open is exactly `V minus M`, where
`M={t=h=0,j=-1}`.

For `k=j+1`, `v=k^2(k-1)`, `p=k(3k-2)`, and the displayed `S_m,q_m`,

    p^2 q_m=f_m(v),       P^2Q=f_m(v).

The last identity uses `tg^2=k^2(k-1)` on `V`.  The nonzero source Jacobian
proves algebraic independence, and the monic-in-`k` equation makes `k`
integral over `R=C[P,Q]`.

The localization proof is valid and source-faithful.  The principal opens
`D(bS),D(QS),D(Pb)`, with `b=3k-2`, cover `V`: the `S=0` case lies in
`D(Pb)`, the `b=0` case lies in `D(QS)`, and the remainder lies in `D(bS)`.
On each open the coordinate ring is integral over the corresponding
`R[k]` localization and is normal with fraction field `L`.  Since the
integral closure `A_R` is also integral over that base, normality in both
directions gives equality with `A_R` localization.  The three local
identifications therefore glue to an open immersion `V -> Spec(A_R)`.
This does not assert that the whole map from `V` to `Spec(R)` is finite.
The nonintegrality certificate is also valid: `C[A,B]` lies in the normal
source ring `C[s,t]`, while `u=1/s` lies in its fraction field but not in the
ring.

### Simultaneous all-target moments

At `c=0`, `k` runs from `1` to `0` and, for every `i,j>=0`,

    integral_0^t P^iQ^j dz
      =s^(i-2j-2) integral_1^0 p(k)^i q_m(k)^j dk.

After `s=u^(-1)`, the residue is zero unless `i-2j=1`.  In that case the
remaining integral is

    integral_1^0 p(k)[p(k)^2q_m(k)]^j dk
      =integral_1^0 v'(k)f_m(v(k))^j dk=0,

because `v(0)=v(1)=0` and the integrand has a polynomial antiderivative in
`v`.  This proves all target moments simultaneously for every `m`, not merely
the finite checker range.  The mutation `P+g` has period `ell(g)=-1/2`.
The exact Keller necessity argument via the closed polynomial one-form is
correct, so these moments are a necessary but insufficient condition.

### Finite postcomposition, source chart, face, and composite gcd

For `H=PQ^l`, the map

    P_new=P+H^2,  Q_new=Q+H^3

is finite: `H-(P_new-H^2)(Q_new-H^3)^l` is a monic equation after a constant
normalization.  Both target rings have the same integral closure in `L`, so
the same selected `V` remains an actual open of the finite normalizer.  The
target determinant is exactly

    1+2P Q^(2l)+3lP^3Q^(3l-1),

which is `1 mod u^(4l)` along the boundary.  Therefore the joint normalized
jet order is `min(2m,4l)`, and all moments remain zero because the new target
ring is contained in the old one.

Writing

    D=7+l(9m-5),  M0=2+l(3m-1),

the source degrees are `(2D,3D)` with gcd `D`; for `l` a positive multiple of
14, `D=7[1+2(l/14)(9m-5)]` is composite and unbounded.  In the chart, the
corresponding degree is `2+l(3m-1)`, also composite and unbounded for such
`l` (it is even and greater than two).  Thus the composite-gcd strengthening
is genuine, not a bounded table artifact.

The linear source change `x=s+t,y=t` has determinant one and is the same
carrier chart already audited in W16 Section 5.4; directly,

    x^3t+x=g+3jt+3ht^2+t^4+t

is regular on `V`.  Substitution gives polynomial `g,h,j` in the normalized
`(c_new,u_new)` chart, with `k` divisible by `u_new`.  The common first face
for the postcomposed degrees is

    H_face=z^M0(z-u_new^(-1))^(D-M0),

and

    4M0-D=1+l(3m+1)>0.

Its chart pullback is polynomial and vanishes on the boundary, while the
boundary map remains `(-2c_new,0)` with degrees `(1,-infinity)`.  This is the
allowed strict face case; it does not yield the exact Keller congruence (the
repair above supplies the explicit rejection).

### Fixed finite jets, not a degree-dependent cutoff

For any requested fixed order `r`, choose `2m>=r` and `4l>=r`; choosing `l`
also divisible by 14 preserves composite gcd.  The resulting degrees grow
with `r`.  The family therefore refutes a universal implication based on any
fixed finite jet order, even jointly with all polynomial target moments and
the displayed face data.  It does **not** refute a degree-dependent cutoff,
finite verification with a proved degree bound, or the exact global nonlinear
Jacobian condition.

### Rational retained-pole model

For `f(0)=0`,

    P=s p(k),  Q_f=s^(-2) f(v(k))/p(k)^2

is polynomial exactly when `f(a)=0`.  Sufficiency follows from

    f(z)=z(z-a)g(z),
    v(v-a)/p^2=(k-1)(3k+1)/27,

and `k-1=s^2t`; necessity follows from the generic retained curve
`3k-2=0`, where the denominator has order two.  A constant nonzero Jacobian
would force `f'(v)=kappa`, hence `f(z)=kappa z`, contradicting `f(a)=0`.
For `f=z`, the rational pair has exact determinant one and a retained double
pole disjoint from `M`; this is a scoped ansatz obstruction, not a reduction of
arbitrary admitted charts.

## Exact replay and remaining scope

The supplied checker passed as `PASS-EXACT-BOUNDED-REPLAY`, SymPy 1.14.0,
131 checks.  The independent clean-room oracle
`review-luna-20260922/independent_oracle.py` passed as
`PASS-EXACT-CLEAN-ROOM`, SymPy 1.14.0, 138 checks; it imports no code from the
supplied checker.  See `oracle-receipt.txt` for hashes and commands.

**CONDITIONAL SUFFIX THAT SURVIVES:** all displayed controls and their
simultaneous fixed-jet/all-moment consequences, including the actual-source
normalizer and rational ansatz obstruction, after the face-congruence repair.

**UNNECESSARY DEPENDENCIES:** the supplied checker is only bounded replay;
the all-parameter conclusions come from the algebra in Sections 2–7.  The
fiber finiteness paragraph is a consistency check, not needed once the three
normal-localization identifications are established.

**NON-CLAIMS:** no Keller pair, no polynomial counterexample, no JC2 proof,
no universal selection of a smooth `A1` missing prime, no universal composite-
gcd theorem, no all-degree cutoff, and no degree-independent replacement for
the exact global Jacobian.

**REOPENING CONDITION:** a universal W16 conclusion still needs an argument
using the exact pointwise Jacobian/global source polynomiality (or a lawful
degree-dependent theorem).  More moments, larger finite jet tables, or the
common face alone cannot supply that missing implication.

No frozen file, graph, plan, status, or authoritative Git state was changed.
