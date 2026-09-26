# Unit descent on the complete cusp pullback

**MODE / RESULT:** REPAIR / exact carrier criterion and scoped no-go.
No promotion is claimed; this packet requires fresh independent review.

**Claim and scope.** For an actual polynomial Keller pair, affine units do
not produce a finite cross-factor gluing obstruction on its complete reduced
cusp pullback. Distinct factors are disjoint, and every tuple of component
units glues. The image of the original plane's unit group is exactly the
diagonal constants. Using that smaller image requires an additional ambient
unit-extension hypothesis, which the adjunction identities do not supply.

## Frozen source and notation

Base commit: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.
Archive: `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.
Exact input and output hashes and the payload patch digest are in
`manifest.json`. Computation uses QQ[x,y], variable order x,y; mathematical
statements use C. No numerical approximation, degree cutoff, saturation,
host service, or source-global search is used.

Let S=C[x,y], J(P,Q)=kappa in C*, gcd(r,s)=1, 1<r<s, beta != 0, and
T=Q^r-beta^r P^s=product_i T_i. The product retains **all** irreducible
factors. Write R_T=S/(T), R_i=S/(T_i), H_i=T/T_i. These symbols denote
curve rings; A in the project contract continues to denote the integral
closure of C[P,Q] in the source field.

The archived packets 26 and 29 supply the relevant source setting; the
arguments below reprove the local premise actually used. Packet 52 fixes
the open sign boundary. The idea bank is unreviewed and supplies no premise.

## 1. Actual-source disjointness and the exact unit image

**Proposition 1.** T is reduced; its distinct affine components are disjoint;
and

    R_T = product_i R_i,       R_T* = product_i R_i*.

Every H_i is a unit of R_i. The image of S* -> R_T* is exactly

    {(c,...,c): c in C*}.

**Proof.** The polynomial inverse Jacobian matrix gives
(T_x,T_y)=(P^(s-1),Q^(r-1)). A repeated factor would give a curve in the
finite fibre P=Q=0, impossible because the Keller map is etale and hence
quasi-finite. Away from this fibre, the pullback curve is smooth. At a point
over the cusp, etale local coordinates identify its completed local ring
with C[[p,q]]/(q^r-beta^r p^s), which is a domain since gcd(r,s)=1.
Thus every affine point has only one analytic branch; two distinct global
components cannot meet. Nullstellensatz now gives (T_i,T_j)=S for i != j,
and the Chinese remainder theorem gives the asserted products. Every T_j
with j != i has no zero on C_i, so H_i is invertible in R_i. Finally
S*=C*, and its restriction consists precisely of diagonal constants. QED.

In particular, a tuple (u_i) in product R_i* admits polynomial lifts h,k
of itself and its inverse, satisfying

    h k = 1 + T q,      q in S.

It admits a lift in S* **if and only if** all u_i are the same nonzero
constant. The equality modulo T does not imply h k=1 in S. Pic(S)=0
does not change this: a trivial line bundle on the curve need not have
every automorphism lifted to an automorphism of the trivial plane bundle.

## 2. Exact boundary and conductor criterion

Let N_i be the normalization of R_i, U_i=Spec N_i, Cbar_i its smooth
projective completion, and E_i=Cbar_i minus U_i, retaining every puncture.
Let c_i be the conductor ideal in R_i and N_i. Given integer divisors D_i
supported on E_i, they are the divisors of a tuple of R_T-units exactly when:

1. Each D_i is principal on Cbar_i. Equivalently its class in
   Pic(Cbar_i) is zero; degree zero alone is insufficient in positive genus.
2. For a function u_i with div(u_i)=D_i, its residue in N_i/c_i belongs
   to the image of (R_i/c_i)*.

There is no cross-factor condition. Multiplying u_i by a nonzero constant
does not affect either test, and the constants can be chosen independently.

**Proof.** A rational function with divisor supported on E_i is an
invertible regular function on U_i. The conductor square is a pullback:

    R_i = N_i x_(N_i/c_i) (R_i/c_i).

Indeed, lifting the second coordinate to R_i leaves a difference in c_i,
which is contained in R_i. A pair of units in this square yields a unit in
R_i; conversely an R_i-unit gives such a pair. This proves both directions,
and Proposition 1 assembles the components. QED.

The normalization part alone is the standard divisor exact sequence, here
also immediate by taking a rational function with a specified divisor:

    1 -> C* -> N_i* -> Div_(E_i)(Cbar_i) -> Pic(Cbar_i).

For an inherited (r,s)-cusp, in its normalized local parameter z,
the completed conductor is z^M C[[z]], M=(r-1)(s-1).
The descent test says that u_i has nonzero constant term and its coefficients
at every numerical-semigroup gap n not in <r,s>, 0<n<M, vanish.
Smooth affine points impose no conductor condition. This retains genuine
intracomponent cusp data, but creates no coupling between different T_i.

For the actual units H_i, both tests hold automatically. Their boundary
divisors may have nonzero positive and negative coefficients. Neither their
principality nor the plane's constant units gives a sign for a coefficient.

## 3. Localization and the surviving ambient criterion

For any squarefree nonconstant T in S, unique factorization proves

    S[1/T]* = {c product_i T_i^n_i: c in C*, n_i in Z}.

The exponent map identifies S[1/T]*/C* with Z^(number of factors).
Its kernel on units regular and invertible across every T_i is zero.
This supplies no relation among arbitrary different factor exponents:
every integer exponent vector occurs in the localization.

More generally, a rational F in C(x,y)* belongs to S* exactly when its
valuation at **every affine irreducible prime** vanishes. Factoring a reduced
numerator and denominator proves this directly. Thus the sound conditional
suffix is: construct an ambient rational F, prove F and F^-1 regular on
the whole plane, and prove F nonconstant; then S*=C* gives a contradiction.
Units of R_T, normalization units, and functions regular only in S[1/T]
do not provide that construction. A boundary divisor calculation may prove
the missing regularity, but must retain all affine primes and punctures.

## 4. Exact controls and the two failed variants

**Variant 1: complete factor units should extend to an ambient unit.**
Use one polynomial pair

    P=x^2, Q=x^3+xy-1, J=2x^2, mu=2,
    T=Q^2-P^3=a b, a=xy-1, b=2x^3+xy-1.

Both components are C*, parametrized by
(x,y)=(t,t^-1) and (t,t^-1-2t^2), t != 0. They are disjoint: b-a=2x^3
and a=0 make x invertible. An exact Bezout certificate is

    (y^3/2)b - (y^3/2+3+3a+a^2)a = 1.

Here H_1=2t^3 and H_2=-2t^3 are nonconstant component units. Since
T(0,y)=1, q=(1-T)/x is a polynomial and xq=1-T: x is a unit on the
complete reduced pullback while its ambient divisor is the line x=0.
The H_i tuple itself has polynomial lift a+b and is a quotient-ring unit.
Each H_i has boundary divisor 3[0]-3[infinity].

This is an exact same-source polynomial, cusp-form, mu=2 control, etale
along its entire T. It is **not Keller**, not literal RNS, and has no source
point over the centered cusp origin. It falsifies the asserted implication
from unit/CRT data, not any theorem adding the missing Keller or centered
fibre hypotheses. The extension degree follows from P=x^2 and
y=(Q+1-x^3)/x; the nontrivial conjugation x -> -x fixes P,Q.

**Variant 2 (repair): normalized units are constrained by finite gluing.**
Such a constraint exists for general reducible curves, but actual-source
disjointness removes it here. A precise comparison uses a=xy-1 and

    b_n=a+x product_(j=1)^n (x-j),    n=1 or 2.

Each component is C*, and they meet transversely exactly at x=1,...,n.
A pair (c_1 x^u,c_2 x^v) glues iff c_1 j^u=c_2 j^v at each node.
For n=1 all exponent pairs glue after c_1=c_2; hence a connected complete
curve can still have many nonconstant units. For n=2 the exact condition
is c_1=c_2 and u=v. In particular (x,1) passes the node at 1 and fails
the node at 2. All components belong to one explicit polynomial product.
These intersecting controls are not etale cusp pullbacks, so importing
their finite gluing obstruction into the actual RNS curve is invalid.

`certificate.py` checks the polynomial identities, both complete
parametrizations, Bezout comaximality, Jacobians, node transversality, and
positive/negative matching controls. A mutation Q=x^3+(x-1)y produces
a squarefree cusp pullback containing (0,0), where x vanishes; the unit
test correctly fails. A genuine Keller calibration P=x,Q=y+x^2 has
J=1 and cusp normalization (x,y)=(t^2,t^3-t^4), with constant units.
These are independent algebraic controls, not checks of repository state.

## First gap, scope and next distinct test

**First gap:** no ambient rational F with globally cancelled affine divisor
has been constructed from the proposed factorwise assignments. Likewise,
no proof forces those assignments into the diagonal image of S*.

**Surviving conditional suffix:** the boundary-principal/conductor criterion
is exact; an independently justified ambient unit extension would invoke
S*=C*. The ordinary quotient or localization unit argument is exhausted.

**Non-claims:** no global sign, no positive-ramification exclusion, no
B0_NEW_GLOBAL_INPUT promotion, and no JC2 closure. In particular the known
clean-point identity Delta=e/gcd(e,I_y)-1 and its positive finite terms
are unchanged. This packet supplies no new numerical ramification budget.

**Next distinct test:** provide an explicit rational F in the common source
field from the joint P,Q arrays and actual factors, then list all affine
prime valuations of F and F^-1. A factorwise boundary ledger alone is not
that adapter. If no such construction is proposed, pursue another invariant
rather than repeating the unit argument.
