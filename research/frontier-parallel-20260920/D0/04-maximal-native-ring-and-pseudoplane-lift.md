# D0 checkpoint 4: enlarge the constructor ring, then test a genuine etale source

2026-09-20. AUTHOR-PROOF / conditional decoder / exact rational negative
control. Fresh Luna review required. Novelty of the adapter is unresolved;
the pseudo-plane and its endomorphisms are published mathematics, not a new
counterexample or a new variety. No polynomial Keller pair is supplied.

Live main read: 87802390459787e3087105f937149e2b8cb41c16. Comparison from
9bb084063710bc6f58dba2f2850232ec18a80c4b includes D0/03 and independent A0/B0
updates, none used as a theorem here. This packet is confined to D0.

## 0. Material change of mechanism

The earlier B_n search insists that both functions be regular on the entire
surface q^n r=w(w-1). That is stronger than their pullbacks being polynomial
in the ORIGINAL x,y. The exact extra coefficient u=q^n/w pulls back to x^n.
Its apparent surface denominator cancels globally in the original ring.

Rather than arbitrarily allow localization, compute the WHOLE intersection
of the surface function field with C[x,y]. This gives a strictly larger,
finitely presented polynomial construction ring and a complete membership
certificate. Then test a published non-proper etale surface endomorphism
against this source adapter. The test fails at an explicit divisor, not at
a guessed inverse or a numerical root.

## 1. Exact maximal coefficient ring

Fix n>=2 and set, as polynomials in x,y,

    D=1+x^n y,  u=x^n,  q=xD,
    r=sum_(j=1)^n binom(n,j) x^(n(j-1)) y^j.             (1)

Let K=C(q,D^n), the original decoder's surface field inside C(x,y).

THEOREM MR. As subrings of C(x,y),

    C[x,y] intersect K
      = R_n := C[u,q,r]/(q^n-u-u^2r).                   (2)

The right side is embedded by (1). It has the unique normal form

    sum_(e=0)^(n-1) q^e A_e(u,r),   A_e in C[u,r].      (3)

This is an equality of rings, not merely an inclusion of selected examples.
It characterizes polynomiality in x,y for EVERY rational element of K.
It does not assert that arbitrary plane polynomials lie in K.

Proof. The identities u r=D^n-1 and q^n=u D^n give the relation in (2).
The fraction field is C(u,q)=C(q,D^n)=K. The relation is monic in q, giving
(3); injectivity follows either after inverting u or from the expansion
argument below.

On x!=0, use the ring C[x,x^(-1),D]=C[x,x^(-1),q]. The extension
C(x,D)/C(q,D^n) has degree n, with automorphisms

    x -> epsilon^(-1)x, D -> epsilon D, q -> q,
    epsilon^n=1.

Its invariants in that Laurent polynomial ring are exactly
C[x^n,x^(-n),q]=C[u,u^(-1),q]. Thus an element of the left side of (2)
belongs to R_n[u^(-1)]. Express it uniquely as

    sum_(e=0)^(n-1) q^e sum_k u^k a_(e,k)(r),

where finitely many integers k occur. For fixed e with a nonzero coefficient,
let k_e be the smallest such k. After native substitution the lowest x term
in this residue class is

    x^(n k_e+e) a_(e,k_e)(n y).

Indeed q=x(1+O(x^n)) and r=n y+O(x^n). The displayed coefficient is not the
zero polynomial. Different e cannot cancel each other, since their x
exponents remain in different classes modulo n. Native polynomiality forces
n k_e+e>=0, and 0<=e<n forces k_e>=0. Hence every A_e is polynomial in u,r,
proving (2). This argument also proves the independence in (3). QED.

## 2. Relation to the old surface and every denominator

The old B_n embeds in R_n via

    (q,w,r)=(q,1+u r,r).

Geometrically R_n is the coordinate ring of the open subset of B_n obtained
by removing the entire curve E_0={w=r=0}. The inverse formula for u is
q^n/w on w!=0 and (w-1)/r on r!=0; these agree because q^n r=w(w-1), and
the two charts cover precisely the complement of E_0.

Thus u is not regular on B_n: it has a pole at a generic point of E_0.
Nevertheless its pullback is the GLOBAL polynomial x^n. Equation (1), not
a declaration that w is nonzero, defines it at D=0. This is the precise
source adapter missing from arbitrary denominator-clearing proposals.

