# Complete logarithmic cotangent constraint: exact second-Chern narrowing

2 October 2026. Worker evidence only; no graph promotion or independence review.
Outcome: an exact all-boundary identity and a precise allocation block, not a
new proof of the B0 marked conductor inequality.

## Source, carrier, and unbounded scope

Let F=(P,Q):X=A2_C -> T=A2_C be the SAME actual polynomial Keller map,
J(P,Q)=kappa != 0. Put R=C[P,Q], S=C[x,y], L=Frac(S),
A=normalization of R in L, Y=Spec(A), and mu=[L:Frac(R)].
Thus X is open in Y and pi:Y -> T is finite. No degree, mu, properness,
birationality, genericity, missing-prime ramification, or boundary bound is
assumed. Every missing prime of Y and every contracted exceptional divisor
below is retained. This uses no synthetic source or finite profile cutoff.

Resolve the rational map from the original source P2 to the target P2 by
point blowups supported over source infinity, continuing there if necessary
until D=W minus X is SNC. Denote the resulting proper generically finite
morphism by f:W -> P2. The entire D is a rational tree. Write L_inf for the
target infinity line and H=f^*L_inf as an actual divisor. Then H is nef,
H^2=mu, and Supp(H) is contained in D. This compactification does NOT say
that F:X -> T is proper.

Inputs consulted: docs/agent/mathematical-contract.md;
research/coord-20260926/proof-paths/b0-path.md;
docs/finite-boundary-carrier.md; docs/normalization-boundary-budget.md.
The free boundary class group and canonical-class consequence in the first
carrier document are prior results, not new output here.

## 1. Exact logarithmic determinant with all exceptional coefficients

The pullback of logarithmic one-forms is an injective bundle map

    f^* Omega^1_P2(log L_inf) -> Omega^1_W(log D).

Injectivity follows at the function field from characteristic zero and
generic finiteness. Logarithmic extension follows locally by pulling back
a target normal equation as a monomial in source boundary equations times
a unit. Let R_log be its determinant zero divisor. It is effective, and

    K_W + D = -2H + R_log.                              (L1)

Equivalently, with R_f the usual effective ramification divisor,

    R_log = R_f + D - H.

For every boundary component E, let p_E=ord_E(f^*L_inf) and r_E be the
coefficient in R_f. Its coefficient in R_log is r_E+1-p_E. The exact cases
are:

* E dominates a finite target curve: p_E=0 and r_E=a_E-1, hence its
  coefficient is a_E. This includes missing UNRAMIFIED primes, with a_E=1.
* E contracts to a finite target point: p_E=0. In regular target parameters
  z,w centered there, write z=u^m z_0, w=u^n w_0 with m,n>=1. Then
  r_E=ord_E(dz wedge dw)>=m+n-1, so its coefficient is >=m+n>=2.
  Cancellation can increase the coefficient; equality is not assumed.
* E dominates L_inf: r_E=p_E-1, so its coefficient is zero.
* E contracts to a point of L_inf: use target parameters z=0 for L_inf
  and w centered at that point. With ord_E(z)=p_E>=1 and ord_E(w)=q_E>=1,
  r_E>=p_E+q_E-1, hence its coefficient is >=q_E>=1.
  Again leading cancellation is retained.

These exhaust the boundary components because f is a morphism. On X there
is no determinant zero because F is etale. Formula (L1) is logarithmic
ramification, not a marked conductor producer: its negative term -2H
cannot be dropped.

## 2. A second-Chern identity beyond the determinant

Set

    E_bundle = Omega^1_W(log D) tensor O_W(H).

The target bundle Omega^1_P2(log L_inf) tensor O_P2(1) is trivial of rank
two. For example, its two sections restrict on the target affine chart to
dr,ds; in a chart at infinity their expressions are logarithmic and their
wedge trivializes the determinant. Hence the differential gives two global
sections of E_bundle that form a frame on X.

