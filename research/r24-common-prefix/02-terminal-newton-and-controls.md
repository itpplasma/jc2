# R24 terminal Newton equation, quadratic-cubic survivor, and Faber discriminator

17 September 2026. New general statements: **AUTHOR-PROOF**. Terminal verdict: **OPEN**.
The global polynomial approximate root is established at the scoped level in `01-global-polynomial-prefix.md`; this note continues at the terminal scale instead of stopping at that construction.

## 1. Terminal coefficients and their actual polynomial bounds

Retain the hypotheses of the preceding note. Fix a simple nonzero face root alpha. Write the common complex prefix as h(t), of degree at most delta-1, and put

    z=h(t)+t^delta W.

Weierstrass preparation of F-p t^(r delta), whose r roots are h(t)+O(t^delta), shows that P(t,W) has no negative powers of t. Its constant coefficient A(W) has degree r and leading coefficient C'(alpha)^r. The fibre equation at this scale is A(W)=p. It is separable for transcendental p, so the first splitting occurs at this scale, not later.

Every coefficient of Q(t,W) is a polynomial in W, initially allowing finitely many negative t powers. A nonzero coefficient of the lowest negative power would be a nonzero polynomial R(W) over C. On a generic source branch its leading value would be R(w), where A(w)=p. Such w is transcendental over C, so R(w) cannot vanish. This contradicts the reviewed finite Q-limit theorem. Thus Q also has no negative powers.

Write

    P=sum_{n>=0} A_n(W)t^n,   A_0=A,
    Q=sum_{n>=0} B_n(W)t^n,   B_0=B.

Expanding each original Laurent row around h(t), a power W^k costs t^(k delta). Since every original row index is nonnegative,

    deg A_n <= r+floor(n/delta),
    deg B_n <= s+floor(n/delta).                     (1)

The degree-s term of B comes only from beta C^s in row zero and has coefficient beta C'(alpha)^s. In particular deg B=s. The reviewed target orbit has degree r over C(p), and [C(W):C(A)]=r. Hence C(A,B)=C(W). These are statements about the local normalization, not an original-plane inverse.

## 2. The full first nonzero transverse equation

The exact coordinate determinant is

    det d(x,y)/d(t,W)=t^(delta-2)/z,

and therefore

    J_(t,W)(P,Q)=kappa*t^(delta-2)/z.                 (2)

Define

    T_n = sum_{i+j=n+1}(i A_i B_j' - j A_i' B_j).

Then T_n=0 for n<delta-2, and the first nonzero equation is exactly

    (delta-1)(A_(delta-1) B' - A' B_(delta-1))
      + sum_{i,j>=1; i+j=delta-1}(i A_i B_j' - j A_i' B_j)
      = kappa/alpha.                                (3)

The lower cross-term sum must be retained. Its erasure is not justified by calling every earlier correction tangent. If g=gcd(A',B'), a tangent solution is a polynomial multiple of (A'/g,B'/g); the reparametrization coefficient can have denominator g. A polynomial change of parameter does not follow.

### Exact singular-tangent control

In independent local coordinates (t,W), take

    P=W^2+t,
    Q=(8/15)W^5+(4/3)t W^3+t^2 W.

Then J_(t,W)(P,Q)=t^2 exactly. This is the endpoint order for delta=4, with (r,s)=(2,5). Yet gcd(A',B')=W up to a unit. The t-order-one correction is tangent only by the rational coefficient 1/(2W). There are no order-three corrections: the entire t^2 Jacobian coefficient comes from the lower cross-term sum in (3).

More generally, for n=delta-2>=1 and r>1, set

    P=W^r+t,
    Q=[ integral (p-W^r)^n dW ]_(p=P).

Differentiation at fixed p gives J_(t,W)(P,Q)=t^n. The limiting degrees are (r,rn+1), coprime, while both limiting derivatives vanish at W=0. These are exact local polynomial controls, not simultaneous original-plane polynomial Keller maps. They refute the standalone endpoint-to-Bezout inference; they do not satisfy all native conditions or the full unit 1/z in (2).

## 3. A genuine scoped refinement at (r,s)=(2,3)

Here the even-u hypothesis gives even delta>=4. The degree bounds (1) permit an affine-in-W formal change, with unit slope, putting P in the form

    P=W^2+a(t)+O(t^delta),    a(0)=0,

