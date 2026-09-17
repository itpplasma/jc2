# R24 global root coefficients and native polynomiality

17 September 2026. **AUTHOR-PROOF.** Terminal verdict **OPEN**.

## Exact hypotheses

Assume the literal RNS polynomial pair and its reviewed simple-cluster target-orbit consequences. Restrict to primitive signed normal (1,2), u=2d>0, v>u, delta=2v-u=2(v-d), and a maximal-span squarefree face

    C(z)=z^(d-v) f(z),  deg f=d,  f(0)!=0,

where every root of f is simple. In the chart x=t z, y=t^-2 z^-1 let

    F=t^(r delta) P(tz,t^-2/z)=C^r+sum_{j>=1}p_j t^j.

The prescribed face is an actual supporting face, so F is a polynomial in t with Laurent-polynomial z coefficients. Consume only the three inputs reconstructed in `00-hostile-review.md`.

## 1. Global divisibility; a stronger regularity interval

In C(z)[[t]] there is a unique root L with L^r=F and L(0,z)=C(z). Write L=sum d_j(z)t^j, d_0=C. The recursive construction is

    E_j=[t^j](F-(sum_{ell<j}d_ell t^ell)^r),
    d_j=E_j/(r C^(r-1)).                           (1)

**Theorem.** Every d_j with 0<=j<2 delta belongs to C[z,z^-1]. Consequently C^(r-1) divides E_j in that ring at every such recursive stage. In particular the requested globalization through delta-1 is valid.

**Proof.** Formula (1) shows that its only possible nonzero finite poles are roots of f. Fix such a root alpha and work in the completed local ring over K=C(p). Prepare the actual fibre equation as U(t,z) times its monic degree-r local factor G(t,z). U is a unit. Let zbar=(1/r)sum_i z_i(t). By the reviewed nonsplitting result, z_i-zbar=O(t^delta). Centering at zbar makes the first elementary symmetric coefficient zero, so

    G=(z-zbar)^r+sum_{k=2}^r a_k(t)(z-zbar)^(r-k),
    ord_t a_k >= k delta.

Therefore, as a t-series with coefficients meromorphic in z-alpha,

    G^(1/r)=(z-zbar)+O(t^(2 delta)).                (2)

The coefficients on the right below 2 delta are regular in z-alpha. Choose the rth root of U whose initial value is C/(z-alpha). It too has regular coefficients. Thus the selected root of F-p t^(r delta) has no pole at alpha below 2 delta. Since r>=2, replacing F-p t^(r delta) by F changes no coefficient in that interval. Uniqueness identifies these local coefficients with d_j from (1).

This holds at **every** root of f. A rational function whose only possible finite poles were roots of f and zero, and which has none at the roots of f, is a Laurent polynomial. This is exact pole removal, not interpolation. It proves multiplicity-(r-1) divisibility of E_j by C in the Laurent ring. The factor z^(d-v) is a unit in that ring; it is not incorrectly treated as a nonzero toric root. QED.

The stronger interval is a centered-product fact. It does not assert regularity at j=2 delta, where the centered quadratic coefficient can produce a genuine 1/(z-alpha) pole.

## 2. Sharp native-support interval

Put a=d-v=-delta/2 and b=u-v. For 0<=j<r delta, a native monomial x^i y^k in p_j satisfies

    j=r delta+i-2k,  exponent_z=i-k.

The closed native rectangle 0<=i<=ru, 0<=k<=rv gives exactly

    supp_z p_j subset [r a+ceil(j/2), r b+floor(j/2)].  (3)

This includes all edge and axis terms; there is no hidden strict-rectangle hypothesis.

Induct on (1). In a product of r root coefficients with indices summing to j, the lower endpoints sum to at least r a+ceil(j/2), and the upper endpoints sum to at most r b+floor(j/2). Thus E_j has the interval (3). Since d_j is already proved Laurent, lowest and highest exponents add under multiplication by C^(r-1), with no cancellation at the extreme exponent. Therefore

    supp_z d_j subset [a+ceil(j/2), b+floor(j/2)],
    0<=j<2 delta.                                 (4)

