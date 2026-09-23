# The d=18 full corner adapter after G3

23 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Author: the dedicated Astra Max strategy worker, at the controller's explicit
request. This is a new source application, not an audit or self-review.
G3 is a separately authored input; its repaired version has a fresh scoped
Luna pass. This adapter has not been independently reviewed.
No authoritative status, index, commit, or remote branch is changed here.

## Claim and original carrier

Let the noninvertible polynomial Keller pair `(P,Q)` on the original plane
`C[f,u]` satisfy the common TD/T chart contract, including E1 poles `(2,3)`,
u-degrees `(18,27)` and ordinary degrees `(72,108)`. Assume the G3 result:
in weight `w(f)=1,w(u)=-1` the leading forms are

    b f^54 u^18,  c f^81 u^27,  b c != 0.

These are supplied by the frozen G3 packet from the chart hypotheses and
the polynomial Keller condition; they are not inferred from ordinary degree
alone. The packet also proves `beta_4=[f^2]b_17=0`.

After the polynomial source translation used in Theorem D and harmless
constant translations of the outputs, put `(U,V)=(u,f)`. Then the **same
polynomial pair**, before any Laurent substitutions of GGHV22, has polygons

    N(P) = 2*conv{(0,0),(1,0),(9,24),(9,27),(0,9)},
    N(Q) = 3*conv{(0,0),(1,0),(9,24),(9,27),(0,9)}.

Moreover its upper edges are nonzero scalar multiples of

    [V(V^2 U-alpha_1)]^18,  [V(V^2 U-alpha_1)]^27,

and its lower sloping edges are nonzero scalar multiples of

    [U(U V^3-alpha_2)^8]^2,  [U(U V^3-alpha_2)^8]^3,

where `alpha_1 alpha_2 != 0`. These are precisely the polynomial polygon
and edge inputs at the beginning of GGHV22 Proposition 4.1. This supplies
G1' at the exact chart scope, **conditional on the stated G3 and imported
standard-pair results**. It asserts no universal numerical degree floor,
chart production, or unrestricted JC2 conclusion. Composition with the
remainder of Proposition 4.1 and Corollary 5.7 is left to independent review;
this packet does not re-audit their subsequent Laurent transformations or
polynomial-system contradiction.

## Inputs and source versions

The manifest records exact hashes and base commit. The following are the
mathematical inputs, with their scope kept separate.

1. Theorem D and its reconciled review give a standard `(2,3)`-pair in the
   polynomial frame `(U,V)`, with initial corner `(9,27)`. Standardization is
   the source translation `f -> f+lambda`, preserving the leading data.
