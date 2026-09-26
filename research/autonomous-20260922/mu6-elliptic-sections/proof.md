# A sharp polynomial-section bound and the one-node C2 exclusion

22 September 2026. AUTHOR-PROOF; independent review pending. The Keller
application is conditional on the frozen one-node target-descent theorem
in ../mu6-nodal-descent/proof.md. No authoritative status change.

## Theorem

For A,B in C with A nonzero, every polynomial solution x(t),y(t) of

    y(t)^2 = x(t)^3 + A x(t) + B + t^2                 (1)

has deg(x)<=6. More precisely, a nonconstant x has degree 2 or 6. If
X^3+AX+B has a repeated root, only degree 2 is possible.

Consequently an actual degree-six Keller source in the reviewed immersed,
nodal profile ((2,1),(1,1)), with exactly two smooth transverse mutual
intersections and with C2 having exactly one node, is impossible, regardless
of the number of ordinary nodes on C1. This does not cover C2 with multiple
nodes, nonnodal finite singularities, or profiles outside that source scope.

The polynomial-section bound is independent of Keller geometry and is sharp.
The known degree-(6,9) four-node control attains it; the separate source
bitangent argument excludes that endpoint in the Keller application.

## Imported facts and exact source scope

M. Schütt and T. Shioda, *Elliptic Surfaces*,
[arXiv:0907.0298v3](https://arxiv.org/pdf/0907.0298v3): §4.5, Table 1,
printed p14; Theorem 6.3, p23 and Corollary 6.13, p29; §§8.4 and 8.8,
pp39 and 41. Read the stated coefficient-valuation rules, the
section/Néron–Severi quotient statement, the Shioda–Tate formula, and the
rational-surface Picard calculation. These give, in characteristic zero:

- local minimal Weierstrass valuations determine the fibre types used below;
- rank E(C(t)) = rho(S)-2-sum_v(number of fibre components minus one);
- a rational relatively minimal elliptic surface with section has rho=10.

This is a statement-level import of standard elliptic-surface results from
the authors' account, including Shioda's section-lattice theorem; not a new
proof of their foundations. All applicability checks are below. No theorem
on integral-point finiteness or on everywhere-integral sections is used.

For the final node count use García Barroso–Płoski,
[arXiv:1208.0913v1](https://arxiv.org/pdf/1208.0913v1), Theorem 6.4 and
the proof of Corollary 6.5, printed pp22–23, read for the preceding descent
theorem. The explicit positive remainder in that proof is used here.

Project inputs are the frozen ../mu6-nodal-descent/proof.md and the exact
RED-mu6-profile source/review identified there. In particular the source
consumer is the independently reviewed profile-specific Lemma T, including
its tangent-node repair. This proof supplies a new polynomial-section
bound, not a new passport enumeration.

## 1. Global rank and all exceptional constants

Let E/C(t) be (1). It is elliptic because

    Delta(t) = -16(4A^3+27(B+t^2)^2)

is a nonzero degree-four polynomial. Its surface is rational: setting
U=y-t and V=y+t gives UV=x^3+Ax+B, whose function field is C(x,U).
Take its smooth relatively minimal elliptic model S with the section O.
It is rational, hence rho(S)=10.

The affine Weierstrass equation is minimal at every finite t because A is
a nonzero constant. At infinity put s=1/t and use x_s=s^2x, y_s=s^3y:

    y_s^2 = x_s^3 + A s^4 x_s + s^4 + B s^6.

Here v(a4)=4, v(a6)=4, v(Delta)=8. It is minimal (a6 has valuation below
6) and Table 1 gives type IV*, with seven components and root rank six.

If 4A^3+27B^2 is nonzero, Delta has four distinct finite roots, all I1.
Indeed the two distinct values of t^2 are nonzero. Shioda–Tate gives
rank E(C(t))=10-2-6=2.

If 4A^3+27B^2=0, A and B are both nonzero. Delta is a nonzero constant
times t^2(t^2+2B). At t=0 it gives I2 (A remains a unit), and at the two
other roots it gives I1. Thus rank E(C(t))=10-2-6-1=1. Equivalently,
X^3+AX+B has one double and one simple root; a triple root is impossible
because A is nonzero. This exhausts B, including all degenerations allowed
by the target application.

## 2. Two explicit local logarithm coefficients

For each root a of X^3+AX+B let P_a=(a,t) in E(C(t)). For distinct roots
a,b put D_ab=P_a-P_b and d=a-b. The ordinary elliptic addition formulas
give the exact coordinates

    x(D_ab) = 4t^2/d^2 - (a+b),
    y(D_ab) = -8t^3/d^3 + 3(a+b)t/d.                 (2)

For local analysis only, make the cubic field extension t=w^-3 and set
X=w^2x, Y=w^3y. This yields the smooth integral model over C[[w]]

    Y^2 = X^3 + A w^4 X + 1+B w^6.                 (3)

Its special fibre Y^2=X^3+1 is nonsingular. Every P_a specializes to
(0,1), so every D_ab lies in the formal group at O. This local extension
is an analysis of sections of E; it is not a replacement Keller source.

Let z=-X/Y be the formal parameter at O and ell the formal group logarithm
normalized to linear term z. Integration of the invariant differential
dX/(2Y) gives

    ell(z) = z + (2 A w^4/5) z^5
                 + (3(1+B w^6)/7) z^7 + higher terms.

Only the fact that all corrections have w-order at least 14 when z has
order two is needed. It also follows directly by solving
X=z^-2-a4 z^2-a6 z^4+... and expanding dX/(2Y).

From the exact formula (2),

    z(D_ab) = (a-b)w^2/2 + (a+b)(a-b)^3 w^8/16
                 + O(w^14).

Distinct roots of the cubic satisfy A=-(a^2+ab+b^2), B=ab(a+b). Hence
(a+b)(a-b)^2=-A(a+b)-3B, and

    ell(D_ab) = (a-b)w^2/2
      - (a-b)[A(a+b)+3B]w^8/16 + O(w^14).           (4)

This can alternatively be obtained by integrating dX/(2Y) from bw^2 to
aw^2 on (3); the two derivations have independent algebraic forms.

Suppose the roots a,b,c are distinct. The determinant of the coefficients
of w^2,w^8 for D_ac,D_bc is

    A(a-b)(a-c)(b-c)/32 != 0.                      (5)

Thus every nonzero complex constant linear combination of their logarithms
has order exactly 2 or 8. In particular D_ac,D_bc are Q-linearly independent
modulo torsion: a torsion combination lies in the formal group, where the
characteristic-zero logarithm is injective, and (5) makes that impossible.
By the global rank-two calculation they span E(C(t)) tensor Q.

In the double-root case there are two distinct roots a,b. Equation (4)
has nonzero w^2 coefficient, so D_ab has infinite order. It spans the
rank-one group tensor Q, and every nonzero constant multiple of its
logarithm has order two.

## 3. Clearing denominators, torsion, and the degree bound

Let R=(x(t),y(t)) be a polynomial solution with nonconstant x and m=deg x.
Comparison in (1) shows m is even, m>=2, and deg y=3m/2. Under (3),

    ord_w X = 2-3m,   ord_w Y = 3-9m/2,
    ord_w z(R) = 3m/2-1 > 0.                       (6)

Thus R specializes to O on the smooth model and is a nonzero point in its
formal group. Its logarithm has precisely the order in (6).

Use the rational spanning statements in §2 and clear denominators. In the
rank-two case there are integers M>0,k,l such that

    M R = k D_ac + l D_bc + T,

where T is torsion. All terms except T specialize to O, so T does too.
The formal group in characteristic zero has no nonzero torsion: its
logarithm has leading coefficient one and converts [N] into multiplication
by the nonzero integer N. Therefore T=O. The integers k,l cannot both
vanish, for then R would be torsion in that formal group.

Taking logarithms and using (5),

    3m/2-1 is either 2 or 8,

so m is 2 or 6. In the rank-one case the same argument with D_ab gives
3m/2-1=2, so m=2. A constant x is already covered by the stated bound.
This proves the theorem for all A nonzero and all B.

The proof bounds actual polynomial degrees uniformly over the constants.
It neither infers a bound from finite rank alone nor confuses polynomial
sections with sections disjoint from O on the complete elliptic surface.

## 4. From the original two-component divisor to equation (1)

Assume the actual reviewed profile and exactly one node on C2. Apply the
preceding one-node ambient-descent theorem to C2, visibly conditional here
on its independent acceptance. It puts C2 in degrees (2,3). Completing the
square in its normalization parameter, removing the even part of its
second coordinate by a triangular target shear, and scaling that coordinate
put its equation into

    c2(X,Y)=Y^2-X(X-r)^2=0,   r != 0.

Indeed its normalization is X=s^2,Y=s(s^2-r); the nonzero r expresses an
ordinary node rather than a cusp. All changes are polynomial target
automorphisms. The original plane source, field degree, profile, complete
nonproper divisor, nodes, and transverse intersections transport exactly
as in the preceding descent theorem.

Write the normalization of C1 as (p(z),q(z)) in this target. The two smooth
transverse mutual intersections imply

    q(z)^2-p(z)(p(z)-r)^2 = alpha z^2+beta z+gamma,

with alpha nonzero and squarefree right side. Set
t=sqrt(alpha)(z+beta/(2alpha)) and b=beta^2/(4alpha)-gamma. This is only
an affine reparametrization of the normalization, and the right side
becomes t^2-b, with b nonzero. It does not rescale the target equation.
Now translate the actual target coordinate X by 2r/3, writing
x=p-2r/3 and y=q. The equation is exactly (1), with

    A=-r^2/3 != 0,   B=2r^3/27-b.

The bound therefore gives deg p<=6. The reviewed Lemma T applied to this
same transformed Keller pair gives deg p>=6+g. Thus deg p=6, g=0, and
deg q=9. A constant or degree-two p would already contradict Lemma T.

## 5. The endpoint has at least three nodes and is source-excluded

For completeness this node count uses the strict remainder in the primary
Abhyankar–Moh estimate, not the source's unverified semigroup recollection.
A birational degree-(6,9) polynomial parametrization has projective degree
n=9 and a single infinity branch of multiplicity n'=3. In the notation of
Corollary 6.5, b0=9,b1=3,e1=3, so at least one further generator is needed
to reach gcd one. In the proof there is consequently a nonempty positive
remainder beyond its first displayed term:

    c = (n-1)^2 - (n1-1)(n-b1)
          - sum_{k>=2}(nk-1)(n^2/e_{k-1}-bk) < 52.

Each summand is positive by Theorem 6.4, and nk>1. The conductor c of a
plane branch is even. The genus formula, with N ordinary affine nodes,
gives c=56-2N. Hence N>=3.

At each node of C1 the two distinct normalization parameters have equal
c2-value, hence equal t^2. They are therefore a nonzero opposite pair.
Different nodes give different squared parameters u1,...,uN. The odd
polynomial p(t)-p(-t) is divisible by

    t product_i(t^2-ui),

of degree 2N+1>=7. Since deg p=6, it vanishes identically. Thus p(t)=P(t^2)
for a cubic polynomial P. This also recovers the relevant reviewed G1
conclusion directly, without importing any additional semigroup theorem.

Choose a root u0 of P'. If u0 is nonzero, the vertical line X=P(u0) is
tangent at both parameter points +/-sqrt(u0), or has still higher contact
if the critical root is multiple. These cannot be the two branches of an
ordinary node: both would then be vertical, contradicting transversality
of that node. Thus they are two distinct smooth points of C1. If u0=0,
the contact at t=0 is at least four. Immersion excludes simultaneous
vanishing of both coordinate derivatives in either case.

The reviewed profile-specific Lemma T(c) therefore requires projection
degree at least 7+g in this direction, contradicting degree six. The
consumer is applied afresh after the target automorphisms; no old pencil
genus or pole partition is silently preserved across nonlinear changes.

## Controls and provenance

The independent exact algebra check used Python/SymPy from the pre-existing
/Users/ert/proj/proof-dependencies/audit-venv/bin/python. It verified (2)
by direct substitution into the cubic, then recovered the two coefficients
in (4) from the rational local parameter z, independently of integration.
It also checked the following two polynomial identities:

- Sharp hostile control: p=t^6-2t^2, q=2t^9-6t^5+3t satisfy
  q^2=4p^3-4p+t^2. Constant target rescaling gives (1). This is the
  existing four-node target control, whose degree six must remain allowed
  by the section bound. Its exclusion uses §5's extra Keller consumer.
- Double-root positive control: x=4t^2/9+1,
  y=-8t^3/27-t satisfy y^2=x^3-3x+2+t^2, attaining the degree-two bound
  when the cubic is (x-1)^2(x+2).

The final run printed PASS for exact addition/curve identity and the
independent local expansion, PASS for the sharp degree-six control, and
PASS for the repeated-root degree-two control. The identities above are
fully specified and require no numerical tolerance.

The decisive universal evidence is the proof, not these controls. Fresh
independent review should reconstruct the global fibre/rank calculation,
the two local coefficients and determinant, the torsion-clearing step, the
normalization scalings, and the final same-source bitangent application.
No general claim about other node counts on C2, other profiles, all
rational Keller polynomials, or unrestricted JC2 follows here.
