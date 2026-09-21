# Fixed-p boundary repair: both L=5 exceptional strata are cyclic

21 September 2026. GPT-6 Astra Pro. **AUTHOR-PROOF / REVIEW PENDING.**
Continuation of `proof.md`, frozen at commit
`de14e021721b9160a94f59fe5e301de73a7c60f5`, blob
`61143649865b8676b7d8783e6afc939f2db3e63e`.
This is a second mechanism, not an amendment deleting that paper's strict
fixed-degree hypothesis. Universal special-infinity/JC2 remains OPEN.

## Theorem and exact enlargement

For every odd L>=5 and b,c in C*, put

    h=t^3+c, p=h^2, q=h^L+b*t^2, Gamma=image(p,q).

Then pi1(C^2 minus Gamma)=Z. Consequently Gamma cannot be the COMPLETE
reduced irreducible nonproper divisor of an actual polynomial Keller map
of original field degree mu>1. All four polynomial inverse identities in
`docs/target.md` follow for the scoped source implication exactly as in
`proof.md` section 8, not for arbitrary sources.

The first paper proves this for all L>=7, and for L=5 off two parameter
loci. This supplement closes BOTH L=5 loci. Thus only the two L=3 exceptional
parameter-equivalence classes remain within this family. This is not a
claim that all possible Keller nonproper curves belong to the family.

## 1. The failed direction becomes usable in a different projection

Write rho=b^3/c^13. The exceptional loci at L=5 are rho=2 and rho=T_5,
with A_5=675/676 and T_5 as defined in `proof.md`. Put

    a=c^2             for rho=2,
    a=A_5*c^2         for rho=T_5,
    m=h*(p-a)^2,
    f_lambda(u)=u^2+lambda*(u-a)^2,
    q_lambda=h*f_lambda(p)+b*t^2.

The direction m has the SAME degree 15 as q, not smaller. At lambda=-1,

    q_-1=2a*h^3-a^2*h+b*t^2,

whose degree is nine. The fixed-degree directional-resultant adapter in
`proof.md` section 6 is therefore inapplicable over the whole parameter
line. We do not pretend this failure disappeared.

Instead retain the ORIGINAL projection p=h^2, of degree SIX for EVERY
lambda. Section 2 of the first paper supplies an explicit normalization
inverse and a monic degree-six polynomial in the second coordinate for
EVERY f, including f_-1=2a*u-a^2. Hence every member is birational and every
vertical u-line has only finitely many discriminant values, even at -1.
We now verify the ACTUAL original member is a good line for C/122 section 1
in this projection. Generic projection directions are unnecessary here.

## 2. Exact discriminant with the actual six sheets

For arbitrary f, the literal defining polynomial from `proof.md` factors
after adjoining H with H^2=u as

    F_f(u,v)=((v-H*f(u))^3-b^3*(H-c)^2)
             *((v+H*f(u))^3-b^3*(H+c)^2).

This retains the two actual h-blocks and all three roots in each. Define

    R_f(u)=-64*u^3*f(u)^9+96*u^2*b^3*c*f(u)^6
           -3*b^6*(9*u^2-2*u*c^2+9*c^4)*f(u)^3+8*b^9*c^3.

The resultant in v of the displayed cubics is -8*H^3*R_f(H^2). Their
individual discriminants multiply to 729*b^12*(u-c^2)^4. From the root
formula for the discriminant of a product (all within-factor differences
and all squared cross-factor differences) one obtains identically

    Disc_v(F_f)=46656*b^12*u^3*(u-c^2)^4*R_f(u)^2.          (B1)

The checker verifies both underlying polynomial identities exactly. This
is the actual resultant/discriminant, not merely a valuation budget.

For f=f_lambda, the exceptional conditions give

    R_f(a)=0, dR_f/du(a)=0 identically in lambda.

For rho=2 this also follows from the fixed cusp/smooth collision and its
intersection two; for rho=T_5 it follows from the fixed tacnode. They can
instead be checked directly in (B1), as the certificate does. Therefore

    Q_lambda(u)=R_f(u)/(u-a)^2

is a polynomial in C[lambda,u]. Its generic u-degree is 19 and leading
coefficient -64*(1+lambda)^9. In particular the degree is 19 at lambda=0.

## 3. Two exact certificates are exhaustive, not sample evidence

There is only ONE target-equivalence orbit on EACH exceptional parameter
locus. Given a representative (b0,c0), choose alpha^3=c/c0, reparametrize
t=alpha*z, and apply the invertible target scaling

    (u,v) -> (alpha^-6*u, alpha^-15*v),
    inverse (u,v) -> (alpha^6*u, alpha^15*v).

This sends c to c0 and b to b*alpha^-13. Equality of rho implies the new b
has cube b0^3; changing alpha by a cube root of unity makes it exactly b0.
These are legitimate polynomial target automorphisms and normalization
reparametrizations, not covers of a different source. Thus it suffices,
with proved exhaustive coverage, to certify the two rational representatives

    cusp/smooth:  b=512, c=4, a=16;
    tacnode:      b=-6834375/268435456, c=-13/32, a=675/4096.

