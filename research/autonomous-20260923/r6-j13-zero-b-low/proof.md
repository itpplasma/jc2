# The special (4,10), I=1, literal j=13 sector is empty

23 September 2026. AUTHOR-PROOF; independent review required. Author only;
no authoritative status changes. Frozen revision and patch are in freeze.json.

## Claim and source

No plane polynomial Keller map over C has complete nonempty irreducible
nonproper divisor D with birational polynomial normalization of exact
coordinate degrees (4,10), intrinsic finite excess I=1, and literal first
odd infinity index j=13. The new marked-cap argument excludes every
2<=e<=6 simultaneously, including the remaining e=5,6 cases.

Keep R=C[P,Q] inside S=C[x,y], its actual finite normalizer Y, original
X=Spec S, all retained and missing labels, and one connector frame. The
normalizing polynomials p(t),q(t) belong to the target curve, not the Keller
pair. Birationality means C(p,q)=C(t). Intrinsic I is the sum of branch
multiplicity minus one over finite analytic branches.

Reviewed inputs, with exact paths and hashes in inputs.json:

* The slack-one source extension, sections 0--3 and Luna full review:
  the finite-multibranch case gives mu=2e, e>=2, smooth Y, sole missing
  residue-one M=A1 of index e, and an isolated finite cusp (2,2e-1).
* CAP-SI and its scope audit identify the literal cable parameter a=20-j.
* Bridge B, sections 0--5 and Luna review: signed cap, every retained
  filling, cable Euler equation, and full source-star decomposition.
* The a17/e5 proof, sections 1--4, and Luna review: one-boundary S3
  homology, companion Euler accounting and ordinary companion obstruction.
  These companion statements concern T(2,5); we recompute the outer slope.
* C410 and its independent review give finite cusp exponent <=11 if j>=5.
* The node-free exclusion and its review exclude the all-finite-unibranch
  alternative without an end or degree restriction.

## Infinity delta and index cutoff

The same literal parameter is u=q^(-1/10), with p=u^(-4)A(u). Scale the
leading coefficient of A to one. At j=13 its even part is a unit E(u^2),
and A(u)=E(u^2)+c*u^13+O(u^14), c!=0. In the projective chart at infinity,
X=p/q=u^6 A(u), Y=1/q=u^10. Set s=u A(u)^(1/6), so X=s^6.
Modulo the first odd correction, this is an odd invertible change of
parameter; its inverse has even correction of order 14 with nonzero
coefficient -c/6. Therefore Y(s) has leading exponent 10, no odd term
before exponent 23, and coefficient -10c/6 at exponent 23. Lower even
terms do not change the gcd chain 6,2,1. The characteristic sequence is
(6,10,23), and its semigroup generators are (6,10,43), since the last
semigroup generator is 3*10+(23-10)=43.

The Apery set modulo 6 is (0,43,20,63,10,53). Its sum is 189, so its
number of gaps is 189/6-5/2=29. Equivalently the conductor is
(3-1)*10+(2-1)*43-6+1=58. Hence delta_infinity=29. Degree ten and rational
normalization give total delta 36, leaving finite delta 7. The isolated
cusp contributes e-1 and the distinct multibranch point at least one;
this independently gives e<=7.

For the actual cutoff used below, reviewed C410 applies to the same p,q
and same literal j=13>=5. Its bound 2e-1<=11 gives e<=6. Thus we do not
mistake the delta-only bound e<=7 for the sharper cusp bound. The delta
calculation is a consistency check, not needed by the cap contradiction.

## Zero-B filling: direct H1 calculation

Here a=7, c_inf=2(2-1)(5-1)+(7-1)=14 and B=2a-c_inf=0.
Bridge B gives G=e, N=1, A_cap=0 and h_*=-lambda. This is a fibre
filling, not a cone of order zero or a regular Seifert filling.

Let C_* contain the missing peripheral orbit, and k its retained tori.
Each retained boundary has degree one, 0<=k<=e, D_*=e+k. After restoring
these retained tubes, the Seifert base has genus b, one missing boundary,
t>=1 outer boundaries, and v order-two cones. Its Euler equation is

    4b+2(t-1)+v=e-k.                                  (1)