2. GGHV, [arXiv:1708.07936v1](https://arxiv.org/pdf/1708.07936v1), Theorem
   2.20, printed pp.12–14, and the complete-chain table in section 6, p.28:
   the row for this initial corner and ratio has
   `A0=(9,27), A1=(9,24), A2=(11/3,8)`; the theorem then gives
   `l0=l1=1,l2=3`, as verified below.
   The theorem is stated for every standard pair. The table's completeness
   is a published enumeration imported at that scope, not reimplemented
   here. The original-frame consequences of this row are proved below.
3. GGV, [arXiv:1401.1784v3](https://arxiv.org/pdf/1401.1784v3), Remark 1.8,
   Theorem 2.6(1), and Corollary 7.4, printed pp.4, 8, 41–42. These give the
   endpoint convention, a **polynomial** homogeneous auxiliary element,
   and propagation of a power along a positive-valuation interval. Their
   application below uses no global minimality.
4. The frozen `d18-g3-weighted-jacobian-low/proof.md`, including both output
   leading forms. Its primary input is GGV lower-side Corollary 1.6, already
   imported as `GGV16-C16-SLOPE1`. Its repaired proof, SHA-256 beginning
   `3bae0b34d2ae9cf1`, has the fresh pass in `review-luna-repair/review.md`.
5. Gwozdziewicz, [Injectivity on one line, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9305008v1),
   imported as `GWOZDZIEWICZ93-INJECTIVE-LINE` and used in the reviewed
   `row8c-line-injectivity-floor-low/proof.md` and `review-luna/review.md`,
   is used only to rule out a constant restriction on an actual source
   coordinate line of a noninvertible Keller pair.

The older Luna reading that treated Corollary D as unconditional is not an
input. The reconciliation correctly identifies the missing adapter; this
packet attempts to supply it. Neither the disputed arbitrary-pair numerical
GGHV22 statement nor the nonminimal rectangle-normalization proposal is used.

## 1. The two initial corners are on the original standard pair

The table assignment uses the pair's actual standard degrees, with no
normalization inequality or small-case elimination. Section 6 lists all
chains through maximum degree 150. Its family table on p.27 has no entry
of maximum degree 108. The length-one table has a 108 row with initial
corner `(8,28)`, which does not match this pair. The length-two table on
p.28 has exactly the row `(9,27),(9,24),(11/3,8),(m,n)=(2,3),108` with this
initial corner and degree. The sole length-three row has maximum degree
144. Therefore the row used here is forced within that published census.
No proof that the separate case of maximum degree 75 is impossible is used.

Use the order and notation of GGHV Theorem 2.20 in this paragraph. A transition
from `Ai` to `Ai+1` has equal value at its direction, in either clause (7) or
(8). Thus `A0-A1=(0,3)` gives `(rho0,sigma0)=(1,0)`.
The two possible transition clauses both give `l1=1`. Likewise
`A1-A2=(16/3,16)` gives `(rho1,sigma1)=(3,-1)`. Since the actual P endpoint
`m A2=(22/3,16)` is not integral, it cannot belong to a pair in `L(1)`;
clause (7) is impossible at this
step, and clause (8) gives `l2=lcm(3,1)=3`. Clause (13), with
`l0=l1=1,l2=3`, now states directly that `t=1`,
the initial corner is II.a, the second is II.b, and

    (P0,Q0)=(P1,Q1)=(P,Q).

Clause (7) therefore gives `A0'=A1=(9,24)`. In the polynomial frame `(U,V)`
the vertical face of `P` runs from `(18,48)` to `(18,54)`. Write

    [U^18]P=A(V),  deg A=54, ord_0 A=48.

The leading-u Jacobian coefficient gives `[U^27]Q=B(V)` with
`B^2` a nonzero scalar multiple of `A^3`. Thus `deg B=81` and `ord_0 B=72`.
In particular each of `A,B` has at least two distinct roots: zero and a
nonzero root of its remaining polynomial factor over C.

Since `A1` is the
last original corner of type II.b, its start `A1'` has positive `(1,-1)`
value. It lies on the same line as `A1`, and is an integral point in the
nonnegative quadrant (Theorem 2.20 and the standard-pair valid-edge input).
Consequently

    A1'=(9-t,24-3t),  t in Z,
    t<=8,  -15+2t>0.

Hence `t=8` and `A1'=(1,0)`. This proves the lower endpoint in the original
pair, rather than identifying it with a corner produced only after a
fractional substitution. In particular

    v_(3,-1)(P)=6,  v_(3,-1)(Q)=9.

The Q endpoint and its value also follow from proportional leading forms at
this positive-valuation regular corner and the coprime output ratio 2:3.

## 2. All hypotheses of Corollary 7.4

Temporarily swap the variables: `(X,Y)=(V,U)=(f,u)`, using the standardized
polynomial pair, and retain the letters `P,Q`. This swap is a polynomial
source automorphism, changing only the sign of the constant Jacobian.

Take the GGV direction `(rho0,sigma0)=(0,1)`. The ordinary-degree ratio and
Y-degree ratio are both 2:3. Its valuation is `18>0` on `P`. It is in
`Dir(P)`, since the coefficient `A(X)` has order 48 and degree 54, so the
Y-leading face contains at least two monomials. By Remark 1.8, the start
maximizes `(1,-1)`, and therefore

    st_(0,1)(P)=(54,18),  st_(0,1)(Q)=(81,27),
    (1/2)st(P)=(1/3)st(Q)=(27,9).

Thus `b=9<a=27`, with `l=1`, as required in Corollary 7.4.

Here `(0,1)` belongs to `V_{>0}`, since `rho0+sigma0=1`. Theorem 2.6(1)
supplies a polynomial `(0,1)`-homogeneous `F`, of weight one,
with `[F,ell_(0,1)(P)]=ell_(0,1)(P)`. Hence `F=Y r(X)` with `r` polynomial,
and direct differentiation gives

    18 A r' - A' r = A.                                      (1)

Every root of `A` must be a root of `r`: dividing (1) by `A` shows that the
simple pole in `(A'/A)r` cannot otherwise cancel. Since `A` has at least
two distinct roots, `deg r>=2`. If `deg r=k>1`, the coefficient in degree
`54+k-1` on the left side of (1) is the product of the leading coefficients
times `18k-54`. The right side has degree 54. Therefore `k=3`.
It follows that

    st_(0,1)(F)=(3,1)=(1/9)(27,9).

This verifies the extra `p/q` hypothesis of Corollary 7.4 with `p=1,q=9`.
It is not a consequence of the successor window alone. Repeating exactly
this argument for `Q` gives `27 B r_Q'-B' r_Q=B`, `deg r_Q=3`, and the same
`p/q=1/9`, with output ratio 3:2. Both corollary applications are therefore
available.

## 3. Positivity and the first upper edge

The source translation `f -> f+lambda` preserves G3's leading forms: every
new monomial from a positive power of f has a smaller `(1,-1)` weight in
the frame `(X,Y)`. Thus `(54,18)` and `(81,27)` are the unique maximizers of
`X-degree minus Y-degree` for `P,Q`, respectively.

Consider `P` first, and rotate a normal clockwise from `(0,1)` toward
`(0,-1)`. Immediately after `(0,1)` the maximizing vertex is `(54,18)`.
There is no edge before or at `(1,-1)`: every support point has `Y<=18`
and `X-Y<=36`, with the latter equality only at `(54,18)`. Any normal in
that intervening cone consequently has that same unique maximizing vertex.
Let `theta=(rho,sigma)` be the first subsequent edge. It exists because
`P(X,0)` is a nonconstant polynomial: its positive-X axis monomial beats
the vertex `(54,18)` at normals sufficiently close to `(0,-1)` with
positive first coordinate. Thus a change of vertex occurs strictly before
that bottom normal.

For clarity, that last source fact does not follow from a formal polygon.
If `P(X,0)` were constant, then `P_X(X,0)=0` and the Keller identity on
the line would read `-P_Y(X,0) Q_X(X,0)=kappa`. Both factors in `C[X]`
would be nonzero constants, so `Q(X,0)` would be affine with nonzero
slope. The map would be injective on the full
line `Y=0`; the reviewed injective-line theorem would make it invertible.
This contradicts the standing hypothesis. Thus, writing `d=deg P(X,0)>0`,
every normal with `rho>0` satisfies `v_(rho,sigma)(P)>=rho*d>0`.

We have therefore checked the positive-valuation interval required by
Corollary 7.4, including `theta`: it lies between that corollary's lower
endpoint and `(0,1)`, and satisfies

    (0,-1)<theta<(1,-1),  rho>0,  sigma/rho<-1.

Explicitly, Proposition 7.3 defines the lower endpoint `tilde_theta` as
the least direction in `Dir(P)` between `(0,-1)` and `(0,1)` for which
every intermediate valuation up to `(0,1)` is positive. At `(0,1)` the
valuation is 18; all other directions from `theta` to `(0,1)` have
`rho>0` and the displayed axis-monomial lower bound. Hence `theta`
belongs to the defining set, so `tilde_theta<=theta`, exactly as required.

The corollary gives `ell_theta(P)=R^18` for a homogeneous Laurent polynomial
`R in C[X,X^-1,Y]`. Since its eighteenth power is polynomial, its minimum
X-exponent is nonnegative, so `R` is polynomial. Its greatest Y-exponent is
one, and its high-Y endpoint is `(3,1)`, since the P face contains `(54,18)`.
Homogeneity, `rho!=0`, and the nontriviality of the edge force

    R=a X^3Y+b X^k,  a b !=0,  k in Z_{>=0}.

Equal weights give `k=3+sigma/rho<2`. Positivity gives `k*rho>0`.
Thus `k=1`, `theta=(1,-2)`, and

    ell_(1,-2)(P)=c [X(X^2Y-alpha_1)]^18,  alpha_1!=0.       (2)

The same argument for Q, whose `(1,-1)` maximizer is `(81,27)` and whose
restriction to `Y=0` is nonconstant for the same reason, yields an exponent
27 and that same edge direction. At this direction the leading Jacobian
bracket vanishes, since the positive weights are 18 and 27. Consequently
the two binomial roots in (2) agree; the Q face is a nonzero scalar multiple
of `[X(X^2Y-alpha_1)]^27`.

Returning to `(U,V)`, the missing upper endpoints are `(0,18)` and `(0,27)`.
Their normalized endpoint is `(0,9)`, with exactly the pure-power upper
edge asserted at the beginning of GGHV22 Proposition 4.1.

## 4. Lower edge power and complete polygons

The original lower face of P, with endpoints `(2,0)` and `(18,48)`, has
the form

    ell_(3,-1)(P)=U^2 p(U V^3),  deg p=16,  p(0)!=0.

The transition from `A1` to `A2=(11/3,8)` is type II.b. Theorem 2.20(8)
identifies the second coordinate of A2 with `m_lambda/m`, so the chosen
nonzero root of its face polynomial in `z=U^(1/3)V` has multiplicity 16.
That face polynomial is `p(z^3)`. The substitution `z -> z^3` is unramified
at a nonzero root, so p has a nonzero root `alpha_2` of multiplicity 16.
Its degree is 16. Hence

    ell_(3,-1)(P)=c U^2(U V^3-alpha_2)^16,  alpha_2!=0.

The paired Q face has weight 9, the bracket of the faces is zero, and the
coprime weight ratio is 2:3. Unique factorization yields the same root and
the corresponding expression `c' U^3(U V^3-alpha_2)^24`.

Every support point `(i,j)` of P now satisfies

    i,j>=0,  i<=18,  3i-j<=6,  j-2i<=18.

These half-planes cut out exactly the five-vertex polygon in the claim.
The four nonzero vertices occur in the proved faces. A constant target
translation ensures that the origin occurs as well, without changing any
of the three positive-weight faces or the Jacobian. The analogous Q
inequalities are `i<=27`, `3i-j<=9`, `j-2i<=27`, and give its claimed polygon.
Thus no extra polygon completeness or absence-of-edges inference is hidden
in the conclusion.

## Scope, falsifier, and review checkpoint

G3 and its chart envelope alone do not force these polygons. For example,
with `L=f^3u`, the dependent pair

    P0=(L^9+f)^2,  Q0=(L^9+f)^3

obeys the original chart coefficient bounds, u-degrees, ordinary degrees,
and monomial G3 faces. Its upper axis endpoint is different. It has zero
Jacobian and lacks the required nontrivial initial vertical edge. It fails
the source and chain hypotheses at precisely the two steps used here.

The decisive new information is the actual complete-chain row together
with the polynomial auxiliary element from the joint Keller condition.
The cheapest meaningful review reconstructs clause (13)'s original-frame
identification, equation (1), and Corollary 7.4's interval and endpoint.
There is no finite numerical search to mistake for a proof.

The argument is plane-specific: it uses two-variable Newton polygons,
their Poisson bracket, and an injective affine source line. The three-variable
normalization control has none of this chart/corner contract; no
dimension-free conclusion about its invertibility is asserted.

The valid conditional consumer is GGHV22 Proposition 4.1 at its now explicit
polygon/edge input, followed by the published contradiction in Corollary
5.7. A reviewer must still check that composition before anyone records the
exact d=18 cell excluded. No universal admission theorem is supplied.
