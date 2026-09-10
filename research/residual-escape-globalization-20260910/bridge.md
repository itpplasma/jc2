# Three distinct covers and the actual boundary comparison

10 September 2026. AUTHOR PROOFS / SELF-CHECKS; independent review pending.
Input main: `31fe322258ba3a2e2609c421e3757886eb019e30`.
Original unrestricted JC2 and all-degree residual vanishing remain OPEN.

This executes the proposed residual-escape globalization attack. It supplies
an exact field comparison, a stronger coefficient-ring statement, a
quantitative negative control, and a valuative comparison to the actual
boundary. It does NOT establish the proposed globalization/exclusion theorem.
In particular, the earlier conversational suggestion that the coefficient
Kummer cover might already be local monodromy of the Keller extension was
unjustified. These are different covers, not two descriptions of one cover.

## 1. The three covers, with their bases retained

Use the signed-strip chart, writing `ell=beta-alpha` to avoid confusing an
integer with a field. Thus

    0<alpha<beta, gcd(alpha,beta)=1, ell=beta-alpha,
    x=z^beta, k=kappa*z^(-ell),
    t=z^alpha*y+k, w=z^ell*t=xy+kappa,
    s=eta*z^ell, eta!=0,
    A(z,t)=P(x,y), B(z,t)=Q(x,y).

The scalar-tail paper supplies its exact-degree statement, subject to its
recorded author-proof boundary:

    C(s,u_2,...,u_n)=C(z),  n=beta*p.

There are THREE relevant extensions:

    (a) coefficient curve: C(z)/C(s), degree ell;
    (b) source root cover: C(z,t)/C(x,y), degree beta;
    (c) actual Keller extension: C(x,y)/C(P,Q), degree mu.

Only (c) counts inverse sheets of the original plane map. The coefficient
cover has transcendence-degree-one base; the Keller cover has
transcendence-degree-two base. Adjoining t to (a) changes the base to C(s,t),
not to C(P,Q). No equality of the integers ell and mu follows.

### Proposition F1: the beta-action is only the source root cover

For zeta^beta=1 the action

    z -> zeta*z, t -> zeta^alpha*t

fixes x and y. Indeed k(zeta*z)=zeta^alpha*k(z) since -ell=alpha-beta.
Conversely C(z,t)=C(x,y)(z), with z^beta=x, and this polynomial is
irreducible over C(x,y) by the x-adic valuation. Its invariant field is
exactly C(x,y). In particular this action fixes the entire original source
field, not a collection of distinct original inverse sheets.

### Proposition F2: the ell-action is not a fixed-target symmetry

For rho^ell=1, extend the coefficient action to C(z,t) by fixing t. Put
lambda=rho^alpha=rho^beta. The induced source action is

    (x,y) -> (lambda*x,lambda^(-1)*y).

If rho!=1 then lambda!=1, since gcd(alpha,ell)=1. If this action fixed BOTH
P and Q, differentiation of F composed with this diagonal action at (0,0)
would give

    DF(0) diag(lambda,lambda^(-1)) = DF(0).

For a Keller map DF(0) is invertible; hence lambda=1, a contradiction.
Thus every nonidentity member of this NATURAL coefficient action fails to
fix the target pair. For ell=1 there is no nonidentity action to begin with.

This proves no impossibility for an entirely different, separately constructed
action. It rules out the specific identification proposed in the conversation.
If t is instead allowed to move by an unknown algebraic rule preserving A,B,
constructing that rule is a new obligation, not a consequence of F2.

An additional field check makes the mismatch explicit:

    C(z) intersect C(x,y)=C(x),
    C(s) intersect C(x,y)=C(x^ell).

The first uses the relative algebraic closedness of C(x) in C(x,y).
For the second, the subfields C(z^ell) and C(z^beta) have intersection
C(z^(ell*beta)), because ell and beta are coprime. In particular s itself
is not even an original-source rational function when beta>1.

## 2. A stronger result: the coefficient branch is a whole C-star component

Fix all Magnus constants. Let T_1,...,T_(n-1) be the polynomial tail map in
u_2,...,u_n, exactly as in the scalar-tail packet. Let J be its full Jacobian.
The following statement is independent of the original plane reductions.

### Theorem CR

