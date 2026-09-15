# R8-6: composition strata and obstructions to coefficient-independent elimination

**Hypotheses and status.** Work over C with the literal H5 support, both
entire prescribed faces, polynomial descent, and common finite initial
forms of the R6 two-endpoint theorem. Normalize lambda=c=1; fix beta!=0
and either A: n=4m-1, m>=2, H=z(z-beta)^4(z-b beta),
2b^2-5b+5=0, with BOTH roots retained; or B: 2n=5m-1, odd m>=3,
H=z(z-beta)^5. The new results below are **AUTHOR PROOF**, without
independent review. They concern the full face-constrained coefficient
spaces, not just their nonzero-source solution locus. They do NOT prove
that system (18) is empty on A or B.

Branch: worker/r8-h10-families-gpt-6-astra-pro-20260916.
Mathematical baseline: main fa720eb5ef8e366746fd8051295b2ee1a65dff6e.
Publication reconciled with main 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc.
Earlier checkpoints f28874334c2e80cec97230fd9d5f402aa5c6164b and
4fd98593d752aeebbd77821996303897b1d0b6d3 are preserved. Sections 2-3
consolidate their marked-composition and exact-gauge-strata proofs;
section 4 strengthens the codimension and pivot-cover conclusions, and
section 5 adds the complete marked polarization control. The earlier
notes/checkers remain unchanged. Publication uses UTF-8 connector writes.

## Working packet

TERMINAL CLAIM: exclude every solution of reviewed system (18) with
c*kappa!=0, uniformly on A and B, at the stated H5 scope.
ESTABLISHED INPUTS: R6 exact windows and polynomial descent; R7 row
coordinates, normalization, composition gauge and source-rank result.
Family C is consumed as CLOSED at the scope of the joint Opus review;
its proof is not repeated. No positive-defect or surplus-index claim is
used.
FIRST GAP: exclude the full-column-rank nonlinear source-compatibility
locus in F. The results here do not fill this gap.
FALSIFIERS: an omitted composition degree; a decomposable marked F whose
normalized inner polynomial has different marks; a missing G kernel
vector; or a fixed-pivot assertion applied only on a nonlinear locus
being mistaken for an assertion on the whole coefficient space.
CHECK: the companion SymPy checker audits all rows at sizes 1,2,3,7,
constructs complete marked controls for (2,7),(3,7), and differentiates
source and polarization identities from definitions. No Groebner basis.

## 1. Frozen coefficient spaces and the existing transfer

Let A_h=A_h(H,1) denote the affine space of allowed size-h polynomials.
Write u=xy^2, t=1/y and

    Q_h(u,t) = sum_{ell=-3h}^{6h} P_(h,ell)(u) t^ell,
    P_(h,ell)=u^q (u-1)^v sum_{r=0}^D a_(h,ell,r)(u-1)^r,
    q=max(0,ceil(ell/2)), v=max(0,3ell-3h),
    D=6h+2ell-q-v.

Fix a_D=[z^ell]K^h in every row, where
K=(z-1)^6(z-4)^3/z^3, and a_0=[z^ell]H^h for ell>=h.
The only overlap is the monic value at ell=6h. Every other coefficient
is free, including zero. These are the R7 explicit-system coordinates,
not newly proposed truncations. In particular

    dim A_h = N_h = (69h^2-13h)/2.                         (1)

The plane support is i,j>=0, 2i-j<=6h, 2j-3i<=6h. Its unique
highest-total-degree monomial is x^(18h)y^(30h), with coefficient one.
The finite chart is

    x=(1+delta)delta^(-6)z^2, y=delta^3/z;
    delta^(3h) F_h|chart = H(z)^h + higher delta powers. (2)

The opposite chart is x=epsilon^3 z^2, y=epsilon^(-2)/z.
Let s=m+n, E=3s-2, I=6s+1. The reviewed full windows through E and I
are the two images of the SAME polynomial Jacobian. Their constant
source vector e has finite entry +1 at (E,0) and infinity entry -1 at
(I,0). The reviewed theorem makes this full window map injective on
the relevant descended defect space. We may therefore compute ranks
using the complete plane Jacobian instead, without changing a kernel
or the source-column membership question.

