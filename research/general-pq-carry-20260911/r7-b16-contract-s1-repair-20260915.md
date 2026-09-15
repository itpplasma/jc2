# R7 contract repair: exact s=1 resultants and the three-term corollary

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF**, independent review
pending. Base main `62278980268ee769e6295d32f57037064457132f`.
This supplies the missing elimination in item 7 of
`controller-uniform/reviews/r3-resj-uniform-astra-A-r4-continuation-opus.md`.
The earlier unproved resultant assertion is not an input to this proof.

TERMINAL CLAIM: exclude the s=1 cyclic three-term family, then combine the
new s=3 proof with the complete support and pole-budget reductions.
ESTABLISHED: corrected normalized GGV square [D], scalar-unit descending
recursion [M], and the reviewed support theorem [A], only at its d>=4 scope.
FIRST GAP: arbitrary mixed profiles with more terms, and b*eta!=0, remain
open. No uniform (C_d), B16, or JC2 conclusion is claimed.
FALSIFIER: a full solution in the stated family; a nonzero high row; or
failure of either exact resultant or of their stated gcd.
FORBIDDEN INFERENCES: deleting p=0 or h=0; identifying eta with m;
specializing theta to finitely many values to prove the symbolic claim;
quotienting by b before assuming b!=0; treating fraction-field denominators
as harmless without showing they are nonzero on the entire allowed domain.
CHECK: `check_r7_b16_s1_repair.py --emit certificate.json`.
22 PASS, 0 FAIL, 4.020 seconds; a 55-second hard cap; no Groebner basis.
The emitted JSON contains EVERY coefficient of P,Q3,Q4, both resultants
and the gcd. Canonical JSON SHA256 (sorted keys, separators comma/colon):
`336f448a778a931c7cde9f4b5a4921b8b48faf5c7970fac9010bf5dea0e73fac`.

## 1. Statement and zero strata

Use m=q(0)=mu3, b=A'(0)=mu2 and eta=[y^2]A, as in the canonical contract.
Assume the full corrected normalized system, m=eta=0 and b!=0.
For r>=3 odd put k=(r+1)/2, d=k+2r=(5r+1)/2.

**Theorem 1.** No such solution has q=y^k(y^(2r)+p*y^r+h), for any p,h.

If h=0, ord_0 q>=k+r, contradicting d>=2 ord_0 q, proved by the
origin/pole budget in the s=3 companion note. If p=0 and h!=0, the
only active drop is 2r, whereas wt(b)=2d-1=5r. Scalar-unit recursion
makes b a homogeneous polynomial in h of weight 5r; since 2r does not
divide 5r, b=0, a contradiction. No division by p or h has occurred.
Now p!=0,h!=0. A nonzero scaling of y, followed by monic normalization,
sends p to 1 and h to h/p^2. It preserves the marked origin and b!=0.

