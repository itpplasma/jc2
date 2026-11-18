# Generalized-Stafford intake (21 October 2026)

Intake from [Generalized Stafford](https://github.com/itpplasma/generalized-stafford).
These are transfer facts and one proposed falsifier. They exclude no Keller
profile and select no successor route.

## 1. Stafford certificates cannot detect noninvertibility (verified)

Let F=(P,Q) with det JF=1. Put

    D_P = Q_y d_x - Q_x d_y,       D_Q = -P_y d_x + P_x d_y.

Then [D_P,P]=[D_Q,Q]=1 and [D_P,Q]=[D_Q,P]=0, so

    1 = P(-D_P) + D_P P

is an anchored two-term Stafford certificate inside the image algebra
B = C<P,Q,D_P,D_Q>, isomorphic to A_2. It exists for every Keller pair,
including a hypothetical counterexample. More generally the full Stafford
package holds abstractly in B. Any argument that uses only Stafford
identities inside the image is therefore exactly refuted as a surjectivity
producer; the missing information is the inclusion B in A_2.

Likewise the generic vacuum defect M_t = Delta_t^(mu-1) of
[the Keller-lift analysis](keller-lift-and-operator-boundary.md) is
holonomic, hence cyclic for every mu. Cyclicity cannot separate mu=1 from
mu>1; the relevant quantity is multiplicity relative to the marked vacuum.

## 2. Opposite kinds of source selection (verified contrast)

Stafford source selection combines h_lambda = f + lambda g and needs a
generating property that fails for only finitely many lambda: an open,
generic condition, so one scalar meets finitely many constraints.

Boundary elimination at a missing divisor E with equal pole orders needs
alpha_E + lambda beta_E = 0, a single, closed condition whose solution may
lie outside C. Two divisors require alpha_E1/beta_E1 = alpha_E2/beta_E2 in C.
Generic sources preserve every offending pole. Stafford compression thus
transfers only as simultaneous cancellation of prescribed local
obstructions with the marked polynomial source retained, not as
avoidance.

## 3. Candidate tool and first falsifier (hypothesis)

The transferable Stafford ingredient is the fixed-anchor gluing technique
([fixed-anchor gluing](https://github.com/itpplasma/generalized-stafford/blob/main/docs/fixed-anchor-gluing.md)):
corrections are made while the original anchor stays fixed, with exact
colon identities. Any plane theorem built from it must use a genuinely
two-dimensional step, since Keller maps fail to be invertible in dimension
three.

First falsifier: for the surviving mixed-sign boundary configurations,
compute the leading principal parts at all missing divisors and test whether
the constant-Jacobian identity forces compatible cancellation parameters,
realized by one polynomial source transformation. Incompatibility on an
exact configuration parks this transfer; compatibility is a new restriction
candidate needing review.

Outcome (21 Oct): the falsifier was run and returned VACUOUS-OR-IMPRECISE; in a
mixed frame `v(X-F(Y))=v(X)<0` for every polynomial F, so the leading-ratio
test has no cancellation parameter
([pole-ratio test](../research/experiments/source-first/pole-ratio-compatibility-20261021/result.md)).
This transfer is parked.

## 4. Two components of a fibre in Wright's ring

Fix the first output $P$ and seek a rational $T$ with
$P_xT_y-P_yT_x=1$. Corrections by a rational function of $P$ have the
same principal part on every component of $P=c$. For $h=x(x^2y-1)$,
the mate $1/(2x^2)$ has principal part $1/(2h^2)$ on $x=0$ and is
regular on $x^2y=1$. Every rational mate differs from it by a function
of $h$, since $\mathbb C(x,y)=\mathbb C(h)(x)$. The two components of
$h=0$ therefore rule out a polynomial mate for $h$.

Kaliman's target change keeps
both outputs in Wright's ring and allows every affine fibre of $P$ to be
irreducible. If the boundary has nonconstant image, $P$ can also be
chosen nonconstant there. Under these hypotheses any rational solution
gives a polynomial solution in Wright's ring.

The Briançon double cover gives a smooth first output in this ring with
every affine fibre irreducible, even in a six-sheet comparison pair with
the prescribed binomial leading forms and transverse order two. Its
generic-fibre differential has a single double pole on a genus-two curve
and admits no rational primitive.
Thus the proposed gluing test leaves rational existence open even when
there is no pair of affine components to compare.
[Proof and five-sheet calculation](../research/experiments/source-first/series-a-normalizer-20261111/fibre-gluing.md) · [Independent audit](../research/experiments/source-first/series-a-normalizer-20261111/fibre-gluing-review.md)
