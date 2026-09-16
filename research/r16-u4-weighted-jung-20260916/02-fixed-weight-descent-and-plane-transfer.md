# Fixed-weight termination and the precise plane-transfer boundary

Date: 2026-09-16. Status: AUTHOR-PROOF / CONDITIONAL as separated below; independent review pending. Terminal verdict OPEN.

## 1. On B_2, JD needs no weight change

Let S be the set of actual F,G in B_2 with {F,G}=1. X1 Theorem W proves that for every member of S both maximal weights b,d are positive and both minimal weights are negative.

PROPOSITION D. The following statements are equivalent:

(a) Every member of S satisfies b|d or d|b (the requested JD).
(b) S is empty.

PROOF. Only (a)->(b) needs proof. The top row gives F_b=q^b H, G_d=q^d K and bHK'-dH'K=0. With g=gcd(b,d), factorization gives H=alpha R^{b/g}, K=beta R^{d/g}.

If d=mb, then K=(beta/alpha^m)H^m. The actual target automorphism

    (F,G) -> (F,G-(beta/alpha^m)F^m)

therefore strictly lowers d and leaves b fixed. It stays in B_2 and preserves the bracket. A symmetric subtraction applies when b=md. No rational operation, root extraction, or weight change is involved. The strictly decreasing complexity is

    mu(F,G)=maxwt(F)+maxwt(G) in Z_{>=2}.

After each subtraction Theorem W again makes both summands positive. Consequently an infinite reduction sequence is impossible, while (a) would supply a further reduction at every step. This is a contradiction. QED.

Growth of the negative tails is irrelevant to this particular invariant. The concern that the optimal weight might change does not create an additional termination gap for the fixed B_2 theorem.

Conversely, if a pair exists, repeated top division MUST stop at a genuine JD violator. Thus searching nondivisible actual positive weights loses no existing pairs after legal target operations. It does not permit replacing actual (2g,3g) by (2,3): dividing a valuation by g is not a polynomial coordinate operation.

This is an equivalence for the control surface. It does not prove either side, and it does not cover arbitrary plane Keller pairs.

## 2. What the new negative-end theorem contributes

Note 01 proves, for every actual B_2 pair:

- the two negative depths have gcd >1;
- neither negative depth is 1 or prime;
- every negative common root R, with g the gcd of those depths, admits the necessary polynomial certificate gRA'-R'A=gR.

This genuinely uses the full bracket via the first forced fixed-F coefficient, the finite support of the same global G, and both regularity roots. It is stronger than simply recording common powers. It is still not a comparison of the POSITIVE weights b,d.

For the first positive JD test (2,3), one can therefore discard every completion whose two negative depths are <=5. The first remaining bottom pair, after equal-depth cancellation, is (4,6), up to exchange. The exact data R=T^3, A=-2T(2w-1), F_{-4}=q^{-4}T^6, G_{-6}=q^{-6}T^9 pass the lower-end necessary conditions. The asymmetric R=w^3(w-1), A=2T also passes. Neither solves the middle rows. The existing one-shot top (2,3) prefix and two-critical-value polynomial still have to be matched to that entire tail.

## 3. A literal transfer of the exact-differential invariant

PROPOSITION T. Let P,Q in C[x,y] be any polynomial Keller pair, J(P,Q)=kappa!=0. Choose the ORIGINAL polynomial coordinates x,y and let a=deg_x P>=1 with leading coefficient D(y). Then

    dy/zeta, zeta^a=D(y),

is exact in C(y,zeta).

PROOF. As an auxiliary rational chart, put q=1/x and w=y. This does not change the original source or pretend to be a polynomial source automorphism. The actual P,Q are finite Laurent polynomials in q with coefficients in C[w], and their full bracket satisfies

    q^2 J_{q,w}(P,Q)=-kappa.

The coefficient argument of Theorem N uses only this identity and finite Laurent coefficient membership, so it applies verbatim, with the sign changed. No factorization through B_2 is asserted. QED.