The use of (3) is valid throughout this interval because 2 delta<=r delta. Maximal face span fixes both extreme exponents of C. For a shorter face one must recompute them; no such extension is asserted.

## 3. Actual polynomial approximate roots

A term z^e t^j of L contributes to the unnormalized root as

    t^(j-delta)z^e
       = x^(2e+delta-j) y^(e+delta-j).              (5)

The interval (4) gives

    0 <= exponent_x <= u,
    v-d-floor(j/2) <= exponent_y <= v-ceil(j/2).

Hence all root coefficients through j=delta+1 pull back to actual polynomials inside [0,u] x [0,v]. Define

    H_- = [t^-delta sum_{j=0}^{delta-1} d_j t^j]_native,
    H_+ = [t^-delta sum_{j=0}^{delta+1} d_j t^j]_native.

Both are in C[x,y]. H_- is divisible by y. Both have corner x^u y^v, total degree u+v, and d1=0. In the toric Laurent ring,

    F=(t^delta H_-)^r+t^delta R_-,
    F=(t^delta H_+)^r+t^(delta+2) R_+,

where the R's are Laurent-polynomial in z and polynomial in t. Their native residuals P-H_-^r and P-H_+^r are themselves polynomials in the original P rectangle. They lose the corner, hence have total degree strictly below r(u+v).

**Legality classification: A for polynomial approximate-root membership.** This is not yet a legal descent of a Keller pair. Subtracting H_+^r from P is not a target shear unless membership of H_+ in the target polynomial algebra, or another explicit permitted move, is proved. A polynomial approximate root need not be a coordinate. No inverse map or smaller Keller pair is constructed here.

## 4. The first native support obstruction is explicit

For j=delta+2, the lowest allowed z exponent is 1. Formula (5) gives

    t^2 z = 1/y.

Thus the extended Laurent root may first acquire a negative native y power at this row, although it has no pole at any nonzero face root. The distinction between the two kinds of pole is essential.

A simultaneous-polynomial negative control has u=2, v=3, delta=4, r=2, s=3. Set

    H=y^2(x^2 y-1),
    P=H^2+2H/y,
    Q=H^3+3H^2/y+3H/y^2.

Both displayed expressions are actual polynomials with the required rectangles and the simple maximal face. The formal selected root of t^8 P begins

    C+t^6 z+O(t^8),  C=(z-1)/z^2.

The t^6 coefficient pulls back to 1/y. The local roots still have the common prefix through order delta-1. Their finite target limits retain the Kummer orbit. But

    J(P,Q)=-12 x y (x^2 y-1)(x^2 y^4-y^3+1),

which is not constant. This is neither a Keller counterexample nor a falsifier of the theorem. It shows why support, common-prefix data and simultaneous polynomiality alone do not erase the first negative native root coefficient. The full nonzero-constant Jacobian equations are still needed.

## 5. First unsupported implication and immediate continuation

The global divisibility requested in R24 does not fail. The polynomial approximation exists, even two rows farther than requested. What remains unsupported is

    polynomial H_+ with controlled remainder
        => legal smaller Keller pair or target degree below r.

Continue at the terminal Newton scale. Keep every lower transverse correction when extracting the first nonzero Jacobian coefficient; removing a tangent correction may require division by gcd(A',B') and is not automatically a polynomial reparametrization.

The checker verifies symbolic rows, exact exponent intervals, constructed global roots, and an independent Fraction-convolution oracle. These finite tests corroborate the written proof, not its universal quantifiers. Classical background is Chau arXiv:0710.5212, Sections 2-4; no worldwide novelty claim is made for the centered-root argument or approximate-root theory. The explicit native-support adapter and its boundary are the delta recorded here.