The exact quotient Q_0 has degree 19, is squarefree over Q, and has nonzero
values at 0,c^2,a in BOTH cases. These are explicit polynomial certificates,
not a search for generic parameters. To make the certificate small, here
are the descending coefficients of its monic reduction modulo 101:

    cusp:
    [1,32,-40,22,36,-36,35,-4,2,-23,-36,-11,-24,-4,-20,-31,-13,46,-48,20]

    tacnode:
    [1,-30,-32,34,19,-39,26,32,-43,49,24,-29,15,13,-5,12,-43,4,-40,-3]

In each case gcd(Q_0,Q_0')=1 modulo 101. The first polynomial evaluates
to 20 at 0 and 42 at 16. For the second, c^2 and a reduce to 77 and 86;
the evaluations at 0,77,86 are respectively 98,33,76. All are nonzero.
The leading coefficients and denominators used in the reductions are
nonzero modulo 101. These certificates imply the corresponding rational
squarefreeness/nonvanishing assertions: a repeated characteristic-zero
factor or a zero evaluation would persist under this good reduction.

`boundary-certificate.json` retains the full primitive integer coefficients,
the rational quotient content and nonzero rational evaluations, so both the
reduction and Euclidean gcd are reproducible. `check_vertical_boundary.py`
also checks the rational gcd directly and the two universal identities (B1).
No numeric roots or topology oracle is used.

## 4. Literal exceptional-set test for the fixed-p line lemma

Apply the unchanged C/122 section-1 lemma with parameter Z=A1_lambda,
line variable u, and monic puncture polynomial F_(f_lambda)(u,v). The last
coordinate is v, with degree six for all lambda. Every member is birational,
so NO entire u-line lies in its discriminant support.

Because Q_0 has 19 distinct roots and full generic degree, Q_lambda has no
repeated positive-u-degree factor in C[lambda,u]. It has no parameter-only
factor either: such a factor would vanish at some finite lambda and make
(B1) vanish identically on that u-line, contradicting birationality and
separability. The nonzero evaluations at 0,c^2,a also show none of the
three fixed factors divides Q_lambda. Consequently a reduced polynomial
for the global discriminant support is, up to a nonzero constant,

    d(lambda,u)=u*(u-c^2)*Q_lambda(u)                for cusp/smooth,
    d(lambda,u)=u*(u-c^2)*(u-a)*Q_lambda(u)          for tacnode.

Its generic u-degrees are respectively 21 and 22. The exact certificates
prove that d(0,u) has that many DISTINCT roots and the SAME degree. Hence

    leading_u(d)(0) != 0, disc_u(d)(0) != 0.

These are precisely the literal good-line conditions, with no assertion
that the original member is generically placed by definition. C/122 gives

    pi1(C^2 minus Gamma) ~= pi1(Y),
    Y={(lambda,u,v): F_(f_lambda)(u,v)!=0}.                 (B2)

The degree drop at lambda=-1 lies in the excluded parameter set of the
line lemma, not at the chosen original member. The lemma never requires
all parameters to be good lines; it requires fixed puncture degree and no
whole line in the discriminant, both proved above. No infinity germ is
silently identified across the degree drop.

## 5. The actual marked product and source composition

At a generic u0 avoiding 0,c^2,a and the finitely many collisions, the
six lines in the (lambda,v) slice of Y have slopes

    +sqrt(u0)*(u0-a)^2  (three lines),
    -sqrt(u0)*(u0-a)^2  (three lines).

The intercepts within each class are distinct. There are exactly nine
ordinary finite cross-intersections, so the marked F3 times F3 argument
of `proof.md` section 7 applies with no change. Its only relevant global
hypotheses are the monic degree-six equation, irreducible incidence,
outer root-bound section and actual p-six-cycle exchanging the blocks.
None depends on a fixed degree of q. Thus pi1(Y)=Z, and (B2) proves the
new L=5 conclusion. The actual-source argument in section 8 of that paper
then applies to the COMPLETE divisor with its original mu-sheet action.

This is an author extension of the application, not an inherited PASS
from C/290 or C/301. Fresh independent review must check in particular the
reduced GLOBAL discriminant, the orbit coverage, and the scope of C/122.

## 6. Surviving residual and a decisive negative control

For L=3, the corresponding squared direction has h-degree five, larger
than the original three. In (B1) R_f then has generic degree 21 but at
lambda=0 only degree 12. The original parameter fails the leading-degree
condition. The checker explicitly rejects this mutation. One cannot use
(B2) merely because all the resulting parametrizations are birational.

Thus only two explicit equivalence classes remain within this family:
L=3, rho=2 or rho=T_3. The first paper gives rational representatives
(b,c)=(32,4) and (-2187/20000,-7/20), respectively. They have a cusp/smooth
intersection of multiplicity two or a cusp plus tacnode; all other finite
singularities are ten nodes. Their fixed-p protected/contact spaces are
shear-only, and the current boundary repair fails the literal good-line
condition. This is a source-obstruction handoff, not a claimed counterexample
or an assumption that the N-sheet worker has closed these cases.

The global gap is still actual-source coverage beyond this family, together
with these two residuals. The original general cyclicity theorem was
already reviewed before this session; this packet advances its producer
and gives a second, projection-specific repair beyond strict protection.
