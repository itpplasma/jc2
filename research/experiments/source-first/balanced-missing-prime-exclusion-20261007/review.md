# Independent review of balanced missing-prime exclusion

2026-10-07. Independent reconstruction of the frozen author candidate.

VERDICT: PASS

REVIEWED SCOPE: Every actual affine missing height-one prime of the full
normalization of C[P,Q] in C(X,Y), for a literal polynomial Keller source
C[X,Y], and every genuine polynomial source frame. Equal opposite values
v(X)=-M<0<v(Y)=M are impossible. The proof covers e=1 and does not require
mu>1 as an additional hypothesis. The explicit non-Keller host is accepted
as a full-normalization control, with its actual source open and every
retained prime accounted for.

FIRST BAD BRIDGE: none in the reviewed scope.

REPLACEMENT ARGUMENT: none required. The zero-sum forced row and its changed
pole comparison reconstruct directly; they are not obtained by dividing
the positive-sum cofactor equation by a vanished weight sum.

## Frozen input

Read base: `03f1651c0461bf1f214a6fe8c642dbfc35d661f1`.

Result SHA256:
`79c8fa5bf5277b6a325c3b2ee487e52b3dac54fa4f1a189dad4ba5d37d30f844`.

No-index binary patch SHA256:
`1d11de2f0d0e114bbac5e23d23dcfaefda7f6a13bf33f02f17d0559f679dd39f`.

Both digests were recomputed before reconstruction. Each of the four pinned
dependency files agrees with its declared SHA256 and its blob at the base
commit. The reviewed missing-prime geometry supplies v(dX wedge dY)=e-1,
both outputs regular at the prime, and the same polynomial constant
Jacobian in every transported source frame. Only that precise local source
information and the polynomial Euler construction are needed here.

## 1. Leading evaluation and every output-weight case

Assume v(X)=-M, v(Y)=M, with normalized M>=1. Write their leading terms
as a*t^(-M) and b*t^M. The coefficient of the possible order-minus-one
source wedge is -M*d(ab), up to the chosen orientation with dt. Since the
actual wedge order is e-1>=0, d(ab)=0 in the residue field. In
characteristic zero, the constants of the one-variable function field over
C are C; hence ab=c0 in C*. Thus Z=XY has nonzero constant residue.
This argument uses neither output residue being nonconstant.

Give X,Y primitive weights (1,-1). Translate both target outputs by their
global constant monomials. This preserves the constant Jacobian, target
ring and full normalization. Neither translated output can be constant,
and a weight-zero top must be a nonconstant polynomial in Z.
Let their highest weights be r,t, initially arbitrary integers.
Differentiation shifts weights by -1,+1, so their bracket has weight at
most r+t, with lower-top contributions strictly below that weight.

If r+t<0, no constant term can occur in the bracket. If r=t=0, the tops
are polynomials in Z and commute; all remaining bracket terms have strictly
negative weight. Both alternatives contradict the nonzero constant J.

