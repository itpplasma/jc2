# Secant boundary sparsity still permits every source line to collide

22 September 2026. Worker `collision_boundary_max`, Astra Max after the
Low checkpoint. Status: **AUTHOR-PROOF / OPEN**. No independent review or
authoritative promotion is claimed. Frozen base:
`dd6f65e5a781ef523952dc18635db448064e4171`.

For the controller choosing the next collision argument: the first global
boundary constraint obtained from both polynomial plane outputs reduces to
a classical leading-form restriction. Its geometric consequence, finiteness
of the secant map away from a few directions and a possible section, does
not produce an injective source line. The reviewed sheared surface control
already has a finite, surjective secant map over every nonzero finite slope.
The precise geometric inference is therefore refuted below. The unrestricted
plane-target implication remains open.

## Packet and scope

Let `F=(P,Q):A2 -> A2` satisfy `Jac(P,Q)=kappa!=0`. The original carrier is
the full polynomial source. The intended implication is that the secants of
its distinct collisions omit one affine source line. That supplies the
existing source-line inverse consumer. The extra input beyond the sheared
control is the simultaneous polynomial pair with constant bracket.

The first checkpoint was the complete boundary of the secant projection,
including pairs with one or both endpoints escaping. The calculation below
retains both outputs. It supplies a boundary containment, rather than the
inequality needed to force an omitted line. A countercontrol then tests that
containment at its actual geometric scope.

The cached dependencies are the Low checkpoint, the polynomial-coboundary
proof and scoped review, the sheared-coboundary-secants proof and scoped
review, and `docs/control-normalization.md`. They were unchanged between
`c0543bc10febd93180a422ae7bdc968cfc4346c0` and the frozen base above.

## The actual compactified secant projection

For a nonvertical line `y=mx+b`, write its endpoints as `(t,mt+b)` and
`(t',mt'+b)`. The two divided differences of P and Q define a closed
surface E in the four affine variables `(t,t',m,b)`. There is no point
with `t=t'`: the divided differences there are the two components of
`DF(t,mt+b)(1,m)`, which cannot both vanish. Thus E is the actual distinct
collision relation on this line chart, with no discarded diagonal fibre.

Take its closure in

    P1_t x P1_t' x A2_(m,b).

Projection of this closure to the parameter plane is proper. Its boundary
image records the nonproper values of the actual secant map. A finite pair
cannot acquire a diagonal limit, by local injectivity of F. Hence every
boundary branch has at least one endpoint at infinity. This compactification
does not discard branches whose common target value tends to infinity.

Every secant fibre is finite. More generally, an immersive polynomial map
from A1 to any affine variety is birational onto its image. Indeed it is
finite onto that image: one nonconstant coordinate already makes C[t]
finite over a subring of the image ring. Its image normalization is A1,
since its projective completion is dominated by P1 and its omitted points
have preimage contained in the single point at infinity. The induced map
of normalizations is a polynomial h(t). Immersion makes h' nowhere zero,
so h has degree one. Distinct collisions can consequently occur only over
the finitely many singular points of the image curve. This argument also
applies to the sheared surface control.

## Expansion using both plane outputs

Put `d=deg P>=2`; a linear first coordinate already gives inversion.
Choose linear source coordinates with `P_d(0,1)!=0`, and set

    a(m)=P_d(1,m),       c(m)=P_(d-1)(1,m),
    A(m)=a(m)^(-1/d).

Work locally in the direction variable away from `a=0`, choosing one
branch of A. The equation

    P(T,mT+b)=s^d

