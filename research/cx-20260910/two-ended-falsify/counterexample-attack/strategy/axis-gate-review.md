# Axis-gate applicability review and complete two-term-family exclusion

Independent applicability/count review. The quoted classical theorem was
checked in the primary paper. The critical-point argument and combinatorial
calculations below are supplied here. No historical novelty is claimed.

**Verdict: the axis gate applies, the requested counts are correct, and the
nominal 4,340 residual cases require no new computation.** Every one of the
4,560 cases surviving the axis gate has a direct critical-point witness.
Thus the entire specified two-lower-term family is excluded from producing
a JC2 counterexample.

## Quoted theorem and exact applicability

Janusz Gwozdziewicz's *Injectivity on one line*, arXiv:alg-geom/9305008v1,
Theorem 1.1, applies to polynomial maps of the affine plane over an
algebraically closed field of characteristic zero. Under a nonzero constant
Jacobian, injectivity of the restriction to one affine line implies a
polynomial automorphism. The hypotheses and conclusion were checked in the
[primary full paper](https://arxiv.org/html/alg-geom/9305008v1).

If P restricts to degree one on a line, that coordinate already distinguishes
all points of the line. If P is constant on the line, choose affine source
coordinates with the line y=0. There P_x=0, so the Jacobian equation becomes
-P_y(x,0)Q_x(x,0)=c. Both factors are one-variable polynomials whose product
is a nonzero constant. Hence Q_x(x,0) is a nonzero constant, and Q restricted
to the line is affine and injective. The classical theorem therefore applies
whenever one component has degree at most one on either axis.

This conclusion is **no counterexample**, not **no polynomial mate**.
For example P=x+y^2,Q=y passes this gate and is an automorphism with a
perfectly valid Keller mate. An implementation must preserve that distinction.

## Exact domain and counts

The declared cluster domain is

    P=x+x^32 y^40+c x^r y^s+d x^u y^v,

with two distinct lower support points in [0,31] x [0,39], excluding
(0,0),(1,0), and c,d independently in {-1,1}. Support pairs are unordered;
the coefficient choices are assigned after fixing their canonical order.
There are 1,278 eligible support points, hence

    4 binom(1278,2)=3,264,012 cases.

To escape the axis gate, P(x,0) and P(0,y) must each have degree at least
two. With only two free terms, this requires exactly one pure-x term
(r,0), 2<=r<=31, and exactly one pure-y term (0,s), 2<=s<=39. Therefore

    axis survivors =30*38*4=4,560,
    axis-gated cases =3,259,452.

The completed local window [0,6] x [0,12] has 89 eligible support points,
and 4 binom(89,2)=15,664 cases. Of these, exactly 5*11*4=220 escape the
axis gate. Parsing the actual compressed certificate file independently
confirmed 220 such records, all with status excluded. The existing independent
verification report records PASS for all 15,664 certificates.

Consequently the preliminary union calculation is

    3,259,452 +220=3,259,672 covered,
    3,264,012 -3,259,672=4,340 nominal residual cases.

The 15,444 remaining local records already lie inside the axis-gated set
and must not be counted twice. Also, the finite certificates concern mates
in the declared [0,48] x [0,60] rectangle; their scope must not silently
be upgraded to all polynomial mate degrees.

## The nominal residual is entirely eliminated by an exact critical point

Every axis survivor has the form

    P=x+x^32 y^40+c x^r+d y^s,
    r>=2, s>=2, c,d in {-1,1}.

Choose a root xi in C of

    1+c r xi^(r-1)=0.

Such a root exists since r-1>=1, and it is nonzero. At (xi,0), direct
differentiation gives

    P_x=1+c r xi^(r-1)=0,
    P_y=40 xi^32 0^39+d s 0^(s-1)=0.

Thus P has a critical point. For every polynomial Q of every degree,
[P,Q](xi,0)=0; it cannot be a nonzero constant. This excludes all 4,560
axis survivors with no degree bound on Q and arbitrary nonzero c,d, not
only the enumerated signs.

Combining the two arguments leaves **zero unexcluded counterexample cases
in this declared family**. It would be wasteful to submit the nominal 4,340
residual cases after adopting this reviewed gate. Existing finite evidence
should be retained as historical, bounded verification rather than erased
or relabeled as the classical theorem.

This does not exclude larger support families, additional freely varying
coefficients, or first components outside the declared ansatz. It does not
solve JC2. The two conclusions within this family remain distinct:
axis gate implies any Keller completion is an automorphism; the surviving
pure-axis pairs have no Keller completion at all.