Fill the missing boundary by lambda, obtaining W inside the actual S3.
In a Seifert presentation this sets h_*=1. The base product relation
eliminates the missing boundary generator. Each cone relation becomes
z_i^2=1; the 2b handle and t outer boundary generators remain free. Thus

    H1(W;Z)=Z^(2b+t) direct-sum (Z/2)^v.                (2)

Every compact connected submanifold of S3 with t torus boundaries has
H1=Z^t (the reviewed separating-torus Mayer--Vietoris argument applies
also to reducible W). Consequently b=v=0, and (1) gives

    k=e-2(t-1).                                       (3)

This is the actual zero-B filling calculation. No positive-cone formula
has been continued through zero, and no Seifert structure is asserted
for W after its fibre filling.

## Complete companions and the literal splice slope

Keep every inverse image of the companion torus. Its incidence graph in
S3 is a tree. All cable pieces other than C_* fill to solid-torus leaves.
Each raw companion therefore has exactly one edge to C_*. Restore its
retained leaves to obtain the one-boundary Seifert submanifold Q_i of S3.
Write L_i for its distinguished edge degree, n_i for its fibre degree,
q_i=L_i/n_i, and r_i for its retained leaf count. All its leaves have
degree n_i and fill regularly. The complete sheet equations are

    D_i=n_i(q_i+r_i), sum L_i=e+k, sum D_i=2e.         (4)

Homology of Q_i allows genus zero and at most one cone each of orders
2 and 5. Write their indicators a2,a5 in {0,1}. Its Euler equation is

    1-a2/2-4a5/5=-3(q_i+r_i)/10+r_i,
    7r_i=3q_i+10-5a2-8a5.                            (5)

On the target splice torus use the positive meridian m0 and preferred
longitude ell0. The literal fibres and a unimodular complementary curve
are

    hC=7m0+2ell0, d=4m0+ell0, h0=10m0+ell0=13d-6hC.

The determinant of (d,hC) is one. Since N=1, hC acts trivially on the
whole distinguished cable orbit. Each outer orbit of size L_i is
therefore a single d-cycle. Its companion fibre is d^13, giving

    n_i=L_i/gcd(L_i,13), q_i=gcd(L_i,13).              (6)

For 2<=e<=6, each 1<=L_i<=e+k<=2e<=12. Thus q_i=1. The four right sides
of (5) are 13,8,5,0; the only nonnegative multiple of seven is zero.
It follows that r_i=0 and (a2,a5)=(1,1) for every companion. Hence D_i=L_i.
Equation (4) forces k=e, and then (3) forces t=1.

The sole companion is an ordinary one-boundary degree-2e cover of the
T(2,5) exterior, with no retained leaves. Its fibre acts as a full 2e
cycle, since q=1. The torus-knot group has x^2=y^5=h0. A square root x
of a full even cycle would commute with that cycle; its centralizer is
the cyclic group it generates. The congruence 2a=1 modulo 2e has no
solution. This contradiction excludes all 2<=e<=6.

## Composition, controls and exact scope

If the complete D has a finite multibranch point, the reviewed source
entrance and C410 yield exactly the marked source and 2<=e<=6 just
excluded. Otherwise the separately reviewed node-free theorem excludes
D. This proves the claimed entire literal j=13 source sector.

The decisive dimension-two inputs are the actual S3 source boundary and
a rational plane-curve cusp bound. The three-dimensional control in
docs/control-normalization.md has neither this S3 decomposition nor this
plane-curve contract. This argument does not imply its invertibility.

The nearest surviving local companion record q=3,r=2,a2=1,a5=0 satisfies
(5), and is not ruled out by Euler accounting alone. It is excluded here
by the actual slope and L<=12. At L=13 the changed slope allows q=13
and (5) allows r=7,a2=a5=0; that is an arithmetic control, not a cover
or Keller realization. Thus neither q=1 nor this proof is asserted at
unbounded e. The independent H1 calculation agrees with the reviewed
Bridge B free-product calculation at B=0.

No I>=2, reducible support, other end, arbitrary-degree cap theorem or
unrestricted JC2 conclusion is claimed. Review must check the zero-fibre
H1 presentation, the slope 13, all retained sheets, and the shared-source
C410/node-free composition. No independent review has been performed by
this author.