Suppose Laurent polynomials u_j(z) satisfy

    T_1=...=T_(n-2)=0, T_(n-1)=eta*z^ell, ell>0,
    C(u_2,...,u_n)=C(z),
    det J(u(z)) is a nonzero Laurent monomial,

and at least one u_j has a pole at z=0. Then

    C[u_2(z),...,u_n(z)] = C[z,z^(-1)].

Moreover their image is an open-and-closed irreducible component, isomorphic
to C-star, of the affine high-tail scheme V(T_1,...,T_(n-2)). The scalar
map on this component is exactly z -> eta*z^ell. This component does not
meet the scalar-zero fiber.

**Proof.** Set R=C[u_2,...,u_n] inside C[z,z^(-1)]. Since s=eta*z^ell is a
polynomial in the u_j, z is integral over R. Choose a u_j with a pole of
order a>0 at zero and write

    u_j=sum_(r=-a)^b c_r z^r, c_(-a)!=0, b>=0

(allow zero coefficients). Over R[z], the element Z=z^(-1) satisfies

    c_(-a) Z^a+...+c_(-1) Z
      +(c_0+sum_(r=1)^b c_r z^r-u_j)=0.

Division by the nonzero complex leading coefficient makes this monic.
Thus C[z,z^(-1)] is finite and integral over R, has the same fraction field,
and is its normalization. Lying-over shows that every closed point of Spec R
comes from some z!=0. In particular s and det J vanish at no closed point
of Spec R.

At every such point, the first n-2 rows of J are independent. Therefore the
high-tail scheme is smooth of dimension one there. Its quotient giving the
one-dimensional irreducible image is locally this unique smooth curve
component; hence R is regular at every closed point and is normal. It equals
its normalization, proving the ring equality. No other irreducible component
of the high-tail scheme meets this component, since the local rings along
it are regular of dimension one. There are finitely many components, so it
is both open and closed. This also excludes embedded or nonreduced structure
along this component. The formula for s proves the last assertion. QED.

**Application boundary.** In the residual chart the field and determinant
hypotheses are the scalar-tail packet's claims. The required coefficient pole
at zero also follows from original polynomiality and the regularity exclusion:
if k has a pole but all u_j are regular, A(z,k) has the unique leading pole
k^n and cannot equal the polynomial P(z^beta,0). If k and all u_j are regular,
B's coefficients are regular as polynomial functions of the u_j and constants,
contradicting the support-cone/Jacobian argument. These uses retain the
upstream reductions' review qualifications.

Under the original beta-characters, CR gives the exact invariant ring

    (C[u_2,...,u_n])^(mu_beta)=C[x,x^(-1)].

Thus even ring-level globalization of the coefficient curve recovers the
PUNCTURED SOURCE x-line. It does not recover the finite target normalization
or a Galois Keller extension. This is a positive strengthening of the field
statement, not a proof that the component cannot exist.

A possible algebraic route would have to exclude precisely these components
with ell<beta AND all original descent data. Proving that every component
meets s=0 would suffice if established in the required scope, but it is NOT
true for unrestricted tail curves, as the next exact control demonstrates.

## 3. Quantitative control: coefficient degree three, inverse-sheet degree eight

This is the Laurent control already retained in the repository, not a new
original-plane counterexample. Its geometric field degree is computed here
to test the proposed comparison. On C-star_v times A1_t put

    W=t^2-v^(-2),
    A=W^2+v*t,
    B=W^3+(3/2)*v*t*W+(3/8)*v^2.

The exact Jacobian is -3*v^2/4, a unit on this cylinder. For the FULL series

    S=A^(3/2)-(3/8)*A^(-1/2)

one has B=S_+ and

    T_1=T_2=0, T_3=-v^3/16.

The lower Magnus constant -3/8 is essential: for A^(3/2) alone, T_2=3/8.
All parameters must be retained even in a control. The derivative resultant,
with convention lc(f)^deg(g) product g(root(f)), is 1728*v^5.
The checker evaluates this by a multiplication norm with the order explicit.

The coefficients are

    u_2=-2*v^(-2), u_3=v, u_4=v^(-4),
    v=u_3, v^(-1)=-u_2*u_3/2.

The coefficient curve is consequently exactly C-star, and its cover of the
scalar s-line has degree THREE.

