# R8-3: the contact-mass-two, no-simple-A degree-nine boundary is empty

**Hypotheses.** A FULL corrected normalized polynomial scalar GGV solution
over C, m=c=0, b!=0, q monic, d=deg q>=4, deg A=2d,
q(0)=q'(0)=A(0)=0, A'(0)=b, [y^2]A=0. Contact multiplicities sum to
h=2, and there are no simple-A noncontact locations (s=0). All other
nonzero q-roots are regular noncontacts, with arbitrary multiplicities
until forced otherwise. BOTH leading roots and BOTH contact partitions
(one double contact or two simple contacts) are retained. **AUTHOR PROOF**,
not independently reviewed: the new fixed boundary d=9 is empty. An
all-degree h=2,s=0 corollary explicitly uses the supplied d<=8 certificates.
The arbitrary mixed-sector R8-3 target remains OPEN.

    TERMINAL: arbitrary mixed c=0 exclusion, all d, both m strata/roots.
    ESTABLISHED: reviewed C1/C2 reconstruction and contact congruence,
      R5 origin coefficient, R6 full-residual bounds.
    FIRST GAP: higher contact/simple-A mass, and the m!=0 stratum.
    FALSIFIER: a failed univariate resultant or a missed t=1 contact.
    FORBIDDEN: dropping collision strata; local data => full E; using
      a modular nonmembership test as a rational conclusion.
    CHECK: check_r8_mixed_h2_boundary.py; original-square and polynomial
      definitions, univariate resultant and independent Sylvester determinant.

Branch: worker/r8-mixed-full-residual-publication-astra-20260916.
Main base: 4a7add6104d021c2f2f3b0e903f66d15096b56c9. This follows the new
minimal-pole-mass theorem at b85fc2feaebdc6710f4be9a9b863f0fcc3b6bb20;
it is a distinct h=2 sector, not a replacement for its hypotheses.
Relative references are in research/general-pq-carry-20260911/.
[B] r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md, Theorem 3,
and controller-uniform/reviews/r6-mixed-moment-astra-opus.md.
[C1] r3-resj-uniform-astra-c1-20260914.md, section 3, (4)-(6).
[C2] r3-resj-uniform-astra-c2-20260914.md, section 1.
[R5] r5-mixed-contact-divisor-gpt-6-astra-pro-20260914.md, Lemma 1.
No rational Groebner basis, new global-connection theorem, or independent
referee promotion is used. The finite d<=8 result is needed ONLY by the
last corollary, not by the d=9 proof or the equality lemma.

## 1. Equality in the full-residual bound reconstructs q

For this lemma alone allow arbitrary h,s, retaining m=c=0 and b!=0.
Write q=y^k HJ, P=H^2 S, T=N/P, and

    W=2y(N'P-NP')+NP+2yN^2,
    lambda=theta(2theta-1), theta^2=d/3.

Let j=deg J and u=deg rad J. The reviewed full-equation theorem [B] gives

    2d<=6h+u+2s+1,
    y^(2k-2) J^2/(rad J S) divides W/S,
    deg(W/S)=4h+s-1, lc(W/S)=lambda.                  (1)

**Lemma.** If d=5h+2s-k+1, then J is squarefree and

    W=lambda y^(2k-2) J,
    q=y^(2-k) H W/lambda.                            (2)

Proof. Since u<=j and d=k+h+j, equality in the weaker degree bound
forces u=j in (1). The divisor in (1) is then y^(2k-2)J/S and has degree
4h+s-1, exactly the degree of W/S. Monicity of H,J,S and the nonzero
leading coefficient lambda give (2). For k>2 the negative exponent is
harmless: (2)'s first identity proves the required divisibility by y.
This argument keeps all multiplicities until u=j proves squarefreeness.
It uses the complete residual via [B]; the CRT relaxations need not obey it.

## 2. The d=9 boundary and one exact contact congruence

Return to h=2,s=0. The bound d<=5h+2s-k+1=11-k forces k=2 when d=9.
Equality holds, j=5, J is squarefree, and (2) becomes q=HW/lambda.
The reduced denominator has degree four. The exact origin order of T
and its infinity coefficient [C2,R5] force

    T=N/H^2, N=y^2(theta y+u), theta^2=3, u!=0.        (3)

Rescale one nonzero contact to 1, preserving monicity as in the preceding
note. Write H=(y-1)(y-t), with t!=0; t=1 is explicitly allowed. Then
lambda!=0 and gcd(N,H)=1. At the origin, definitions (2),(3) give

    eta=[y^2]q=5u t^3/lambda, tau=[y^2]T=u/t^2.

The exact original-square row is E_5=-4b eta^2-20b^2 tau. Therefore

    b lambda^2=-5u t^8.                              (4)