The native map A^2 -> Spec R_n is surjective. If u!=0 choose x^n=u and put
D=q/x,y=(D-1)/u; if u=0 then q=0 and use x=0,y=r/n. All formulas in the
u!=0 branch have nonzero denominators. Its generic field degree is n; it
is not an assertion of a polynomial inverse.

The exact positive/negative weight lattice also changes. With weights
wt(q)=1,wt(u)=n,wt(r)=-n and w=1+ur, one has

    (R_n)_k=q^k w^(-floor(k/n)) C[w]       if k>=0,
    (R_n)_k=q^k T^ceil(-k/n) C[w]          if k<0.        (4)

For a direct proof write a monomial q^i u^j r^ell as
q^(i+n(j-ell)) w^(ell-j)(w-1)^ell and take i modulo n. The minimal allowed
power of w is -floor(k/n) for k>=0, while for k<0 both roots of T retain
the old minimum multiplicity. Monomials with that minimum already span
the indicated C[w]-module.

Consequently the old B_n exclusions must NOT all be copied blindly to R_n:
positive coefficients can now have controlled w poles. The negative-end
rational-time proof of D0/03 does extend, since its formal recursion takes
place in C(w,zeta) and permits rational higher coefficients; the lowest
negative coefficient and its T-divisibility in (4) are unchanged.

## 3. Conditional polynomial counterexample decoder on R_n

Define the bracket on R_n by

    {u,q}=u^2,
    {u,r}=n q^(n-1),
    {q,r}=1+2u r.                                      (5)

Direct differentiation of (1) gives

    J_xy(u,q)=n u^2,
    J_xy(u,r)=n^2 q^(n-1),
    J_xy(q,r)=n(1+2ur).                                (6)

These identities also show that (5) respects the relation in (2).
For ANY F,G in R_n, put

    P(x,y)=F(u(x,y),q(x,y),r(x,y))/n,
    Q(x,y)=G(u(x,y),q(x,y),r(x,y)).                     (7)

Then J_xy(P,Q)={F,G}(u,q,r), identically in the ORIGINAL polynomial ring.
The normal form (3) and finite sum (1) are exact coefficient certificates;
there is no unrecorded localization.

If {F,G}=kappa!=0, the pair (7) is a polynomial Keller counterexample, with
an exact collision for EVERY n>=2, not just even n. For any nontrivial
n-th root of unity epsilon, the two distinct original points

    (x,y)=(1,0),  (epsilon,epsilon^(-1)-1)              (8)

both map to (u,q,r)=(1,1,0). For n=2 these are (1,0),(-1,-2).
Thus the certificate missing from this enlarged decoder is precisely an
actual F,G in R_n with full bracket a nonzero constant. No such pair is
claimed here.

## 4. Primary literature and the actual imported scope

R_n is the rbar=1,k=n member u(1+u^rbar v)=w^k of the pseudo-planes in
Adrien Dubouloz and Karol Palka, The Jacobian Conjecture fails for
pseudo-planes, arXiv:1701.01425v2 (5 September 2018), Theorem C,
Corollary 5.2 and Example 5.7. The paper's hypersurface variable v is our r,
and its w is our q. Its THEOREM concerns non-proper etale ENDOMORPHISMS OF
THAT SURFACE, not polynomial endomorphisms of A^2. The relevant hypotheses
rbar>=1,k>=2 include the surface used here. The primary arXiv HTML statement
and the explicit Example 5.7 maps were read directly. No generalized
counterexample is promoted to JC2.

Source: https://arxiv.org/html/1701.01425v2

The elementary ring-intersection proof above does not depend on their
classification or on an automorphism-group theorem. Their explicit n=2 map
is tested below by direct substitutions and differentiation, so its use does
not require importing an unverified etaleness claim.

## 5. Exact test of the published lift: the pole cannot be concealed

Use the covering surface

    S_tilde={X^2 R=Z^2-1}.

The native affine-plane chart is

    X=x, Z=D=1+x^2y, R=r=2y+x^2y^2.                   (9)

It contains the X=0,Z=1 line but not the X=0,Z=-1 line. The known lift
reconstructed from the j and pi maps in Example 5.7 is

    L(X,R,Z)=(XZ,4R,2Z^2-1).                           (10)

It respects X^2R=Z^2-1, since
4X^2Z^2R=4Z^2(Z^2-1)=(2Z^2-1)^2-1. On XZ!=0,

    L^*(dX wedge dZ / X^2)=4 dX wedge dZ / X^2.        (11)