Let V_n=A_n-A_n. Set q0=floor((n-1)/m), and let V_n^0 be its fixed
linear subspace defined by

    [x^(18jm)y^(30jm)] Q = 0,  j=0,...,q0.               (3)

R7 Lemma 4 gives the unique gauge G -> G+sum lambda_j F^j and its
unit-triangular pivots, with no variable coefficient inverted. Its
homogeneous version implies dim V_n^0=N_n-q0-1. Fix a constant basis
of this space and call the full matrix of J(F,-) on it M(F). Its entries
are polynomial (indeed linear) in the free coefficients of F.

## 2. Every composition inherits all the marks

**Lemma 1 (AUTHOR PROOF).** Suppose F in A_m and F=phi(W), with
W in C[x,y] and d=deg phi>1. Then d divides m. After rescaling W to
make its common corner coefficient one, phi is monic and

    W in A_(m/d)(H,1).                                  (4)

One may additionally translate W so that W(0,0)=0. Conversely, for
k>=1 and any monic phi of degree d, W in A_k implies phi(W) in A_(dk).
Thus A_1 contains only non-composite polynomials.

Proof. In the discrete valuation of chart (2), F has order -3m.
Therefore W has negative order -r and dr=3m: if W had nonnegative
order, no polynomial in W could have a pole. Write its leading angular
coefficient as W_0(z), a Laurent polynomial. The leading identity is

    lc(phi) W_0(z)^d = H(z)^m.

Because H has a simple zero at z=0, taking that order gives
 d*ord_0(W_0)=m. Hence d|m and r=3m/d. This uses the full finite
initial form, not a leading coefficient guessed to be a perfect power.

For each outer weight (2,-1) and (-3,2), F has positive degree 6m.
Consequently W has positive degree 6m/d for that weight; lower powers
in phi cannot cancel its highest face. Its support is therefore in
P_(m/d). Likewise the highest total homogeneous part of W is a nonzero
multiple of x^(18m/d)y^(30m/d), since its d-th power is the top part
of F. Normalize this coefficient to one; then lc(phi)=1.

Each of the two outer face identities is now a d-th-power identity.
The quotient by the corresponding prescribed size-(m/d) face is a
constant d-th root of unity, and the shared corner coefficient forces
that constant to be one at BOTH faces. Similarly W_0^d=H^m. The
coefficient of z^(6m/d) in W_0 is one, by the first face at u=1;
therefore W_0=H^(m/d). The pole bound in (2) supplies the row vanishing
conditions. This proves every mark in (4). Translating by a constant
changes none of them.

Conversely the positive outer weights, positive finite pole order,
and polynomial support show directly that the highest power W^d has
all the required marks of size dk, while every lower power changes
none of them. Polynomial descent is preserved by composition. QED.

Here the simple-zero hypothesis is essential: for arbitrary angular H
the same argument gives only d | m*ord_0 H. No general-corner version
may replace this by d|m without the corresponding valuation datum.

## 3. Exact rank strata of the complete G problem

Standard input, already cited in R7's source-rank note: every nonconstant
F has a non-composite generative polynomial W, unique up to affine
change, with F=phi(W); its polynomial Jacobian centralizer is C[W].
This is the characteristic-zero closed-polynomial theorem, not the
Jacobian conjecture; see reference [AP], Theorem 1 and Lemmas 4-5.

**Theorem 2 (AUTHOR PROOF).** This plane-Jacobian assertion holds for
the same coefficient spaces at every 1<=m<n; it does not use either
arithmetic family relation. Choose generative W and normalize it
as in Lemma 1. Write m=dk and r0=floor((n-1)/k). Then

    ker(J(F,-)|V_n) = span{1,W,...,W^r0},
    dim ker M(F) = r0-q0,
    rank M(F) = N_n-r0-1.                               (5)

In particular M has full column rank exactly when F is non-composite.
If d>1, adjoining the source column raises the rank by exactly one,
so [M|-e] has the SAME nullity r0-q0 as M.