Let U=A,V=B be the actual two target functions. Elimination gives

    W^4-6*U*W^2+8*V*W-3*U^2+3=0,                  (E1)
    v^2=((U-W^2)^2-1)/W, t=(U-W^2)/v.             (E2)

Over C(U), the left side of E1 is primitive and linear in V as a polynomial
in V,W: its V-coefficient 8W is coprime to its constant part. It is therefore
irreducible, first in C(U)[V,W] and then over C(U,V) as a monic quartic in W.
Consequently adjoining W has degree four and yields the rational field
C(U,W), since E1 solves for V.

The right side of E2 is not a square in C(U,W): the prime U-W^2-1 occurs
with valuation one. Adjoining v has degree two, and E2 recovers t. Hence

    [C(v,t):C(A,B)]=8,  whereas [C(v):C(s)]=3.

In particular a fixed-target automorphism of order three is impossible in
this degree-eight extension: the order of a finite automorphism group divides
the field degree. This is a direct test, not just a dimension-count warning.

The control does NOT meet all original plane descent constraints, ell<beta,
or the residual two-ended proper-power condition. It does not refute the
terminal residual-exclusion conjecture. It refutes transferring coefficient
cyclicity to geometric monodromy using the full tail equations and a Laurent
unit resultant alone. It also refutes connectedness/scalar-zero intersection
as an unrestricted theorem about these tail curves.

## 4. The exact joint valuation bridge to the original source

In the signed chart write

    Ahat=x^(ell*p) P(x,(w-kappa)/x),
    Bhat=x^(ell*q) Q(x,(w-kappa)/x).

These are the original polynomial expressions, with ALL their divisibilities,
not arbitrary polynomials satisfying a log-Jacobian equation. Let v be a
rank-one discrete valuation of C(x,y)=C(x,w), trivial on C; v(0)=+infinity.
Its center is finite on the target if and only if

    v(Ahat)>=ell*p*v(x), v(Bhat)>=ell*q*v(x).       (V1)

It fails to have a center on the original affine source if and only if

    v(x)<0 OR v(w-kappa)<v(x).                    (V2)

These statements follow exactly from

    P=x^(-ell*p) Ahat, Q=x^(-ell*q) Bhat,
    y=(w-kappa)/x.

If (V1) holds, the integral closure of C[P,Q] in the source field also lies
in the valuation ring, by integrality. Thus (V1)+(V2) really places the center
on the removed boundary of the SAME finite normalization. No auxiliary
surface has been silently identified with A2.

For v(x)>0 and w tending to a finite w0, (V1) forces

    Ahat(0,w0)=Bhat(0,w0)=0.

Using the recorded initial common root

    D0=(w-kappa)^(ell*d) E(w), d=gcd(p,q),

a point with w0!=kappa must be a root of E. The marked root w0=kappa cannot
simply be discarded: v(w-kappa)>=v(x) describes an ordinary finite-source
path, while 0<v(w-kappa)<v(x) still describes an escaping source path.
All such slopes, and the w=infinity chart, have to remain in a universal proof.

The need for a JOINT valuation is already visible before choosing P,Q. For
beta=3,alpha=1,kappa=1, the same coefficient end z->0 admits

    t=z+z^(-2): x=z^3, y=1 (finite source),
    t=0:       x=z^3, y=-z^(-3) (escaping source).

The first path has finite target for every original polynomial pair; the
second need not have finite target at all. These are chart comparisons, not
Keller counterexamples. A coefficient pole by itself specifies neither a
removed boundary point nor an inertia permutation of the Keller extension.

## 4a. Two coefficient ends are not automatically two distinct boundary points

The ordinary affine coefficient scheme has no points at the two Laurent ends.
To turn dominant forms into geometric limits, specify a compactification.
One choice for the A-coefficients is the weighted projective space with
coordinate weights (1,2,3,...,n) on (h,u_2,...,u_n). At infinity put

    delta=max_j deg_z(u_j)/j > 0.

After a finite parameter extension clearing the denominator of delta,
rescaling h by z^(-delta) and u_j by z^(-delta*j) gives a point with h=0.
The analogous rescaling at zero uses
max_j(-ord_0(u_j)/j). The common-power equations describe these initial
points. They are not ordinary finite points of the affine high-tail scheme,
nor are they automatically points of the original-source normalization.
The finite parameter extension here is used only to describe a weighted
limit; it is not extra permitted ramification of the original coefficients.

