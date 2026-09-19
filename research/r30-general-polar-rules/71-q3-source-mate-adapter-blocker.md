# q=3 source/mate adapter — exact bounded blocker

19 September 2026. **EXACT-COMPUTATION-SCOPED / SOURCE BRIDGE OPEN.**
Companion checker: check_q3_source_mate_adapter_blocker.py. This note is
frozen at main
754cc0b5f7f89f17be19bf167e2a24f3e2bbe822. It does not edit PLAN.md or
docs/proof-graph.yaml, and it makes no Keller or JC2 claim.

## Frontier question

The retained-prefix q=3 calculation (notes 60/61) gives primary polar order
27 for the displayed [0,4] x [0,6] coefficient family when

    lambda = d0+b1+beta*c2+2*beta*a3-beta^3-2*gamma*delta != 0.

The source/mate adapter would have to prove, from a legal literal q=3 RNS
source (P,Q) with polynomial Q and J(P,Q)=1, that legal source/target
operations reach that family and its retained prefix. Notes 24/25 isolate the
first unsupported implication as

    literal q=3 RNS Keller source
      => maximal-span face + nonzero direct m=1 row + constant common prefix.

The exact evidence below does not produce a legal Keller counterexample. It
does produce two bounded controls showing why the missing implication cannot
be replaced by support, face, polynomiality, or a finite terminal shadow:

* a P-only retained-prefix control has an exact affine critical point, so it
  cannot be the first coordinate of any Keller pair;
* an actual polynomial RNS-shaped pair has the expected terminal leakage and
  can match the constant-Jacobian rows farther by a support-legal correction,
  but its exact Jacobian is still not one.

Thus the source-to-chart/mate adapter remains a precise blocker rather than a
refuted theorem.

## 1. P-only prefix control, with an exact critical-point certificate

Set

    H = y^2*(x^2*y-1),
    K = H+y+x*y,
    P_ctrl = K^2+K+x.

Expanding gives

    P_ctrl =
      x^4*y^6 + 2*x^3*y^4 - 2*x^2*y^5 + 2*x^2*y^4
      + x^2*y^3 + x^2*y^2 - 2*x*y^3 + 2*x*y^2
      + x*y + x + y^4 - 2*y^3 + y.

Every monomial lies in [0,4] x [0,6], and the northeast coefficient
[x^4*y^6]P_ctrl is one. In the literal (1,2) toric chart

    x=T*Z,  y=T^(-2)*Z^(-1),

the exact support identity is

    T^4*K = (Z-1)/Z^2 + T^2/Z + T^3.

Writing Z=1+u, the zero-prefix equation is

    E(u,T) = u/(1+u)^2 + T^2/(1+u) + T^3 = 0.

The truncation u_0=-T^2-T^3 has exact residual

    E(u_0,T)
      = T^4*(T+1)*(T^4+T^3-2*T-1)/(T^3+T^2-1)^2.

It has order four, so the selected face root has common prefix

    h(T)=1-T^2-T^3+O(T^4).

For P_ctrl=K^2+K+x, both near-face roots have K=O(1) in this chart;
the extra x=T*Z changes T^4*K only from order four onward. Hence the
coefficients through T^3 are governed by the displayed E equation on both
roots. This is the exact support/face control needed here; it is not a
claim that the P-only polynomial has a Keller mate.

The P-only status is certified, rather than inferred. Over Q, a lexicographic
Groebner basis of (partial_x P_ctrl, partial_y P_ctrl) is the following pair:

    L = 13190086*x - 20717856*y^8 + 106378992*y^7
        -126966096*y^6 + 1835028*y^5 - 23227476*y^4
        +76705800*y^3 + 19220520*y^2 - 11699057*y + 15870997,

    R = 32*y^9 - 144*y^8 + 96*y^7 + 108*y^6 + 24*y^5
        -72*y^4 - 72*y^3 - 9*y^2 - 32*y - 23.

The ideal is proper and zero-dimensional: the checker verifies that this
basis has nonzero remainder on reduction of one and is zero-dimensional. Since R
is nonconstant, it has a complex root, and L then supplies an x value.
Therefore P_ctrl,x=P_ctrl,y=0 at an affine complex point. For every
polynomial Q,

    J(P_ctrl,Q)=P_ctrl,x*Q_y-P_ctrl,y*Q_x=0

at that point. No Q can make this J identically one. This exact
critical-point certificate is why this control cannot be promoted to a legal
RNS/Keller source or a counterexample to the source bridge.

It does establish the narrower negative statement needed for the adapter:
literal support, a normalized maximal-span face, and a nonconstant prefix do
not by themselves imply a legal mate, nor do they justify deleting the
prefix by a formal local recentering.

## 2. Actual polynomial native shadow, still not Keller

The following is an actual polynomial pair in the same literal native
RNS-shaped rectangles used by the reviewed control in note 04. Put

    z=x^2*y,  H=y^2*(z-1),  15*c^3=1,

