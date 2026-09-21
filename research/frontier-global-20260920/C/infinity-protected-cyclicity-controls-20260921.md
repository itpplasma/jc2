# Exact protected-space computation, cyclicity consumer and infinity controls

21 September 2026. Author: GPT-6 Astra Pro. AUTHOR-PROOF / AUTHOR-CONTROLS;
independent review pending. No unrestricted JC2 completion claim.

Continuation of infinity-protected-conductor-20260921.md, committed at
`d416a181615aa49626d03372e28c9854a36f5115`, blob
`79cb5ea489d47d5eba0b2503b4f9c75f3f96545e`. The exact checker is
`check_infinity_protected_20260921.py`, committed at
`70ce200e2245df4efee33012b6b126dbb4f0937b`, blob
`4818f617718ee3064c1e1bc3b9ed22e176547be5`. Both remote blobs agree with
the local proof/checker bytes. These claims are not reviews of either file.
Before this write main advanced to 6398c0766d919b10a1c0b8e9b0873313d68a9508.
The incoming C/290 review independently passes the original all-coprime
parallel-slice theorem; its proof text has minor marked-slice/cyclic-block
clarifications. No such PASS is claimed for this new noncoprime adapter.

## 1. A terminating exact membership computation

Keep the preceding note's actual birational polynomial parametrization
(p,q), with monic degrees 1<=n<s, and its original embedded infinity ring

    A_inf=C[[X,Z]] subset C[[w]], X=p(1/w)/q(1/w), Z=1/q(1/w).

Supply a CERTIFIED conductor exponent c with w^c C[[w]] subset A_inf.
A larger certified exponent is also safe; a smaller unproved cutoff is not.
For c>0 use the finite algebra B=A_inf/(w^c C[[w]]) inside C[[w]]/(w^c).
Since ord(X)=s-n and ord(Z)=s, the actual jets of

    X^a Z^b,   a,b>=0,   a(s-n)+bs<c                     (1)

span B. All other monomials vanish modulo w^c. An infinite formal series
therefore has the same jet as a finite combination of precisely these
monomials. No semigroup-only membership inference is used.

Let V_s be the s-dimensional space of polynomials of degree below s. The
linear map

    V_s -> (C[[w]]/(w^c))/B,       m -> jet(m/q)          (2)

has kernel W_inf, the infinity-allowed directions. It can be computed by
taking the left nullspace of the matrix of columns (1) and applying it to
the columns jet(t^j/q), 0<=j<s. For c=0 set W_inf=V_s.

At each finite non-nodal point P apply the original conductor-jet map into
T_P/A_P. Intersecting its kernels with W_inf gives exactly the protected
space W of the preceding note. Thus this construction is finite linear
algebra once the original local algebras/conductors are supplied. This is
not a claim that local algebra or conductor certification is automatic.

Write

    h_inf=dim_C W_inf,
    h_R=dim_C(W_inf intersect C[p]),
    delta_bad=sum_(P finite non-nodal) dim_C(T_P/A_P).

Restriction of the finite jet map to W_inf has rank at most delta_bad, so

    dim W >= h_inf-delta_bad.                            (3)

Every polynomial in p belongs to the finite local algebras. Therefore
W intersect C[p]=W_inf intersect C[p], and

    delta_bad < h_inf-h_R => W contains m not in C[p].    (4)

This is an explicit sufficient test, not an assumed dimension. In general
W_inf does NOT contain all lower-degree p-shears and is NOT a C[p]-module.
Do not replace h_R by 1+floor((s-1)/n) without actually proving that
inclusion. This distinction prevents importing the old R1 degree-reduction
argument into a different direction space.

## 2. The precise conditional cyclicity consumer

Under the preceding note's infinity-protected adapter, the following
implication holds, subject to independent validation of that adapter and
the marked parallel-slice input identified below:

    W not subset C[p]
       => pi1(Y_(q+W))=Z
       => pi1(A2 minus Gamma)=Z.                         (5)

Here is the dependency map. Choose a non-shear m in W. The entire line
q+tau*m is birational for every tau, and a neighborhood of tau=0 has only
the original non-nodal finite points plus persistent ordinary nodes.
These are the exact hypotheses of sections 3--5 of
`canonical-parallel-slice-rigidity-20260921.md`; coprimality is not used
again after establishing those two hypotheses.