has a convergent Laurent inverse at infinity

    T=A s+B+O(s^-1),
    B=-(b a'+c)/(d a).

Write

    Q(T,mT+b)=sum_k q_k(m,b) s^k.

Changing variables in the exact Jacobian identity gives

    Q_b = (kappa/d) T_s s^(1-d),
    Q_m = T Q_b.                                      (1)

Both derivatives in (1) hold with s fixed. In particular,

    q_k is constant for every k>2-d,
    partial_b q_(2-d)=0,
    partial_m q_(2-d)=(kappa/d) A^2,
    q_(1-d)=(kappa/d) A b+D(m),
    D'=-(kappa/d^2) A c/a.                             (2)

There are only finitely many coefficients above `2-d`. Their constancy
includes negative exponents when `d>3`; it follows from both derivatives,
not only from variation of the intercept.

Each `q_k` belongs to `a^(-k/d) C(m,b)`. This follows by first inverting
`P(T,mT+b)/a=w^d` as `T=w+...` over C(m,b), then substituting `w=A s`.
Consequently the functions

    R=q_(2-d)/A^2,       b0=-d D/(kappa A)

are rational in m. Equations (2) become

    d a R'-2 a'R = kappa a,                           (3)
    d a b0'-a'b0 = c.                                 (4)

Equation (3) forces R to be a polynomial of degree at most two. A pole of
order r>0 at a root of a of multiplicity n>=0 would give a nonzero leading
coefficient proportional to `-dr-2n`, at order `n-r-1`; the right side has
order n. Thus there are no finite poles. Since `deg a=d`, a polynomial R
of degree r>2 would give a nonzero term of degree `d+r-1`, with coefficient
proportional to `d(r-2)`, also impossible.

Every root of a is a root of R. At such a root of multiplicity n, R has
a simple zero and

    (d-2n) R'(m)=kappa.                               (5)

A higher-order zero would make the left side of (3), after division by a,
vanish there. Thus a has at most two distinct roots, and if it has two,
their multiplicities are unequal. This is the classical leading-form
restriction, not a new exclusion. McKay and Wang's 1991 paper proves the
corresponding negative-slope Newton-edge theorem and credits earlier
Abhyankar, Makar-Limanov, and Moh results. I read its Theorem 1 and proof,
especially pp. 35–40, in the author-uploaded
[primary text](https://www.researchgate.net/publication/243064554_A_Note_on_the_Jacobian_Condition_and_Two_Points_at_Infinity).

## All escaping endpoints over an ordinary direction

Consider a boundary branch whose limiting line parameters satisfy
`a(m)R(m)!=0`. If one endpoint escapes, the leading term `a(m)t^d` makes
P have a pole; therefore the other endpoint also escapes. Equality of P
forces the leading ratio of their t-coordinates to be a dth root of unity
zeta. Ratio one is impossible for distinct endpoints, because the Laurent
inverse of P on that branch is unique.

The other endpoint is exactly `T(zeta s,m,b)`. Equality of Q therefore
requires

    sum_k (1-zeta^k) q_k(m,b) s^k=0.                  (6)

If an exponent `k>2-d` has `q_k!=0` and `zeta^k!=1`, its constant
coefficient rules out (6). Otherwise, when `zeta^2!=1`, the coefficient
at `2-d` rules it out because `q_(2-d)=A^2 R!=0`.

Only `zeta=-1` can remain. This requires d even and all odd coefficients
above `2-d` to vanish. Its next potentially nonzero coefficient is

    q_(1-d)=(kappa/d) A (b-b0(m)).

Thus it can escape only over `b=b0(m)`. All assertions hold for varying
line parameters approaching their limit, since the Laurent expansions
converge uniformly in a small neighborhood with `a!=0`.

It follows that, on the nonvertical parameter chart, every nonproper value
lies over a zero of `aR`, or on the rational section `b=b0(m)` in the
stated even case. Because the roots of a are roots of R, the exceptional
finite directions number at most two. If d is odd, or an early odd
coefficient is nonzero, the secant map is finite over every line in the
remaining directions. In the even case it is finite after also deleting
that section. Properness follows from the compactification and the absence
of boundary points; quasi-finiteness was proved above.

Vertical lines require the second line chart. No assertion about a missed
vertical line follows from this computation. Likewise, directions with
`aR=0` remain genuine possible nonproper values; neither finite-target
branches nor infinity-target branches there are removed.

As a calibration, the genuine automorphism

    P=(x+y^2)^2+y,       Q=-(x+y^2),       Jac(P,Q)=1

has `d=4`, `a=m^4`, `c=2m^2` and

    q_-1=1/2,   q_-2=-1/(4m),
    q_-3=(4bm+1)/(16m^2),
    R=-m/4,     b0=-1/(4m).

Direct triangular expansion of the displayed polynomial pair reproduced
these coefficients with exact SymPy arithmetic. The nonzero odd coefficient
`q_-1` excludes the apparent `zeta=-1` branch: the section equation alone
would have falsely predicted collisions for this automorphism. Equations
(3) and (4) also hold directly. This finite calibration does not prove
the general expansion argument.

## The sheared control is finite over a full open set of directions

Use precisely the reviewed sheared map, with its original coordinates:

    k=1+s^2 t,    P=s k(3k-2),
    v=k^2(k-1),   W=t(3k+1)/27,
    X=s+t^2,      Y=t+X^2.

Its target is `P^2 W=v(v+4/27)`. The existing
[proof](../sheared-coboundary-secants/proof.md) and
[scoped review](../sheared-coboundary-secants/review-astra/review.md)
establish local injectivity, the whole-source polynomial primitive, and a
distinct full-output collision on every affine line.

**Additional author lemma.** Its actual secant projection is finite and
surjective over

    {Y=mX+b : m!=0},

which includes every intercept in every nonzero finite direction.

Only properness is new here. Suppose a secant escapes while `(m,b)` tends
to a finite limit with `m!=0`. One endpoint must have `X=z -> infinity`,
because `Y=mX+b` and finite X would also give finite Y. On that endpoint,

    t=-z^2+mz+b,    s=z-t^2,    k~-z^10.

Thus P is nonzero near the boundary and all its full-output partners are
the two residual cubic sheets in the reviewed proof. For a nontrivial
cube root xi, their line-equation values satisfy its uniform expansion

    Y_xi-m X_xi-b
      =m(xi^2-xi)z+b(xi^2-1)+O(z^-5).              (7)

The first coefficient in (7) has a nonzero limit. Hence that endpoint
cannot also lie on the secant line, a contradiction. This covers every
escaping endpoint, including any varying family of line parameters;
the residual formulas are exhaustive once P is nonzero. The compactified
projection has no boundary over `m!=0`, so it is proper there. The
general immersion argument makes its fibres finite, and the previously
reviewed all-line theorem makes it surjective.

One must not infer properness at slope zero by holding m fixed while
taking the limit. In (7), a varying slope of order `z^-1` can cancel the
constant term for a nonzero limiting intercept. Thus the compactified
two-parameter map has more boundary than separate fixed-slope calculations
would detect. The vertical chart also remains present.

The following implication is therefore refuted at all its stated
hypotheses:

    an etale map from the whole polynomial plane to a smooth affine
    surface, with the full collision relation, polynomial source
    primitive, finite secant fibres, and a finite secant map over every
    line in a nonempty open set of directions
      -> an affine source line without a distinct collision.

The control has every antecedent and fails the conclusion. The constant
Jacobian two-output equations impose additional coefficient identities;
this counterexample does not supply or refute those identities. It
specifically defeats a proof that consumes them only through boundary
sparsity or generic-direction finiteness.

## Remaining implication

The complete-intersection presentation and the simultaneous identities
(1) remain genuine plane-target data. No bound on the degree, ramification,
or retained fibres of the finite part of the secant map was obtained from
them. Proving a missing line requires such additional information, or a
different full-source contradiction. Controlling the support of the
nonproper locus alone is insufficient.

The decisive two-dimensional step above is `Q_m=T Q_b`, where varying the
source line changes a two-variable Jacobian by the factor T. A slice of the
three-dimensional repository control does not inherit a constant two-output
Jacobian; the full three-output determinant supplies no replacement for
(1). Therefore neither the classical coefficient restriction nor this
boundary calculation incorrectly asserts inversion of that control.

No universal inverse identities, new excluded source class, target-line
connectedness theorem, or Shpilrain–Yu endomorphism witness resulted.
No further critical-locus elimination is recommended on this evidence.
The meaningful next input would be a theorem about the finite part of
the **actual two-output** secant correspondence that fails on the displayed
surface control. Its production remains OPEN.

No authoritative files, index entries, commits, or pushes were changed.
