# Two-ended equations, the first cross row, and the exact remaining JD statement

Date: 2026-09-16. Author: GPT-6 Astra Pro.
Status: PROVED-HERE means author-level symbolic proof in this packet, with independent review pending; no institutional promotion. The universal divisibility assertion JD is OPEN.

## 1. Frozen imports and literal ring

Use X1's weight-halfspace theorem at commit 777467962092a1060b9a8e94de28f9f89c12368c, `research/general-pq-carry-20260911/r15/x1-poisson-counterexample/05-unbounded-theorem-or-counterexample.md`, as IMPORTED-AUTHOR-PROOF. It says that each coordinate of a bracket-one pair in B_n has both strictly positive and strictly negative weights. No unrestricted normalization is imported.

For B_2=C[q,w,r]/(q^2 r-T), T=w(w-1), localization at q is faithful. Write

    F=sum_k q^k H_k(w), G=sum_l q^l K_l(w).

These are finite sums and membership in B_2 is exactly

    T^ceil(-k/2) divides H_k for k<0,
    T^ceil(-l/2) divides K_l for l<0.

The bracket is

    {q^k H,q^l K}=q^(k+l+1)(k H K'-l H' K).             (1)

Consequently the COMPLETE, untruncated equation {F,G}=kappa is

    sum_(k+l+1=s) (k H_k K_l'-l H_k' K_l)
        = kappa if s=0, and 0 otherwise.                (2)

Every finite tail must obey (2), not merely the high equations or a finite jet.

## 2. Both ends: the bottom common factor has compulsory roots

Let the maximal weights be b,d>0 and minimal weights -A,-C<0. The unique extremal rows in (1) have weights b+d+1>0 and 1-A-C<0. Thus BOTH vanish. With g=gcd(b,d) and h=gcd(A,C), unique factorization gives

    H_b=alpha R^(b/g), K_d=beta R^(d/g),
    H_-A=gamma S^(A/h), K_-C=delta S^(C/h),             (3)

for nonzero constants and polynomials R,S. Constant R is allowed. Polynomial S is nonconstant because its powers are divisible by T.

There is a sharper literal-ring conclusion:

    T^ceil(h/2) divides S.                              (4)

Proof. Set a=A/h,c=C/h. At either simple root j=0,1 of T, let m=ord_j S. Membership says a*m>=ceil(h*a/2) and c*m>=ceil(h*c/2). For an integer m either inequality is equivalent to m>=ceil(h/2): if h is odd and m<=floor(h/2), even its unrounded right side is larger than a*m. The even case is immediate. This proves (4) at each root. Conversely (4) supplies the required endpoint orders for both powers.

This calculation also holds with ceil(h/n) for B_n WHEN the bottom common-power relation is known. The automatic vanishing of the lowest shifted row used above is specifically guaranteed for n=2; it must not be silently asserted for every n>=3.

## 3. The first nonzero cross-weight row at both regularity points

Put U_2=H_-2/T and V_2=K_-2/T, with absent rows interpreted as zero. Evaluating the s=0 equation of (2) at j=0,1 gives exactly

    H_1(j) V_2(j)-U_2(j) K_1(j)=kappa/T'(j).           (5)

Proof. The contributing indices satisfy k+l=-1. For k=1,l=-2, the surviving contribution is T'(j)H_1(j)V_2(j); for k=-2,l=1 it is -T'(j)U_2(j)K_1(j). The pairs (0,-1),(-1,0) retain a factor T. For every other pair the negative row is divisible by T^2, so its derivative still vanishes at j. These are all integers k,l, so no tail has been omitted.

In particular the two determinant values in (5) are -kappa and +kappa. This is a genuine coupling of positive and negative rows at BOTH roots; it is necessary, not sufficient. It neither constructs decomposable data solving (2) nor forces top exponent divisibility.

## 4. What Attack A does and does not settle

Equations (2)-(5) keep the top relation, bottom relation, compulsory bottom divisibility and first nonzero cross row simultaneously. The unsupported step remains

    these conditions for an actual finite pair imply b|d or d|b.   (JD)

No implication of this form was proved. The signs and multiplicities in (4)-(5) are compatible with nontrivial coefficient data; no contradiction is asserted from them alone. The exact conditional termination, once JD is supplied, is in note 03.

## 5. Minimal-falsifier guard and imported exact control

The actual-weight (2,3) analysis at commit 7574fda5ad0636b89e988bd2ee53bc2959aa42d2, `research/oneshot-plucker-newton-20260916/03-exact-top-2-3-prefix.md`, already supplies the Laurent pair

    F*=q^2 w^2+q^-1,
    G*=-(2/3)q^3 w^3-w,
    {F*,G*}=1.

Its field degree is three, but F* is NOT in B_2: its negative coefficient 1 is not divisible by T. It is a NEGATIVE-CONTROL for leading-row or Laurent arguments, NOT a JD falsifier in the required ring. This packet does not claim that control as a new discovery.

The later file `04-two-critical-values-and-nodal-pencil.md` on the same commit goes farther for actual (2,3) pairs: it forces a marked two-critical-value polynomial and actual nodal boundary cubics. Those results remain IMPORTED-AUTHOR-PROOF. A cusp-only restart would discard already available information. The remaining all-tail system and coverage are recorded in notes 04-05.

## Evidence

`scripts/verify_u3.py` checks (1) against the independent ambient Poisson formula, checks the all-index rounding assertion on finite regressions, and independently extracts the weight-zero coefficient to verify (5) on full finite Laurent polynomials. The proofs above establish their stated symbolic scope; finite regressions do not prove JD.