For clarity, the two triple failures are ruled out separately: a constant
concurrence parameter would make that actual parameter nonbirational; a
nonconstant concurrence parameter on a finite triple-root-cover component
has cofinite image and would make new non-nodal points for arbitrarily
small tau. The protected profile rules that out. A generic fixed p-fibre
therefore gives parallel classes with only distinct finite double points.

The marked parallel-product input then gives normal commuting factor
images. Actual base monodromy permutes the slope classes transitively;
its root-bound-section lift dies in the universal affine base, so those
normal factor images coincide. There are at least two slope classes because
m is not in C[p]. The resulting group is abelian. Irreducibility of the
finite root-incidence image gives the positive meridian H1=Z, hence the
group is Z. The whole generic fibre also surjects into the full family
q+W; the new adapter then supplies the actual-member isomorphism.

This is a use of the specific marked product and actual-loop proof, not
an assertion that any abstract product or permutation fingerprint suffices.
The incoming C/290 review checks this mechanism at its original coprime
input scope, including the whole affine arrangement slice and the fact
that a regular cyclic group is transitive on its intermediate-field blocks.
The new applicability of that mechanism to the protected space still needs
review; C/290 does not assert a noncoprime result. Alternatively, an EXPLICIT
distinct-slope/no-triple certificate uses the reviewed C/125 fibre/Hattori
consumer and avoids the parallel-product dependency, as in section 3 below.

For an actual polynomial Keller map whose COMPLETE reduced nonproper
support is Gamma, (5) feeds the reviewed cyclic-complement source exclusion.
One direct description is: a retained smooth preimage supplies a fixed
sheet for a primitive meridian, while a transitive cyclic action of degree
mu>1 has no such fixed sheet. No other member is claimed to be a Keller
nonproper divisor, and the formal radial map is not used as a polynomial
source/target change. The conclusions concern the original source only.

If this consumer survives review, every surviving noncoprime curve must
have W subset C[p] and in particular delta_bad>=h_inf-h_R. This is a
protected-space condition, NOT the old full finite-conductor R1 equality.
No inverse implication or exhaustive classification is asserted.

## 3. Positive noncoprime calibration with a complete exact certificate

Take

    p=t^4+t,     q=t^6+t^5,     m=t^2-t+1.

These are actual degrees (4,6), not a coprime pair disguised by notation.
At infinity

    X=w^2(1+w^3)/(1+w),   Z=w^6/(1+w),
    ord(X)=2,            ord(Z-X^3)=7.

The coordinate replacement (X,Z)->(X,Z-X^3) is a formal plane automorphism.
The resulting branch has type (2,7), conductor exponent c=6 and delta_inf=3.
To justify the conductor rather than infer it from finite ranks: choose a
formal uniformizer v with X=v^2; subtract the even part of Z-X^3, then divide
its odd unit in C[[v^2]]. This gives the exact ring C[[v^2,v^7]]. Its missing
orders are 1,3,5 and all orders>=6 belong to it. Changing the uniformizer
preserves the conductor ideal w^6 C[[w]].

There is an exact membership identity

    m/q-X^2 = -w^7(1+w^3)/(1+w)^2.                       (6)

The right side lies in the conductor, so m/q belongs to A_inf. In the
coefficient basis 1,t,...,t^5, the infinity constraint matrix has row-reduced
nonzero part

    [0 1 1 0 -1 0]
    [0 0 0 1  0 0]
    [0 0 0 0  0 1].                                     (7)

Thus W_inf=span(1,t^2-t,p). In particular t^2 alone is NOT allowed, despite
its quotient having the same leading order four as the allowed m/q.
Membership requires actual coefficients, not just an allowed valuation.

The affine curve has seven ordinary nodes and no other singularities.
An exact check of this statement is as follows. Divide p(x)-p(y) and
q(x)-q(y) by x-y. Their lexicographic Groebner basis, with y eliminated
first, is

    y-2x^11+4x^9-2x^8+x^7+4x^6-4x^5+x^3-2x^2+x+1,
    x(x+1)(2x^12-2x^10+4x^9-3x^8-2x^7+5x^6
            -5x^5+2x^4+2x^3-3x^2+2x-1).

The eliminant is squarefree of degree 14; the first equation gives a unique
partner y for every x. There are no diagonal solutions because gcd(p',q')=1,
no triple images because the partner is unique, and no tangencies because
adjoining p'(x)q'(y)-q'(x)p'(y) gives the unit ideal. Hence the ordered pairs
form seven transverse nodes. Finiteness of this coincidence set also proves
birationality. Thus Bad is empty, W=W_inf and (4) holds with 0<3-2.

