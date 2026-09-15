# R7-6, checkpoint 2: all e=0 polynomial tangents and bounded shear modes

15 September 2026. AUTHOR PROOF, unreviewed, for Theorems 2 and 3 below.
The terminal full-source K>=3 completion assertion remains OPEN.
Branch: worker/r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914.
This note continues checkpoint 1 (43123a3); it does not rework K=2.

## Working packet

TERMINAL CLAIM: exclude every nonsparse, shape-deforming completion for
K>=3 uniformly in Q, all profiles and all coefficient-zero strata.
ESTABLISHED: reviewed R4-6 sections 5-8, particularly its actual faces and
coefficient bounds; checkpoint 1's source ideal I_hat and grading. The
R6 note's Theorem 3 gives the e=1 tangent kernel, not the e=0 kernel.
FIRST GAP: determine all e=0 polynomial infinitesimal deformations before
claiming a normalized residual system is rigid or has origin-only support.
FALSIFIER: a polynomial H outside (3) whose two brackets are divisible by
r^(b-2), or a claimed bounded mode that crosses a coefficient bound.
FORBIDDEN: treat a formal root as a polynomial coordinate; infer nonlinear
integrability from tangent existence; discard zero middle coefficients;
transfer the B16 (C_d) ideal or its variable-power certificates by analogy.
CHECK: check_r7_alpha1_e0_kernel.py, with independent bracket-matrix kernels;
its label enumeration imports check_r7_alpha1_graded_source.py. No GB.

T1-T3 are used as in checkpoint 1: no uniform fixed exponent is presumed;
primaryness is a property of a precisely presented ideal, not a tangent
count; local or contact information never replaces the full source rows.

## 1. Notation and the complete e=0 kernel

Fix any reviewed R4 label/profile with K>=3. Put

  R=bQ+P, s=b-2=a+c-1,
  F0=r^a v^e U(r^Q v^R), G0=r^c v^(1-e) V(r^Q v^R),
  U(0)V(0)!=0, J(F0,G0)=chi r^s, chi!=0.                (1)

All nonzero scalar factors, including epsilon, are incorporated in U,V.
For e=0 one has c>a. Choose one formal a-th root of U(0), consistently,
and set S=F0^(1/a) in r C[v][[r]]. For each a<=u<c define the POLYNOMIAL

  T_u = [F0^(u/a)]_(r<c).                              (2)

Here the bracket means discard every term of r degree at least c; only
finitely many terms remain, each with polynomial v coefficient. Choosing
a different root multiplies individual T_u by nonzero constants and does
not change their span. No assertion is made that S itself is polynomial.

**Theorem 2 (complete e=0 kernel).** The set of polynomial H for which
both {F0,H} and {G0,H} are divisible by r^s is exactly

  H_0 = C + sum_(u=a)^(c-1) C T_u + r^c C[r,v].         (3)

Every polynomial infinitesimal deformation satisfying

  J(delta F,G0)+J(F0,delta G)=0

is, uniquely up to adding a constant to H, of the form

  delta F={F0,H}/(chi r^s),
  delta G={G0,H}/(chi r^s), H in H_0.                  (4)

For completion tangents one intersects (4) with the full coefficient
bounds, rather than asserting all H in (3) have bounded images.

*Proof of (3).* The coefficient of r in S is a nonzero constant. Thus
r can be recovered recursively as a series in S with coefficients in
C[v], and r^c C[v][[r]]=S^c C[v][[S]]. This is only a formal coordinate
change used to test a finite divisibility condition.

In coordinates (S,v), F0=S^a and
G0=S^c v W(S,v), where W is a formal series with W(0,v) a nonzero
constant. The Jacobian change factor S_r is a unit. Hence
{F0,H} in (r^s) is equivalent to H_v in (S^c). Consequently

  H = sum_(u=0)^(c-1) h_u S^u + S^c H1(S,v), h_u in C.  (5)

We have ord_S(G0_S)>=c-1 and G0_v=S^c times a unit. In
G0_S H_v-G0_v H_S the first term therefore has order at least
2c-1>=a+c-1=s. The second is divisible by S^s exactly when
H_S is divisible by S^(a-1). In (5) this is precisely
h_1=...=h_(a-1)=0. Transforming back and reducing modulo r^c gives
(3), since S^u modulo r^c is exactly (2). A polynomial whose formal
r-adic order is at least c is divisible by r^c in C[r,v], so this last
step is actual polynomial descent, not just fraction-field membership.
Every implication was reversible. The argument used no middle coefficient.