All input pairs are covered by this NECESSARY invariant, but not by its two-root obstruction. In fact a legal generic invertible LINEAR source change can make D a nonzero constant: choose the new x direction where the top homogeneous part of P is nonzero. The same direction can avoid the top-form zeros of Q as well. The invariant then says merely that dy divided by a nonzero constant is exact. This is true and supplies no degree descent.

The nontransferable input is the forced simultaneous regularity condition D(0)=D(1)=0, inherited from the specific B_2 lattice. It is not a fact about an arbitrary plane leading coefficient. The proof therefore supplies an honest all-input necessary condition, NOT arbitrary-source JD or degree one.

## 4. Why an arbitrary divisorial valuation does not fix transfer

Here is an exact control on the IDENTITY polynomial automorphism (x,y) of the plane. Use a rational birational chart

    H=1+w/q^6,
    x=q^2 H=q^2+w q^{-4},
    y=q^3 H^2=q^3+2w q^{-3}+w^2 q^{-9}.

Its rational inverse is

    q=x^2/y,
    w=x^9/y^4-x^{12}/y^6.

Thus degree in q defines a genuine divisorial semidegree on C(x,y), with

    delta(x)=2, delta(y)=3.

The leading forms are q^2 and q^3, so they are common powers. The canonical form is regular and nonvanishing at the generic q=infinity divisor: with u=1/q,

    dx wedge dy=q^{-2}H^2 dq wedge dw=-H^2 du wedge dw.

Nevertheless 2 does not divide 3 and 3 does not divide 2, while J_{x,y}(x,y)=1. Therefore arbitrary divisorial data, common-power initial forms, and regularity of the symplectic form at that end do not imply JD.

This is NOT a B_2 counterexample. The exact Poisson coefficient in the rational chart is

    {q,w}_{plane}=q^2/H^2,

not q^2. If one incorrectly uses the B_2 bracket, {x,y}=H^2, not one. Also x's negative coefficient w is not divisible by T^2, as B_2 would require at weight -4. The control identifies precisely the lost global bracket and regularity information. The rational chart is used only to falsify an invariant-only transfer, not as a legal source move.

## 5. The complete conditional plane consumer

For clarity, the following would close unrestricted JC2, but its universal antecedent is NOT proved here:

    For every plane Keller pair, its total degrees m,n satisfy m|n or n|m.

Suppose this antecedent held. When m+n>2, the top homogeneous Jacobian vanishes. Euler's identities imply that the ratio Q_n^m/P_m^n has zero derivatives, so it is constant. Factorization then gives common powers. If n=km, Q_n=c P_m^k; subtract cP^k from Q. This is a legal target automorphism and strictly lowers m+n. The symmetric operation is identical.

The positive integer m+n cannot decrease forever. Once one component is affine linear, use an invertible affine source change X=P, Y=ell with nonzero constant Jacobian. In these coordinates the second component has constant nonzero Y-derivative, hence

    Q=cY+h(X), c!=0.

The terminal map has the explicit polynomial inverse (X,Y)=(U,(V-h(U))/c). Compose this inverse with the recorded affine source inverse and every recorded triangular target automorphism. If the resulting original inverse is (A,B), composition proves all four identities

    A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V.

This is a fully specified conditional consumer, not a producer of total-degree divisibility. The arbitrary-input JD antecedent and the transfer from the B_2 model remain unproved.

## Verdict

AUTHOR-PROOF: negative-end reciprocal obstruction; coprime-depth exclusion; all-prime negative-depth exclusion; fixed-weight termination given JD; necessary differential transfer; divisorial-transfer control.
OPEN: positive-end JD on B_2; every intervening row in the remaining two-ended (2,3)/(4,6) regime; arbitrary-plane degree-divisibility/coverage; unrestricted generic degree one and polynomial inverse. No explicit plane counterexample has been produced.