Proof. The centralizer input makes every commuting polynomial P(W).
If deg P=j, its first outer degree is exactly 6kj. Membership in V_n
requires that degree to be strictly below 6n, hence j<=r0. Conversely
all these powers belong to V_n by Lemma 1 and the strict inequality
kj<n. This determines the ungauged kernel exactly.

The gauge map (3) is surjective on that kernel: it contains
1,F,...,F^q0, on which R7's gauge matrix is unit triangular. Hence
imposing its q0+1 independent rows leaves nullity r0-q0. Subtract
this from N_n-q0-1 to obtain (5). For d=1 this is precisely R7
Theorem 6, which is not claimed as new here. For d>1, q0>=1 and r0>=d*q0>q0, proving the rank-drop
characterization.

Finally J(F,Q)=phi'(W)J(W,Q). When d>1 the first factor is a
nonconstant polynomial and cannot divide 1, so e is not in the image,
including before gauging. This gives the augmented rank assertion.
The corresponding exclusion of composite NONZERO-SOURCE solutions
is R7 Lemma 5; we consume it, not promote it anew. QED.

A particularly explicit stratum is F=phi(S), S in A_1, deg phi=m.
Here S is automatically generative by Lemma 1, r0=n-1, and

    nullity M = n-1-q0,
    rank M = N_n-n,
    rank [M|-e] = N_n-n+1.                              (6)

On family A, q0=3 and this nullity is 4m-5. On B, q0=2 and it is
(5m-7)/2. These are symbolic formulas, not extrapolated ranks.
For the two requested calibrations N_7=1645:

    family  (m,n)   columns(M)  rank(M)  nullity  rank([M|-e])
      A      (2,7)     1641       1638       3         1639
      B      (3,7)     1642       1638       4         1639

Because 2 and 3 are prime, at these calibrations every composite F is
of this type. Thus (5) describes every rank stratum there, not merely
one sampled family of matrices.

## 4. Exact composite codimension and unavoidable pivot covers

**Theorem 3 (AUTHOR PROOF).** For fixed H and c, the composite locus
D_m in A_m is nonempty and closed, and has codimension exactly

    c_m = N_m - max_{d|m, d>1}(N_(m/d)+d-1).             (7)

In particular c_m>=68m-40, c_2=96 and c_3=261. For ANY selection of
fewer than c_m full-column maximal minors of M, their simultaneous
zero locus contains a non-composite F. Therefore a cover of the ENTIRE
non-composite coefficient space by nonzero maximal-minor charts needs
at least c_m such charts. No single fixed maximal minor is everywhere
nonzero there, and no number of charts bounded independently of m works.

Proof. Nonemptiness follows by taking S in A_1 and F=S^m; the explicit
seed in section 5 constructs S for every permitted H. Closedness follows
from Theorem 2: D_m is exactly the determinantal rank-drop locus of M.

By Lemma 1 every decomposition can be normalized to W in A_(m/d),
W(0,0)=0, and monic phi of degree d. The corresponding polynomial
composition map has a parameter space of dimension N_(m/d)-1+d.
Thus these finite images give the upper dimension bound in (7).
This upper bound is less than N_m: for k=m/d<=m-1 and d<=m,

    N_m-(N_k+d-1) >= N_m-N_(m-1)-(m-1) = 68m-40 > 0.

In particular the non-composite locus in every A_h is nonempty (A_1
is handled by Lemma 1). It is open by the same rank characterization.
Its intersection with W(0,0)=0 has dimension N_h-1, because translation
by constants gives a product with the full constant coordinate and
preserves compositeness.

Restrict each composition map to this primitive, constant-normalized
open subset. Generative-polynomial uniqueness makes every fiber a
singleton: two normalized primitive W for the same F differ by an
affine transformation, whose scale is fixed by the corner and whose
translation is fixed by W(0,0)=0. The monic phi is then unique. The
image therefore has dimension N_(m/d)-1+d. Taking the maximum proves
the equality in (7), not just a bound.