The logarithmic second Chern number on W is exactly 1. This can be checked
without a boundary sign theorem: if W is obtained by n boundary blowups,
c2(W)=3+n, D has n+1 rational components and n transversal nodes. The
residue sequence gives

    c2(Omega^1_W(log D))
      = c2(W) + sum_E (K_W.E + E^2) + sum_{E<E'} E.E'
      = (3+n) - 2(n+1) + n = 1.

Together with (L1), the rank-two twisting formula gives

    c1(E_bundle) = R_log,
    c2(E_bundle) = 1 - mu + H.R_log.                    (L2)

Let Z_j run over ALL missing primes of Y. Let a_j be their normal DVR
ramification indices, f_j their residue degrees over the actual reduced
target curves B_j, and d_j=degree of the projective closure of B_j in the
chosen target P2. Distinct j may have the same B_j. The strict transform of
Z_j in W has coefficient a_j in R_log and H-intersection f_j d_j.
All contracted divisors have H-intersection zero; components dominating
L_inf have R_log coefficient zero. Therefore

    H.R_log = sum_j a_j f_j d_j.                        (L3)

There is no replacement of a_j by a_j-1; unramified missing sheets survive.
Neither a_j nor f_j nor d_j is a meridian index or the B0 cusp conductor.

## 3. Keep the actual rank-zero divisor and the point correction

In a local frame, take the minimum vanishing order of ALL four entries of
the two-section matrix along each prime divisor. Their divisorial gcd is
an effective divisor G. It is supported exactly among boundary components
contracted to finite target points:

* At a finite-curve component the tangential differential is nonzero
  modulo its equation, so the matrix has minimum order zero.
* At any infinity component the pullback of dlog(z) has nonzero residue
  p_E in characteristic zero, so again the minimum order is zero.
* At a finite contraction both ordinary target coordinate differentials
  vanish in the source logarithmic frame. The minimum is positive.

After dividing by the actual G, the two sections belong to
E_bundle(-G) and have no common divisorial vanishing. A generic constant
linear combination has no divisorial zero: along each of finitely many
boundary components exclude the at-most-one constant combination that is
identically zero there. It never vanishes on X. Its zero scheme Z is
therefore zero-dimensional, supported on D, and has finite length ell.
The standard regular-section sequence, or its Koszul sequence, gives

    ell = c2(E_bundle(-G))
        = 1-mu + H.R_log - G.R_log + G^2 >= 0.

Thus the fully retained multiplicative/log-cotangent constraint is

    mu-1 = sum_j a_j f_j d_j - G.R_log + G^2 - ell.      (L4)

The coefficients of G and ell are not assigned by convenience: they come
from the actual joint differential matrix and its generic section. Blowup
changes must transport them together. No claim that G.R_log-G^2 has a
particular sign is made.

## 4. Gain, falsifiers, and first unsupported bridge

Gain: (L4) is a second-Chern constraint using the full two-output
differential, source Euler number 1, every missing unramified sheet, and
all exceptional contractions. It identifies an exact signed correction
instead of silently equating mu-1 with a sum of generic missing lengths.
The determinant alone does not provide this correction.

The immediate falsifier for dropping infinity from (L1) is the inverse
control F=(x,y), W=P2, D=L_inf: R_log=G=0, H^2=1, and
K_W+D=-2H. The immediate falsifier for replacing the missing coefficient
a_j by a_j-1 is the DVR model z=u with a removed unramified sheet: in the
logarithmic source frame dz=u du/u has determinant order one. This is a
local bookkeeping control, not a constructed noninverse Keller source.
For the inverse control (L4) gives 0=0 and ell=0 exactly.

First unsupported bridge: the identities do NOT bound

    G.R_log - G^2 + ell

against the missing-prime sum in a way that makes mu>1 impossible. More
specifically, they do NOT allocate the complete curve conductor to the
actual B_fin subset defined by the joint cusp parameter z_i. The weights
a_j f_j d_j in (L4) have no established same-source adapter to
sum_(B_fin) c_p or (d-3)sum_(B_fin)ell_p. Claiming such an adapter, or
claiming positivity of the exceptional intersection correction without a
theorem, is the first invalid implication. Every relevant infinity branch,
intersection, contraction, and constant offset must remain marked during
any attempted adapter.

Conclusion: exact second-Chern narrowing, and a scoped no-go for obtaining
B0 marked conductor allocation from the determinant/Chern identities plus
an unproved sign of their exceptional correction. No proof that all
logarithmic methods fail, no universal conductor inequality, and no JC2
promotion is asserted.