*Proof of (4).* Put omega=delta F dG0-delta G dF0. Direct differentiation
gives d omega=[J(delta F,G0)+J(F0,delta G)] dr wedge dv. A closed polynomial
one-form omega=A dr+B dv has a polynomial primitive: integrate A(r,0)
in r and then B(r,v) in v from 0 to v; closedness verifies both partial
derivatives. Thus omega=dH with H polynomial, unique modulo constants.
Solving these two linear equations using J(F0,G0)=chi r^s gives (4).
Conversely (3) makes the quotients polynomial, and omega=dH then gives
the linearized equation. This proves all assertions. QED.

For a>1 the classes T_u with a not dividing u are genuine truncated
fractional-root modes. It is not correct to replace (3) uniformly by
C[F0]+r^c C[r,v]. Some labels have no such u; the theorem does not presume
that this enlargement occurs at every label.

## 2. Exact bounded monomial modes, including every zero stratum

For either e, let j_F be the smallest positive index of a nonzero
coefficient of U. It exists because deg U=K and its top coefficient is
nonzero. Choose 1<=p<=s, and put u=s+1-p. The Hamiltonian H=r^u gives,
up to the nonzero scalar -u/chi, the candidate tangent

  delta F=r^(-p) F0_v, delta G=r^(-p) G0_v.             (6)

**Theorem 3.** The pair (6) is polynomial exactly under these conditions:

  e=1: p<=a;
  e=0: p<=min(c,a+j_F Q).                             (7)

Whenever (7) holds, it is a bounded positive-deficit completion tangent,
including every top-row and tied-coefficient constraint. Its common
coefficient deficit is pR-Q>0. These directions are independent for
distinct p and are outside fixed-t, fixed-profile transport, where
t=epsilon r v^b. In particular p=1 is always available at every label.

*Proof.* At e=1 the lowest term of F0_v is a nonzero multiple of r^a.
The central G0 term has v degree zero, and every differentiated noncentral
G0 term has r degree at least c+Q>a. Hence the smallest r degree among
the two derivatives is a. At e=0, G0_v starts at r^c and F0_v starts at
r^(a+j_F Q). Distinct face terms have distinct r degrees, so no such
leading term cancels. This proves both directions of (7), including
profiles with arbitrarily many zero middle coefficients.

Any differentiated face monomial r^i v^h becomes r^(i-p) v^(h-1).
Polynomiality has just been checked. Its r degree is strictly below m or
n, and its v degree is at most bm-1 or bn-1, respectively. Since the
original monomial was tied, its new coefficient deficit is exactly
pR-Q. This is positive because R=bQ+P and b>=3, p>=1. Thus the lower
bounds also hold and no tied coefficient, including a zero one, changes.
The tangent identity follows from (4)'s closed-form calculation, which
works for either e; equivalently differentiate the exact Laurent shear
(r,v)->(r,v+z r^(-p)) at z=0. The source chi r^s stays fixed under it.

Distinct p give distinct deficits; the pairs are nonzero, so they are
linearly independent. Finally the one-form of a fixed-t profile variation
has zero dv component at fixed t: both variations and both v derivatives
are proportional to (t^m A'(Z),t^n B'(Z)). But H=r^u has
(derivative H with respect to v at fixed t)=-bu r^u/v !=0. Thus (6)
cannot be such a variation. No nonlinear polynomial integrability is
inferred from this tangent statement. QED.

## First gap

Theorems 2 and 3 are complete author proofs. They do not settle whether
mixed shape/source deformations can solve the full nonlinear system.
The terminal gap is still sigma in sqrt(I_hat) of checkpoint 1, or a
proved equivalent gauge-normalized residual assertion at K>=3.
The next checkpoint tests nonlinear polynomial descent along (6), rather
than stopping with its infinitesimal existence.

## Controls and validation

The checker computes the two-divisibility kernel directly by exact matrix
rank at six finite local shapes, with a zero-middle example. These local
shapes test the divisibility argument; they are NOT asserted to be actual
K>=3 profiles with the required monomial Jacobian. Separately, direct
Jacobian differentiation checks the closed-one-form identity and actual
monomial-Jacobian controls. The universal proof, not these finite models,
is the evidence for the quantified assertion.
The complete support threshold and every coefficient bound are checked
on 297 admissible K>=3 labels, at dense and endpoint-only support strata:
2732 bounded modes. The checker's output is 323230 exact PASS checks in
0.952 seconds. P1-P3 all pass; no mathematical prediction failed.
Its sibling checker is an explicit dependency, not a hidden imported CAS.

The R6 fixed-t exclusion cannot remove (6), as Theorem 3 proves. The
formal root S is used only modulo r^c; treating it as a polynomial
coordinate would fail the literal-descent control. Abhyankar, composition
and automorphism examples do not satisfy the imported source and degree
hypotheses; the finite-row, extreme-row and near-Keller controls do not
satisfy the full row conditions. These are hypothesis audits, not new
replays of archived coefficient lists. The actual source rows have not
been truncated or declared redundant. No repository-wide gate or
independent referee approval is claimed.