Pulling (10) through the original affine-plane chart gives the explicit
RATIONAL pair

    P=xD,   Q=2r/D^2,   J_xy(P,Q)=4.                  (12)

For a direct check use J(q,r)=2(2D^2-1), J(q,D)=x^2D and x^2r=D^2-1.
They give J(q,2r/D^2)=4 exactly. Equation (12) is NOT a polynomial Keller
counterexample. On D=0, x!=0 and r=-1/x^2, so Q has an unavoidable pole of
order 2. At (x,y)=(1,-1) its numerator is -2, not zero. Geometrically this
is exactly the image X'=0,Z'=-1 excluded from the chosen target plane chart.

The rational pair has the familiar collision away from its pole, but that
cannot compensate for failure of original polynomiality.

Changing to the opposite target chart moves, rather than removes, the pole:

    Q_opposite=(-Z'-1)/(X')^2=-2/x^2.                  (13)

The arbitrary-degree vertical shear of S_tilde,
Z'->Z'+(X')^2 h(X'), simply changes (12) to

    Q_h=2r/D^2+h(xD),   h in C[t].                    (14)

Every h preserves the double pole. In the opposite chart the pole x=0
persists instead. This is an ALL-POLYNOMIAL-h obstruction, not a bounded
search over deformation degrees. The corresponding target operation
T_h(U,V)=(U,V+h(U)) has inverse T_-h; both compositions are (U,V), proving
all four component inverse identities. Thus these are genuine invertible
target changes and cannot repair nonregularity.

More generally, composing a rational pair on either side with polynomial
plane automorphisms cannot make it polynomial if it was not: applying the
polynomial inverse would recover the original rational pair as polynomials.
This statement does not cover arbitrary birational transformations or
noninvertible modifications.

Multiplying away the denominator DOES change the Jacobian. Replacing Q in
(12) by 2r gives

    J_xy(xD,2r)=4(2D^2-1),                             (15)

which is nonconstant. Equations (12)--(15) isolate the exact failure of this
published-map construction and preserve every exceptional divisor.

## 6. What has changed, and the remaining problem

The search ring can now be R_n, not merely B_n. This genuinely admits more
original polynomial functions, including x^n=q^n/w. It is not permission
to treat every rational surface pair as a polynomial one: membership must
be proved by (3), or by the native intersection theorem.

The changed terminal constructor is now the exact equation {F,G}=kappa
in the finitely presented ring (2), with bracket (5) and decoder (7)--(8).
The published endomorphism shortcut fails at (12)'s double pole; it does
not supply F,G in (2). Further compositions require a NEW mechanism that
removes the pole while preserving the full bracket, not merely a polynomial
vertical shear, a chart swap, or multiplication by its denominator.

Proposed new graph interface, not an edit to the shared graph:
D0_MAXIMAL_NATIVE_COEFFICIENT_RING (AUTHOR-PROOF) ->
D0_PSEUDOPLANE_BRACKET_ONE (OPEN) -> POISSON_COUNTEREXAMPLE (CONDITIONAL).
The original POISSON_BRACKET_ONE in B_n remains a sufficient, smaller
producer. No statement here covers all possible Keller sources outside K.

## 7. Finite independent Luna obligations

1. Reconstruct the invariant Laurent ring and the residue-class lowest-x
   argument proving the EXACT intersection, including cancellations within
   one residue class and all u=0 fibers.
2. Check (4), (5), (6), relation reduction and the n-fold collision (8) from
   the native finite polynomials. Explicitly test u=q^n/w at D=0 using its
   polynomial representative, not illegal direct division there.
3. Check the published variable adapter and distinguish R_n, B_n and the
   covering surface S_tilde. Rebuild (10)--(15), including both charts and
   arbitrary h; report the pole valuation, not numerical samples alone.
4. Audit whether any historical B_n exclusion transfers to the new positive
   lattice. Keep the rational-time statement separate from polynomial trace
   regularity. No old universal Jung or arbitrary-source adapter is assumed.
5. Add the primary reference and adapter result to the novelty/route records
   only after review. The literature search does not establish novelty.

Executed: live connector synchronization, direct reading of primary HTML,
and the algebra written here. NOT executed: CAS, full repo gate, Lean,
independent review. No verification receipt is claimed. The new decoder is
conditional, and the attempted exact nonproper map remains rational rather
than a polynomial Keller counterexample.