The [C1] contact congruence at m=0,s=0 is

    3(q/H)^2 U+2b=0 mod H^2, U=N+2HH'.

Here division by y is legitimate modulo H^2, since H(0)!=0. Compute W
from its definition: W=2yN(N-2HH') mod H^2. Inserting q/H=W/lambda
and (4) in that congruence proves the necessary polynomial divisibility

    H^2 divides F,
    F=6y^2 N^4(N-2HH')-5u t^8.                       (5)

This retains the entire contact multiplicity: H^2=(y-1)^4 when t=1.
The checker obtains (5) by polynomial division from W, not by asserting
its remainder. No sufficiency for E=0 is claimed.

## 3. Distinct contacts: an exact univariate certificate

Assume t!=1. Since N(1)N(t)!=0, F'(1)=F'(t)=0 in (5) imply

    A1=17theta+12u-2(t-1)^2=0,
    A2=17theta t^2+12ut-2(t-1)^2=0.                   (6)

Indeed the respective nonzero factors are 6(theta+u)^4 and
6t^10(theta t+u)^4. Now

    A2-t A1=(t-1)(17theta t+2(t-1)^2).

Consequently u=-17theta(t+1)/12 and theta=-2(t-1)^2/(17t).
The leading equation theta^2=3 yields

    p(t)=4(t-1)^4-867t^2=0.                           (7)

After the same substitution, reduction of F(1) modulo theta^2-3 is
(theta/4608) g(t), where

    g(t)=32640t^8(t+1)-(17t+5)^5.                     (8)

Thus p and g must share a complex root. Their EXACT integer resultant is

    Res_t(p,g)=-1147522142554245979158448422995497833679616 !=0. (9)

This contradicts (7),(8). The inputs (7),(8), rather than a compressed
opaque payload, specify the complete finite calculation. The checker
independently constructs their 13-by-13 Sylvester matrix and computes
its determinant by exact integer arithmetic, agreeing with (9). This
fixed certificate proves this fixed sector; no all-d inference is made
from a finite pattern or a modular nonmembership calculation.

## 4. Colliding contacts: no division by t-1

Set t=1, so H=(y-1)^2. Divisibility (5) implies F(1)=F'(1)=0.
Because N(1)=theta+u!=0, its first derivative gives u=-17theta/12.
Direct substitution in F(1), with theta^2=3, then gives

    F(1)=29515theta/4608 !=0.                         (10)

This contradiction handles the double contact. No assertion based on
vanishing at distinct roots was applied to H=(y-1)^2.

**Theorem.** The d=9, m=c=0, b!=0, h=2,s=0 sector is empty, for both
leading roots, both contact partitions, and arbitrary initial regular
noncontact multiplicities. They were forced simple by the full bound.

## 5. Conditional all-degree corollary and verification

The complete bound gives d<=11-k<=9. The theorem excludes 9. Together
with the controller's supplied characteristic-zero C_d certificates for
d=4,...,8 on m=c=0, this excludes h=2,s=0 at EVERY degree in the stated
system. The low-degree certificates are explicit inherited inputs,
not rerun or independently certified by this checker. The general
m!=0 sector, or h=2 with simple-A locations, is not thereby excluded.

Frozen predictions: (4), contact modulus (5), factors (6), resultant
(9), and the collision value (10). All load-bearing expressions are
computed from the displayed polynomial definitions. The finite result
is corroborated by a separately constructed Sylvester determinant;
no rational Groebner basis or repository-wide gate is run.
The checker returned 29 PASS, 0 FAIL in 0.360 seconds. An initial
implementation read a coefficient from a factored N; expanding N before
coefficient extraction repaired that test. No mathematical formula changed.

## First gap

The two new notes exclude minimal pole mass for h=1 uniformly and the
last h=2,s=0 boundary. Neither supplies a contradiction for arbitrary
h,s or m!=0. In a nonsaturated degree bound, W/S has an additional
factor and formula (2) does not follow. That factor cannot be set to a
constant or omitted; the original arbitrary mixed-sector target is OPEN.

## Controls

Both leading roots are retained through theta^2=3; the t=1 zero stratum
has its own proof. All divisions are by b, y modulo H^2, lambda, t,
theta, or N-values already proved nonzero. No translation or reality
assumption is made. The b=0 homogeneous families and the degree-zero
arbitrary-b example remain outside the forbidden hypotheses. The d=48
CRT family need not satisfy (1), so it is not a counterexample or a
permitted replacement for a full solution. The completion, finite-row,
(32,48) near-Keller and extreme-row controls have no new chart-to-scalar
map in this note. The Abhyankar, triangular and zero-Jacobian checks
remain out-of-class controls, not evidence of a chart transfer or a
perfect-power theorem. No independent-review or B16 promotion is claimed.