If r+t=0 and the weights are nonzero, swap outputs to write r=N>0,t=-N.
The tops are X^N f(Z),Y^N g(Z) with nonzero polynomials f,g. Their ordinary
Jacobian is

    N Z^(N-1) [N f g+Z(fg)'].

It must be the entire nonzero constant Jacobian. For N>=2 it vanishes at
Z=0. For N=1, the equation (Zfg)'=kappa integrates to
Zfg=kappa Z, since its constant term is zero. Thus f,g are constants.
The positive-weight output has nonzero top evaluation and actual pole M,
contrary to its regularity at the affine normalization prime.

It remains to consider r+t>0. The top bracket must vanish. Weighted Euler
then gives r P_top dQ_top=t Q_top dP_top. If one weight is zero, this
forces its top constant, excluded by the translation. If the weights have
opposite signs, factor valuations in this identity force every factor
multiplicity of both polynomial tops to be zero, which would make them
constants. Therefore both weights are positive. Their logarithmic
relation yields powers c1 h^b,c2 h^d of a polynomial h with gcd-one
irreducible-factor multiplicities, b,d>=1 and D=wt(h)>0.

Both outputs being regular forces their positive-weight tops to evaluate
to zero at c0. Homogeneous evaluation is a monomial prefactor times a
polynomial in c0, so Z-c0 divides h. Factoring minimal X,Y exponents gives
h=X^uY^v phi(Z), with phi(0)!=0, phi nonconstant and D=u-v>0.
These cases exhaust every integer pair r,t. No assumption that both
outputs vary along the boundary has entered the argument.

## 2. Actual Euler field and the zero-weight forced row

Choose alpha=b, beta=2d, lambda=b+2d and s=b+d. The polynomial field

    E_X=(alpha P Q_Y-beta Q P_Y)/kappa,
    E_Y=(-alpha P Q_X+beta Q P_X)/kappa

satisfies E(P)=alpha P, E(Q)=beta Q and div E=lambda. Integrating the
polynomial divergence-free remainder gives E=H_K+lambda X partial_X,
with H_K=K_Y partial_X-K_X partial_Y. The top of K is a nonzero scalar
h^s: alpha*d-beta*b=-bd is nonzero. Rescale h by a constant s-th root to
normalize K_top=h^s. All field entries and both outputs remain polynomials
in this same source; a boundary unit Jacobian would not justify this step.

The rational field is C(Z,X), with weights zero and one. Use the degree
completion C(Z)((X^-1)). For a nonzero homogeneous rational F of weight N
in ker H_h, weighted Euler and D!=0 give dF/F=(N/D)dh/h. Factor valuations
and primitive multiplicities force N/D to be an integer, including N<0,
and F is a constant times h^(N/D). Nonconstant residue functions are not
extra kernel coefficients. Zero rows cause no difficulty.

The binomial root zeta=K^(1/s) has top h. Its homogeneous coefficients,
and those of all integer zeta powers, are rational functions with poles
only on h. Each row has finitely many contributing terms because the
lower part of K/h^s has strictly negative weight. Differentiation is
continuous in the completion, and H_K has highest shift sD>0.

Subtract constant multiples of zeta powers at every unforced kernel row
of P above N=bD-sD. There are only finitely many such integer rows. The
residual R satisfies H_K R=(alpha-lambda X partial_X)P because every root
power is an exact formal first integral. Its row at weight bD gives

    s h^(s-1) H_h(R_N)
      =c1 h^(b-1)(alpha h-lambda b Xh_X).

Set U=R_N/(c1 h^(b-s)), taking a missing row as zero. It has weight zero,
poles only on h, and exactly

    s H_h(U)=alpha h-lambda b Xh_X.

Neither the row nor its construction divides by the weight sum zero.
There is no scalar cofactor correction by XY. A formal series is used
only to extract this rational identity, not to produce a polynomial source
coordinate, normalizer operation or automorphism.

## 3. Changed pole orders and the final contradiction

Every irreducible homogeneous factor of h is X, Y or Z-c, c!=0. At its
generic smooth point H_f=gamma E_w, where E_w=X partial_X-Y partial_Y and
gamma is nonzero on the divisor. For X,Y these multiples are respectively
1/Y,1/X; for Z-c it is 1. No assertion at an intersection of factors is
needed.

If h=f^l h1 and U=f^(-m) U1 with m>0, take h1,U1 to be generic units.
Writing the weight of f as d_f, the weights of h1,U1 are D-l*d_f and
m*d_f. The leading bracket coefficient at order l-m-1 is

    l h1 H_f(U1)+m U1 H_f(h1)
      =gamma h1 U1 [l*m*d_f+m*(D-l*d_f)]
      =gamma h1 U1 mD,

which is nonzero. The forcing term alpha h-lambda b Xh_X has order at
least l-1: one derivative lowers a binomial multiplicity at most once,
and X partial_X preserves the multiplicities of axis factors. Since
l-m-1<=l-2, a pole is impossible. This is the changed comparison; the
right-hand side is not assumed to have the larger order l.

There were no poles outside h. UFD regularity now gives U in C[X,Y], and
weight zero makes U a polynomial in Z. Direct differentiation gives
H_h(U)/h=-D U'(Z) and Xh_X/h=u+Z phi'/phi. The exact row becomes

    -sD U'=alpha-lambda b u-lambda b Z phi'/phi.

At a nonzero root c of phi with multiplicity l, the right side has a
simple pole with residue -lambda*b*c*l, which is nonzero. The left is a
polynomial. This contradiction proves the stated exclusion. In particular,
e=1 merely makes the initial source wedge regular of order zero; no step
requires positive ramification defect.

## 4. Complete normalization and the actual non-Keller source open

For G=X+X^2Y, P=G^2, Q=G^3+Y, the variables G,Y are algebraically
independent and C(P,Q)=C(G^2,Q). The extension C(G,Y)=C(G,Q) over this
field has degree two because the independent variable P is not a square
in C(P,Q). The discriminant 1+4GY of w^2+w-GY is not a square in
C(G,Y): the irreducible polynomial 1+4GY has valuation one on its own
prime divisor. Thus the second extension has degree two as well.
The total source field degree over C(P,Q) is exactly four.

Let A=C[G,Y,w]/(w^2+w-GY). The gradient (-Y,-G,2w+1) cannot vanish at a
point of this surface: the only proposed simultaneous-zero point gives
relation value -1/4. A is a smooth domain and therefore normal. It is
finite integral over C[P,Q], generated by G and w with G^2=P and
w^2+w-G(Q-G^3)=0. Its fraction field is C(X,Y), since X=w/Y and
G=X+X^2Y there. Normality, integrality and this fraction field imply A is
the full integral closure, not a chosen intermediate normal surface.

The source morphism sends w to XY and G to X(1+XY). Its image avoids
V(Y,w+1). On D(Y), the inverse is X=w/Y. On D(w+1), the inverse is
X=G/(w+1), and the relation w(w+1)=GY gives XY=w and X+X^2Y=G.
These formulas agree on the overlap and compose with the source map to
the identity. Thus the source is precisely the open
D(Y) union D(w+1)=Spec A minus V(Y,w+1).

The removed locus is the single irreducible line E with Y=0,w=-1,
parameter G. The other line Y=0,w=0 is retained with X=G. Every other
height-one prime has generic point in the source open; none is silently
removed or selected away. At E, Y is a uniformizer and w is a unit, so
v(Y)=1, v(X)=-1. The residue field is C(G). Its target image is the
irreducible cusp Q^2-P^3=0, with parameter (G^2,G^3) and the same generic
field C(G), since G=Q/P. Hence f=1. The identity
Q^2-P^3=Y(2G^3+Y) gives e=1 at the generic point of E.

The global Jacobian is 2G(1+2XY), a nonconstant polynomial. On E its
residue is -2G, a generic unit. It therefore satisfies the balanced
valuation and both-output regularity conditions, while failing exactly
the global constant Jacobian required for the polynomial Euler field.
A generic boundary unit does not repair that missing hypothesis. Its
primitive top h=X(1+Z) has the nonzero root that would contradict the
forced row if the absent Keller hypothesis were supplied.

## 5. Verification and scope

The supplied checker rerun returned PASS, 48 exact behavioral controls,
SymPy 1.14.0. It verifies full-source identities, normalizer branches,
e=1 cusp ramification, row residues, opposite-weight brackets and genuine
polynomial automorphism inverse compositions. These individual certificates
do not replace the universal arguments above.

Independent symbolic pole controls used h=X^2Y(XY-1)^3, D=1. For
U=1/(XY), H_h(U)=(XY-1)^3/Y, exposing both axis poles at their predicted
orders. For U=1/(XY-1), H_h(U)=X^2Y(XY-1), with binomial order one rather
than the forcing row's order at least two. The forcing row with alpha=1,
lambda*b=5 factors as -3X^2Y(XY-1)^2(8XY-3).
The second-chart inverse identities were also checked by exact polynomial
division by the normalizer relation. Rational-expression checks used
expanded numerators, avoiding structural expression equality as an oracle.

Genuine automorphism controls have constant J and balanced numerical
valuations but a polar output. Their target normalization equals the
source; these raw valuations are not affine missing primes. They do not
contradict the quantified theorem. The cusp host is a genuine missing
prime and has e=1, but its full Jacobian fails the decisive source premise.

CONDITIONAL SUFFIX THAT SURVIVES: no missing producer remains within this
exclusion. Unequal mixed values require separate information.

UNNECESSARY DEPENDENCIES: positive-sum scalar cofactor rows, positive-weight
finite-dimensional classification, Chau parameterization, norm budgets,
source-degree minimality, nonconstant residues of either output, a regular
rational-ODE jet estimate, and an external OpenAI theorem are not used.
The same polynomial source, global constant Jacobian, primitive common
factor and both-output regularity remain essential.

NON-CLAIMS: no exclusion of strict unequal mixed values, no bound on
arbitrary output degrees, no polynomial inverse or JC2 completion, no
normalizer operation induced by the formal completion, and no novelty
assessment.

REOPENING CONDITION: a different actual-source producer is needed to
exclude the remaining unequal mixed profiles; this balanced-case identity
alone does not force a global contradiction.

## 6. Separately frozen negative-sum control

The additional control-freeze.json pins three separate files at the same
base. Their individual hashes and concatenated no-index patch SHA256
`d9f9a90aaeeb23e0a4a511a752538b49b9457b69fd721bf1826dd1348d1d54b6`
were independently verified. The script rerun passed its four exact checks.
At weights (1,-2), Z=X^2Y, h=X(Z-1), the rational function
T=XY(1-Z/2)/(Z-1) has an uncanceled binomial pole and exactly H_h(T)=h.
Independent differentiation verified this identity. Here l=m=D=1 and
L=-1, so lL+mD=0. This refutes pole removal from positive Hamiltonian
weight alone at negative weight sum. It is an abstract row control with
no Keller pair, normalization or actual-prime producer. It changes neither
the frozen balanced candidate nor the PASS verdict for its zero-sum case.