In particular, distinct parameter ends can have the SAME unmarked weighted
coefficient limit. The following exact control also retains original
polynomial descent, rather than merely a Laurent parametrization. Set

    alpha=1, beta=2, ell=1, p=2, q=3, k=i/z,
    A=t^4+2(z^2+z^(-2))*t^2+z*t+z^4+z^(-4),
    S=A^(3/2)+3*A^(1/2)+(15/8)*A^(-1/2), B=S_+.

Both substitutions P=A(z,z*y+i/z), Q=B(z,z*y+i/z), with x=z^2, are original
polynomials in x,y. They have the prescribed corners, rectangles, signed
strips, pure leading-y rows and original descent. Their coefficient ring
is C[z,z^(-1)], since z=u_3 and

    z^(-1)=(u_2/2-u_3^2)*u_3.

At BOTH ends the unmarked weighted initial polynomials are

    A_*=(t^2+1)^2, B_*=(t^2+1)^3.

Nevertheless this is not a Keller pair. Exact calculation gives

    T_1=0, T_2=-3*z^4/8, T_3=-z^3/16,
    [A,B]_(z,t)=-3*z^2*(8*z*t+1)/4,
    [P,Q]_(x,y)=-3*x^2*y-(3*i+3/8)*x.

The marked initial points need not agree; markings are not discarded by
this comparison. The control refutes only the inference that two ends,
proper-power initial forms, deck characters and polynomial descent alone
provide two distinct unmarked boundary points or the required contradiction.
It is not a new excluded JC2 sector, nor a refutation of the full coupled
Keller equations. Those equations are exactly what this control fails.

## 5. Execution outcome and first remaining producer

Three attempted transfers were tested rather than assumed:

1. Coefficient cyclicity -> fixed-target cyclicity: the natural proposed action
   is rejected by F2; degree-three/degree-eight control rejects a general
   identification even on a full Laurent tail system.
2. Two coefficient ends -> two finite-target boundary divisors: not supplied;
   (V1) and the moving t-coordinate are essential. CR identifies a coefficient
   C-star component, not an actual two-divisor boundary configuration.
3. The published one-channel obstruction -> arbitrary residual pairs: the
   full equation retains x-dependence,

       x(Ahat_x Bhat_w-Ahat_w Bhat_x)
       +ell(q Ahat_w Bhat-p Ahat Bhat_w)=c*x^(ell*(p+q)).

   Discarding its first term to invoke the one-channel theorem drops allowed
   lower layers. No universal reason for that term to vanish was established.

The remaining mathematical task is not another inspection of the public map.
It is to use ALL original descent equations to prove a new exclusion of the
joint valuations (V1)+(V2), or derive a new global constraint on their resolved
configuration sufficient for an admissible degree reduction. Merely renaming
properness, adding more pole estimates, or demanding a target-fixed action
would not supply that producer.

No such exclusion was proved in this run. No claim is made that it is
impossible to find one, that the total research programme is exhausted, or
that the paper target is complete. The new C-star component theorem and the
comparison statements are author arguments requiring independent review.

## 6. Concurrent integration boundary

Before integration, main advanced to
`6d644f522d1b1e770c4e8122e795733cbe7fcd58`. Its
`research/cx-20260910/REDIRECT.md` was read. The counterexample-family audit,
its specific omitted-unibranch refutation, the retired Hilbert experiment,
and the separate reported two-ended audit are preserved. This packet does
not claim to be that independent audit or to recertify its full dependency chain.

The redirect's geometric wording should use the FULL high-tail scheme and
an explicit compactification, as above. The initial common-power variety
is a boundary/initial object; it cannot simultaneously be the ambient
variety containing a generic point said to be off that very locus.
The two coefficient ends need not be distinct unmarked limit points.

Finally, the presence of an unbounded family of counterexamples does NOT
logically imply that every property extracted from one member can be broken
by another. It refutes only particular proposed universal properties when
an appropriate member is exhibited. No exhaustion theorem for future
counterexample-guided ideas is adopted here.