Set z=y^r. The grading forces A=yU(z), deg U=5, U(0)=b, and

    V=z(z^2+z+h)^2=q^2/y,
    r=(6theta^2-1)/5, a=1/(4(1-2theta)), theta^2=d/3,
    F=E/y^2=6(U-V/4-b/6)^2-4U(U+r*z*U')-b^2/6+bV.        (1)

Here theta is real, |theta|>1, at BOTH roots. Equation (1) follows by
substitution in the ORIGINAL square; E=0 implies every coefficient of F=0.
All coefficients of q may be complex. No reality of h is assumed.

## 2. A fully specified finite arithmetic circuit

The following definitions specify exact polynomials, not unnamed inputs
awaiting an elimination. They are the recipe used by the standalone checker
to emit the expanded certificate; no repository solver is imported.
Work over Q(theta)[h], with coefficient extraction in z.
Start with U=a*z^5. For j=4,3,2,1, in that order, replace

    U <- U - ([z^(5+j)]F(U,0))/pi_j * z^j,
    pi_j=(4-4r(5+j))*a-3.                                (2)

Here F(U,0) means exactly the square expression (1) with b=0 and current U.
Then set

    b=-([z^5]F(U,0))/(3theta),  U <- U+b.                 (3)

The four pivots pi_j, in the order used, are

 (54theta^2-30theta+1)/(5(2theta-1)),
 2(24theta^2-15theta+1)/(5(2theta-1)),
 3(14theta^2-10theta+1)/(5(2theta-1)),
 2(3theta-2)(6theta-1)/(5(2theta-1)).                       (4)

The leading row is identically zero. In row 5+j the new coefficient of
U has exactly pivot pi_j. In row 5, the fact that U(0)=b changes the
pivot to (2-20r)a-3/2=3theta. Thus (2),(3) are FORCED for every full
solution; they are not a further normalization. Every pivot is nonzero
for |theta|>1. The quadratic numerators are positive there: for
(A,B,C)=(54,30,1),(24,15,1),(14,10,1), A>B>0,C>0 gives
A theta^2-B theta+C>0 when theta>1 and also when theta<-1.
All divisions in this construction are therefore by proved scalar units.

Let S_i=[z^i]F after (2),(3). Direct expansion gives S_i=0 for i=0
and i>=5, and S_1=b*P_rat with P_rat in Q(theta)[h]. Since b!=0, a full
solution must satisfy P_rat=S_3=S_4=0; we do not need S_2 for contradiction.
Define the exact integer-coefficient polynomials

    P = numerator(cancel(P_rat)),
    Q3 = numerator(cancel(S_3)), Q4 = numerator(cancel(S_4)),       (5)

using coprime numerator/denominator in Q[theta,h], positive normalized
scalar denominators. Their bidegrees (h,theta) are (2,17),(3,27),(3,25).
Every denominator in (5) depends only on theta and is a product of the
units (4), theta, 2theta-1 and rational constants. In particular no h
stratum is lost, and the leading h-coefficients are NOT inverted.
Equations (1)-(5), plus the checker, are an explicit small arithmetic-circuit
encoding of P,Q3,Q4; `--emit` also supplies their expanded monomial lists.

## 3. Exact decision, not a Groebner-input reduction

The two exact polynomials Res_h(P,Q3), Res_h(P,Q4) have degrees 105,101
in theta. Their gcd, up to a nonzero rational scalar, is

 (2theta-1)(3theta-2)^2(6theta-1)^2(6theta^2-1)^6
 *(14theta^2-10theta+1)^3
 *(24theta^2-15theta+1)^6
 *(54theta^2-30theta+1)^12.                                (6)

The checker derives (1)-(5) from the square, computes both resultants and
the exact gcd over Q[theta], checks divisibility by (6), and checks that
the two remaining quotients are coprime. No finite theta sample proves (6).
An independent original-y replay at r=19, k=10, d=48, theta=+4 and -4,
with every h retained, is an additional regression, not the universal proof.
The hash in the working packet freezes all expanded outputs, not just (6).

A common h-root of (5) would force BOTH resultants to vanish. This remains
true if a leading coefficient in h drops: using the full resultant does
not divide by that coefficient. Every factor of (6) is nonzero for
|theta|>1, by (4) and the obvious remaining linear/quadratic factors.
Thus there is no such theta and h. This proves Theorem 1.
After removing the scalar-unit factors, (6) gives exactly the formerly
unsubstantiated factor pattern (2theta-1)(6theta^2-1)^6.

## 4. The completed three-term consequence

**Corollary 2 (AUTHOR PROOF).** In the full system with m=eta=0,b!=0,
no profile q=y^k(y^(2r)+p*y^r+h) exists for ANY k>=2,r>=1,p,h in C.

Proof. The p=0 or h=0 arguments in section 1 apply directly (for p=0,
2r is even and wt(b)=2d-1 is odd); the monomial case is included.
For p,h nonzero the scalar-unit grading forces r | 2d-1, hence r is
odd and s=(2k-1)/r is a positive odd integer. Write T=y^(r-1)tau(z).
The origin estimate gives tau=O(z^(s-1)); infinity gives tau~theta/z.
There are at most two z-root locations, each of contact pole order at most
four when it is a double root, or at most two when it is simple. Thus a
common denominator has degree at most four, and a proper numerator degree
at most three. Therefore s<=4, so s=1 or 3. If s=1, k>=2 forces r>=3
and Theorem 1 applies; if s=3, the companion s=3 theorem applies, including
r=1. Both possible indices are now excluded by uniform certificates. QED.

**Corollary 3 (inherited support hypotheses).** For d=k+2r, k>=2,r>=3,
every full solution with
q=y^d+p*y^(d-r)+h*y^(d-2r)+m has b=0, at both roots, with unrestricted m.
Indeed if b!=0, [A]'s d>=4 support theorem gives m=eta=0 because the
active-drop gcd is at least three (or the support is empty, already giving
b=0). Corollary 2 then gives a contradiction. This imports exactly [A]'s
reviewed semigroup theorem, not any previously unsupported A4 resultant.

## Sources, first gap and controls

[D] `h2ii-family-resj-astra-20260914.md`, sections 3-4.
[M] `r5-resj-miner-astra-20260914.md`, sections 1-3.
[A] `r3-resj-uniform-gpt-6-astra-pro-A-20260914.md`, section 5,
Theorem 4 and Corollary 5; its initial Opus review, items 4-6.
Companion: `r7-b16-contract-s3-repair-20260915.md`, sections 2-4.
All imported sources are at the pinned base. New statements await an
independent review and must not be silently promoted on main.

FIRST GAP: no remaining gap in the two displayed arithmetic certificates
at their AUTHOR PROOF scope. The uniform arbitrary-support (C_d)/(Res_j)
statement is still open. Corollary 3 does not cover arbitrary m when the
active-drop gcd is one or two, nor profiles with more than three nonconstant
monomials. It does not exclude b*eta!=0 outside the support restriction.

CONTROLS: every zero coefficient p,h is handled before normalization;
no translation, no positivity assumption on h, and both theta signs are
retained. Repeated quadratic roots are not removed by a discriminant
saturation. S_2 is omitted only from a NECESSARY subsystem whose emptiness
is proved, not from a claimed equivalent solution presentation. The b=0
homogeneous and cubic families remain untouched. No mathematical prediction
failed in the final certificate. No independent referee or repository-wide
gate was run by this worker.