after a constant target translation. This uses only normalization of a quadratic, not division by A'. The transformed right side of (2), through order delta-2, is c t^(delta-2), where c is a nonzero complex constant. Choosing the initial slope C'(alpha) gives c=kappa/(alpha C'(alpha)).

Write Q, through the same required jet, as

    Q=b3(t)W^3+b2(t)W^2+b1(t)W+b0(t)+O(t^delta).

Its full Jacobian is

    -2 b3' W^4 -2 b2' W^3
      +(3 a' b3-2 b1')W^2
      +(2 a' b2-2 b0')W+a'b1
      modulo t^(delta-1).                            (4)

Thus b3=beta and b2 is constant modulo t^delta. Subtracting this constant multiple of P from Q is a legal target shear. A constant target translation removes the remaining constant term. The W^2 equation then gives

    b1=b+(3/2)beta a modulo t^delta.

The scalar endpoint becomes

    a'(b+(3/2)beta a)=c t^(delta-2) modulo t^(delta-1). (5)

If b=0 and a begins at t^k, its first nonzero term on the left has order 2k-1, odd. It cannot equal the required even order delta-2; having no such term also fails the nonzero endpoint. Therefore b!=0. Equation (5) now forces

    a(t)=a_* t^(delta-1)+O(t^delta),
    a_*=c/((delta-1)b)!=0.

Consequently the surviving jet has the normal form

    P=W^2+a_* t^(delta-1)+O(t^delta),
    Q=beta W^3+bW+(3/2)beta a_* W t^(delta-1)+O(t^delta),
    b!=0.                                            (6)

Its limiting target is nodal, not cuspidal:

    q^2=p(beta p+b)^2,
    [C(p,q):C(p)]=2,
    W=q/(beta p+b).

This is a scoped reduction of the quadratic-cubic survivor, not closure. The t-dependent affine change above is a local formal normalization; it is not asserted to be a polynomial automorphism of the original plane. No arbitrary-(r,s) immersion theorem follows: the exact (2,5) control blocks it.

## 4. Simultaneous native polynomiality does not by itself exclude this node

Let u=2, v=3, delta=4, r=2, s=3 and

    H=y^2(x^2 y-1),
    P=H^2+x^3/3,
    Q_node=H^3+H+x^3 H/2.                             (7)

Both components are actual polynomials with literal RNS rectangles, corners and a maximal-span simple face. In z=1+t^4 W they have limits

    A=W^2,   B=W^3+W,

and their transverse Jacobian is t^2+O(t^3). Thus they satisfy every zero equation preceding (3), and the exact required leading nonzero coefficient for kappa=1. Their limiting target has the double point (-1,0), attained at W=i and W=-i; the normalization is immersed and has target degree two.

Nevertheless their full native Jacobian is

    J(P,Q_node)=z(3z-2)(1+x^3/2),   z=x^2 y,           (8)

not a constant. This is a hostile control, not a Keller counterexample. It shows that (3), even combined with simultaneous polynomiality, literal support, the polynomial common prefix and the nodal target classification, is still insufficient. The *full* constant-Jacobian equations or an equivalent extra global restriction remain essential.

## 5. Scalar Faber evaluation actually distinguishes the nodal control

For the fixed P in (7), degree N=10, compute the monic-shear Faber modes directly. Two independent exact algorithms agree:

    Phi_1=(2x+3y)/5,
    Phi_5=H,
    Phi_10=P,
    Phi_15=H^3+(1/2)x^3 H+(4x-3y)/24.                 (9)

The last term is not optional. On the terminal branches Phi_15 has a y pole. In the complete scalar sum, its negative Laurent coefficient is cancelled by (5/24)Phi_1. After that cancellation,

    Phi_15+Phi_5+(5/24)Phi_1=Q_node+x/4.              (10)

This polynomial still has the native Q rectangle and the same nodal target limit. But its transverse Jacobian has coefficient -W/2 at t^0, which violates the required vanishing before t^2.

One can check the entire scalar finite-limit space for this named control without a support search. The proved high band kills indices 9,11,12,13,14. The native x^8 and x^7 coefficients kill indices 8 and 7: the higher surviving modes have no outside-support forcing in those degrees. The remaining indices 6,4,3,2 have distinct leading poles t^-12,t^-8,t^-6,t^-4 and nonzero leading coefficients; no higher surviving mode has these poles. They must vanish. Index 1 is fixed by the t^-2 cancellation. Therefore every scalar-Faber/native-rectangle member with finite limits and corner beta has the form

    beta*(Phi_15+(5/24)Phi_1)+b Phi_5+c Phi_10+d.

Its transverse t^0 Jacobian coefficient is -beta W/2, independent of b,c,d. Since beta!=0, this fixed P has no mate in that scalar/native class. This is a **named-control discriminator**, not a universal RNS exclusion or a claim of novelty for this low-degree fixed P. In fact grad P(0,0)=0 already gives an elementary no-mate certificate. The Faber computation is used only to discriminate the proposed endpoint mechanism, not as new no-mate progress. No associated-graded low-coordinate erasure was assumed.

The calculation is at the terminal scale: negative Laurent powers are cancelled *before* target constants are read. It provides a concrete use of scalarity that the native nodal endpoint control violates. It does not prove that the same forcing survives arbitrary lower coefficients of P.

## 6. Exact boundary and next minimal theorem

The requested common-prefix globalization succeeds; even the extra two rows give a polynomial approximate root. No required divisibility fails before 2 delta. The first support-allowed *native* pole is at delta+2 and is realized by the non-Keller polynomial control in the preceding note.

The standalone terminal quotient shortcut fails at (3), and the native nodal control (7) defeats an endpoint-only closure. The scalar-Faber test removes that one control but does not remove the general nodal family, still less all coprime (r,s).

The next minimal producer is to generalize the **actual Laurent-cancellation/transverse incompatibility** in Section 5 to arbitrary P in the strongest sector. Start with (2,3), the nodal normal form (6), and the coefficient of 1/y first allowed in the extended root. Retain the full inhomogeneous scalar support equations and all lower transverse terms. A successful result must force a nonzero forbidden transverse coefficient, reduce the degree-two target field, or turn the polynomial approximate root into a legal decreasing move. Merely proving another common-power identity or erasing an associated-graded index is not success.

## Verification and literature scope

`check_terminal_newton.py`: 78/78 exact assertions PASS, including the raw coefficient convolution, the family of singular-tangent controls, the quadratic-cubic parity/jet identities, both native controls, and independent recurrence versus binomial-convolution Faber extraction. This is finite exact verification of the named algebra, not a full repository gate or an unrestricted proof. The preceding global checker reports 660/660; the supplied R23 control audit was rerun and reports 251/251.

Chau arXiv:0710.5212, Sections 2-4, supplies the classical associated-sequence comparison. Its leading Jacobian lemma is about positive leading orders before the dicritical endpoint; it is not a license to discard (3)'s lower cross terms at the endpoint. No broad novelty assertion is made. The three R23 inputs were reconstructed on their stated hypotheses; all new R24 implications in this note remain AUTHOR-PROOF pending a separately recorded independent review.