and define

    P = H^2 + 2*c*x,

    Q = H^5+H^4+c*x*(5*H^3+4*H^2)
        +c^2*x^2*(4+(15/2)*H).

The checker verifies that P lies in [0,4] x [0,6], Q lies in
[0,10] x [0,15], and both northeast coefficients are one. Use

    x=T*Z, y=T^(-2)*Z^(-1), Z=1+T^4*W.

The exact series through T^6 are

    P = W^2+2*c*T-4*W^3*T^4+2*c*W*T^5+O(T^7),

    Q = W^5+W^4+c*(5*W^3+4*W^2)*T
        +c^2*(4+(15/2)*W)*T^2
        -(10*W^6+8*W^5)*T^4
        -c*(25*W^4+12*W^3)*T^5
        +8*c^2*W*T^6+O(T^7).

The first terminal row has nonzero leakage h_1=c at the common critical
factor gcd((W^2)', (W^5+W^4)')=W. The exact affine Jacobian is

    J(P,Q)=15*c^3*z*(3*z-2),

so, after 15*c^3=1,

    J(P,Q)-1=(z-1)*(3*z+1) != 0.

This is therefore not a legal Keller source. It is nevertheless an exact
polynomial control: support and polynomiality, together with the endpoint
terminal rows, do not force the global Jacobian equation.

Moreover the support-legal correction

    Q_plus = Q+(2/7)*x^7

still lies in the same Q rectangle and leaves the displayed leading face and
first leakage row unchanged. Its exact defect becomes

    J(P,Q_plus)-1
      = -(z-1)^2*(12*z^3+4*z^2+4*z+1).

Thus the native correction postpones the transformed terminal mismatch from
the first post-endpoint row T^6 to T^10; it does not produce a Keller pair.
The correction is a bounded exact warning against replacing the full
constant-Jacobian equations by a finite terminal truncation.

## 3. Adapter disposition

The two controls are deliberately different:

* P_ctrl is P-only. Its exact critical point proves that it is not a
  source with a polynomial Keller mate.
* (P,Q) and (P,Q_plus) are actual polynomial pairs with the native
  rectangles, but their exact Jacobian defects prove that they are not
  Keller pairs.

Neither is a legal source-faithful falsifier. Together they locate the first
unsupported bridge precisely: one must use the full J(P,Q)=1 equations,
the actual RNS passport/source operations, and the mate boundary data to
derive the retained-prefix/native coefficient image. A formal Laurent
recentring, a P-only prefix control, or a finite native shadow is not that
derivation.

Consequently note 60's local primary order 27 remains a conditional consumer.
This note neither proves nor refutes coverage of all q=3 passports, the
constant-prefix assertion, global properness, or the existence of any
nonconstant-prefix Keller source.

## Replays and frozen inputs

The new exact replay is

    python3 research/r30-general-polar-rules/check_q3_source_mate_adapter_blocker.py

and the independent native-pair replay is

    python3 research/r24-common-prefix/check_native_degenerate_cusp_control.py

The latter reports PASS and is a finite exact identity check, not a Keller
certificate. Frozen cited bytes at this base are:

    3d39661bd9adaeb86ba53e5c9e2f38051e194e3bc4ed028ea29f2a4de6e74404  24-q3-source-bridge-current-main-obstruction.md
    adbcd3861df7b001897f70d02ca4eaeff3aa253e16845f696d3948e7c3346f4  25-q3-source-bridge-current-main-obstruction-luna-review.md
    cac7bfceed54785d8ea55622d0e26be26ec0276e8aad9b031bc54735e6d98484  60-q3-prefix-retaining-uniform-primary-candidate.md
    c1c774c72d155c700bdcf8948895ef378669d68416a3f41920ff03868bf9807d  61-q3-prefix-retaining-uniform-primary-luna-review.md
    ffeb0d83d7c61174bceec2091216c1714197705e1081ccb201ddd600cfc25289  62-q3-retained-native-compatibility.md
    dda139cc2b848474552c9a0925bbc8990573cf2c05e66776e55be49117d4ed15  65-q3-conditional-leaf-fixed-cell-hard-stop.md
    3d91ea54e5752568ccec2c53196d009756f538022ee19ca6374c9917067a6371  66-q3-conditional-leaf-fixed-cell-hard-stop-luna-review.md
    46d9e8e3c2f7b5010195436ec3b0bdd002ab0acfa4061dfb4d13f97e6d075efb  67-q3-conditional-leaf-fixed-cell-hard-stop-luna-review.md
    a767bf6b61e7de9aeb955bbd26d87013f3406afcab6af73f8e259eabc9925d52  04-native-degenerate-cusp-control.md
    bd7087e88131912e325fb0c27a8f6c1fdfac896df265b4e5448aeb0700222e4b  check_native_degenerate_cusp_control.py

**Candidate verdict:** exact bounded source/mate obstruction; source-faithful
q=3 adapter remains OPEN. A fresh independent Luna Max review is required
before this note is used as a load-bearing input.