All maximal minors vanish on the nonempty D_m. If t<c_m are chosen,
their common zero set is nonempty. Krull's height theorem [KHT] says
that a component of a nonempty zero set of t polynomials in affine
N_m-space has dimension at least N_m-t. This exceeds dim D_m, so
that component is not contained in D_m. It contains a non-composite
point at which all the chosen minors vanish. QED.

The same lower-bound argument applies to any proposed cover of the
ENTIRE non-composite coefficient space by full-column minors of [M|-e],
since all those minors also vanish on D_m. It does not assert that the
augmented matrix has full rank at every non-composite nonsolution.

A related consequence is that M has no matrix left inverse whose entries
are regular on the entire non-composite coefficient space. Indeed any
such entry, written as a reduced rational function on affine A_m,
cannot have a nonconstant denominator: its pole hypersurface cannot
lie in D_m of codimension at least two. All entries would thus extend
polynomially across D_m. The identity B(F)M(F)=Id would extend there
too, contradicting its rank drop.

**Boundary of this theorem.** A pivot minor and an augmented
INCONSISTENCY certificate are different objects. Nothing here rules out
a source-sensitive determinant after imposing nonlinear compatibility,
a minor on the actual sourced locus, or an F-dependent polynomial
cokernel certificate. The bounds 96 and 261 apply to covering the full
primitive face space, NOT to covering a possibly empty solution locus.

## 5. A fully marked four-pair obstruction to fixed linear source tests

Here is a seed without a generic-coefficient choice. At size one set all
free a_(1,ell,r) to zero, retain every fixed a_D and a_0 from section 1,
and subtract the resulting plane constant. This is an explicit
S in A_1 with S(0,0)=0; all its coefficients are polynomial in b,beta
for A, or beta for B. Both quadratic roots are covered simultaneously.
The rows ell=-3 and 6 are retained, including their D=0 strata.

**Theorem 4 (AUTHOR PROOF).** For every requested m,n define four
COMPLETE polynomial pairs, indexed by a,b0 in {0,1}, by

    F_a=S^m+a*y,   G_b0=S^n+b0*x.

Each pair has the same required H and both entire outer faces, and
satisfies polynomial descent. For their complete Jacobians J_ab,

    J_11-J_10-J_01+J_00 = -1.                           (8)

The same four-pair identity holds after independently imposing the
composition gauge on each pair. In the two full source windows its
right side is -e.

Proof. The variation y is in V_m, and x is in V_n for n>=3.
Their finite normalized orders are respectively 3m+3 and 3n-6,
both strictly positive here; both outer weights are strictly interior.
Note that x is NOT in V_2: its finite order would be zero. This is why
the orientation of the two variations above matters at (2,7).
The marks of S^m,S^n follow from Lemma 1. Bilinearity, computed in
plane coordinates, gives the mixed difference J(y,x)=-1. The R7 gauge
preserves each complete Jacobian. Finally the reviewed chain rules give
finite -delta^E and infinity +epsilon^I. QED.

Consequently, a coefficient-independent linear functional L on the
complete Jacobian/window coordinates which annihilates EVERY marked
pair also satisfies L(e)=0. Even an affine identity valid on all those
pairs gives this conclusion by taking its mixed difference. Such an
identity cannot force kappa=0. The four pairs are NOT Keller solutions;
(8) puts the source vector in the linear span of allowed defects, not
in the nonlinear set of Jacobians equal to a constant.

This defeats only fixed linear cokernel identities on the full marked
space. It leaves F-dependent syzygies, nonlinear equations in F, and
identities valid only after imposing homogeneous windows untouched.

## 6. Transfer to R8-5 and the remaining exact system

The R7 corner-windows note already supplies the actual general-corner
chart data and its sufficient lattice inequality. We do not reprove it.
For the NEW composition/rank conclusions to transfer, one needs:

* A homothetic family of descended polynomial supports with positive
  face degrees and a common exposed monic corner fixing scalar roots.
* A finite discrete valuation with a specified common angular initial
  form. A simple angular zero gives d|m; other multiplicities change it.