Here the group consumer need not rely on the parallel-product extension.
On p=u reduce the intercept polynomial to

    q=-t^3+(u-1)t^2+ut.

For any triple x,y,z of roots of p-u, put V=(y-x)(z-x)(z-y). Then

    det[(1,m(a),q(a)) : a=x,y,z]
       =V[-(xy+xz+yz)+(x+y+z)+1-2u].                    (8)

For a triple excluding the fourth root a of t^4+t-u, its elementary
symmetric sums are -a and a^2. At u=1 the bracket in (8) is
-(a^2+a+1). Since gcd(t^4+t-1,t^2+t+1)=1, every triple determinant is
nonzero. Distinct roots with equal m-values satisfy x+y=1; equality of
p-values then forces xy=1 and u=0. Thus at u=1 every slope is distinct.
The polynomial p-1 is squarefree as well. This verifies the ENTIRE fibre
certificate without numerical approximations to any root.

Consequently the reviewed monic-fibre/Hattori consumer gives universal
cyclicity for this exact protected family; the new member adapter transfers
it to the original noncoprime curve. This example is a POSITIVE CALIBRATION,
not a claim of a newly excluded JC2 sector: its ordinary generic-infinity
geometry was already addressed by C/145--146. Its purpose is to verify that
the stricter protected space can contain a useful direction and can feed
an existing source consumer without a hidden coprime premise.

## 4. Deepest calibration where the criterion correctly remains silent

For the reviewed C/280 example set

    p=t^4+t,     q=t^6+(3/2)t^3.

Its infinity germ satisfies the EXACT identity

    Y=Z+(3/4)Z^2-X^3
      =(1/8)w^15/(1+(3/2)w^3)^3.                        (9)

The change (X,Z)->(X,Y) has invertible linear part. With ord X=2 and
ord Y=15, the same even/odd normal-form argument proves type (2,15),
conductor c=14 and delta_inf=7. The full infinity constraints now give

    W_inf=span(1,p).

The exact row-reduced constraints on 1,t,...,t^5 are

    [0 1 0 0 -1 0]
    [0 0 1 0  0 0]
    [0 0 0 1  0 0]
    [0 0 0 0  0 1].                                    (10)

The finite constraints cannot add directions; 1 and p satisfy them, so
W=span(1,p). There is no protected non-shear direction to use. Truncating
only at order 7 would incorrectly accept m=t^2; truncating at the actual
conductor 14 rejects it. The checker contains this deliberate short-jet
negative control.

C/280--282 already excludes this particular curve by an actual simple-
tangency corridor and generating local group, NOT by the new protected
space. Equation (10) shows why a universal source-generation argument still
has work to do. Do not relabel this calibration as a new exclusion or infer
that every deep-infinity protected space has a useful direction.

## 5. Other guards and actual validation

The preceding adapter rejects the nonbirational line p=t^3,
q=t^6+t^4, m=t^4: m belongs to the finite local algebra but m/q has infinity
order 2 below its minimal nonconstant order 3. The checker verifies actual
map degrees 1 and 3 before and at q-m=p^2. Conversely p=t^9,q=t^10 has
smooth infinity, which permits t^4 there, but the finite local algebra
C[[t^9,t^10]] rejects it. Both ends must be checked.

Even legal p-shears can fail the infinity test: for p=t^2,q=t^7, 1 and p
are allowed but p^2/q has order 3, below the infinity ring's minimal order
5. Thus W_inf is not a C[p]-module and cannot be substituted into C/268's
module proof.

The companion checker passed 15 exact tests under Python 3.13.5 and
SymPy 1.14.0. They include the matrices above, actual Groebner elimination,
all-fibre determinant/gcd certificates, the formal radial inverse to fixed
jet order, three embedded-ring comparison controls, five birational
parameter checks, and invalid/undertruncated-input controls. Finite tests
are implementation checks, not universal mathematical proof or independent
review. The primary proof of (3), birationality for every parameter, the
member transfer, and the marked parallel consumer require separate review.

## 6. Integration boundary

The companion receipt proposes two AUTHOR evidence nodes: the actual
infinity-preserving member adapter and its protected-space cyclicity
consumer. It does not change the canonical graph, broaden C/290
automatically, or add a claim of universal special-infinity coverage.
The concrete remaining producer is either a useful protected direction
(or an exact certificate) for an unclosed source class, or a same-frame
source-generation theorem for the directions exhausted by protected
rigidity. No further numerical degree census is requested.

END OF INFINITY-PROTECTED CYCLICITY AND CONTROLS.