* Stability of all marks under strictly lower compositions, a complete
  polynomial centralizer, and an explicitly independent composition
  gauge. Parameter dimensions must be derived for that corner.
* An injective full-defect-to-window map on the actual descended space.
  For the polarization conclusion one additionally needs allowed
  variations p,q with J(p,q) a nonzero constant.

At H5 these data are verified above. For the window map itself, R8-5
must still supply the actual opposite endpoint, not infer it from the
starting corner: rho,h; the defect support and deck congruences; finite
points lambda_nu and exponents a_nu,b_nu with pole bounds M_nu,N_nu;
and infinity data A,B,M_inf,N_inf, exactly as in the R7 note.

The remaining equation is still the exact affine linear G-system

    M(F) g = kappa e - v(F),  beta*kappa*w=1,             (9)

with both full windows, the fixed affine G face contribution v, the
whole negative block, and 2b^2-5b+5=0 on A. R7's source-rank theorem
already says [M|-e] is full-column-rank at every possible source
solution. The missing step is exclusion of the compatibility locus of
(9) on those full-rank charts. No row of that system has been dropped,
and neither smallest A/B system is decided by this delivery.

## 7. Validation, controls, and provenance

Run check_r8_h10_families_gpt_6_astra_pro.py. Publication validation:
13,225 exact checks PASS in 6.575 s; hard checker cap 55 s. No repository-
wide gate or independent review was run. It uses direct row substitutions
as the oracle for the transfer arrays, constructs the entire marked seed,
and differentiates the kernel and mixed-difference expressions from
definitions with an arbitrary seed function before instantiating that
seed. This avoids expanding huge powers, without assuming any identity
between the seed and its partial derivatives. It is not a numerical
rank computation of the large matrices or an emptiness computation.

Directly replayed controls include the triangular automorphism,
Abhyankar's variable-source pair, zero-Jacobian compositions, the actual
J=1+xy shortened-window control, and the rational hidden defect. The
polarization identity is also checked for two arbitrary functions, so
it cannot mistake a completion or near-Keller prefix for a constant
Jacobian. The dedicated legacy completion, max finite-row, (32,48)
near-Keller and extreme-row scripts were NOT individually replayed;
no inference in this note uses their incomplete prefixes or promotes
them to marked descended pairs. No B16 statement or mu_3 specialization
is made by this H10 lane.

An initial checker implementation attempted exact-expression substitution
after differentiation of a large expanded seed. SymPy distributed some
numeric factors, so the implementation failed its own matching guard.
It was replaced by direct differentiation with an arbitrary seed function,
followed by the separately verified marked seed construction. This was
an implementation repair, not a changed mathematical prediction.

Repository inputs, all under research/general-pq-carry-20260911/:
- r6-h10-two-endpoints-gpt-6-astra-pro-20260915.md and its
  -global-source.md, -first-source-jets.md continuations;
  controller-uniform/reviews/r6-h10-two-endpoints-astra-opus.md.
- r7-h10-normalized-families-gpt-6-astra-pro-20260915.md;
  r7-h10-explicit-family-systems-gpt-6-astra-pro-20260915.md;
  r7-h10-source-rank-gpt-6-astra-pro-20260915.md;
  r7-h10-corner-windows-gpt-6-astra-pro-20260915.md.
- controller-uniform/reviews/r7-h10-family-c-three-notes-opus.md;
  t9-h10-exceptional-systems-20260915.md. No completed A/B finite
  computation is asserted from that ledger.

[AP] I. Arzhantsev and A. Petravchuk, Closed and Irreducible Polynomials
in Several Variables, arXiv:math/0608157v2, section 2, Theorem 1,
Lemmas 4-5 and Corollary 1. Standard input, already used by R7.
[KHT] Stacks Project, Tag 00KD, Lemma 10.60.12: the height bound for
an ideal generated by a specified number of elements.

## First gap

Uniform A/B emptiness of (9) is OPEN: exclude the affine face forcing
with nonzero source on the full-column-rank compatibility locus in F.
The rank formulas, pivot-cover obstruction and marked polarization
control do not supply that incompatibility. Controller review is pending.
