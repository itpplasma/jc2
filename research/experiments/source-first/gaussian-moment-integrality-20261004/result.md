# Positive moments and the actual finite normalization

2026-10-04. Author result; mathematical acceptance unchanged. Read base:
`6f154b66737ba13be80ae573367fdab66d1a9f23`. Independent review is recorded
separately. No claim of historical priority or solution of JC2.

For an actual polynomial Keller pair, positive integration retains information
that branchwise residue cancellation can erase. It gives an exact test for
membership in the finite normalization, with a threshold sharpened by the
whole source's constant units. It also exposes why finite Gaussian mass and
an automatically finite positive carrier do not produce an inverse.

## Actual source and positive moments

Fix precisely `S=C[x,y]`, `P,Q in S`, and
`P_x Q_y-P_y Q_x=kappa != 0`. Write `F=(P,Q)`,
`R=C[P,Q]`, `K=Frac(R)`, `L=Frac(S)`, `mu=[L:K]`, and let `A` be the
integral closure of `R` in `L`. The actual Zariski-main factorization is

    X=Spec(S) open in Y=Spec(A) --pi, finite--> Spec(R).

Thus `A subset S`. Use Euclidean Lebesgue measure on the original `C^2`.
For `f in S`, real `q>0`, and real `lambda>0`, define

    I_(q,lambda)(f) = integral_C^2 |f|^(2q)
                     exp(-lambda*(|P|^2+|Q|^2)) dV.

The value may be infinite. This is an absolute positive integral, rather
than the algebraic Gaussian-moments conjecture about vanishing moments.

**Theorem 1.** If `mu>=2`, then, for every `f in S`, every `lambda>0`,
and every real `q>=mu-1`,

    f in A  <=>  I_(q,lambda)(f) < infinity.               (1)

Moreover the Gaussian mass is always

    integral exp(-lambda*(|P|^2+|Q|^2)) dV
       = mu*pi^2/(|kappa|^2*lambda^2).                    (2)

These statements do not assert finiteness of the moments of `x` or `y`.
For `mu=1` the existing birational Keller consumer already gives `S=R`;
no moment with exponent zero is used as an integrality test.

### Proof of the mass and the integral direction

The real Jacobian of `F` is `|kappa|^2`. Over a nonempty Zariski-open
target set the map is finite etale with exactly `mu` points in each fiber.
The complementary algebraic set has real measure zero. Its inverse image
also has measure zero, by local invertibility. The change-of-variables
formula, applied on countably many injective local charts, therefore gives

    integral_X H(F) dV = mu/|kappa|^2 integral_C^2 H dV    (3)

for any nonnegative measurable `H`, including infinite integrals.
The ordinary complex Gaussian integral proves (2).

If `f in A`, a monic equation for `f` has coefficients in `R`. The
elementary root bound gives constants `C,D` such that on the entire source

    |f(z)| <= C*(1+|F(z)|)^D.

Insert this bound into (3). Gaussian decay dominates every polynomial,
so every positive moment of `f` is finite, for every `lambda>0`.

### The retained-sheet consequence of the whole plane

For each irreducible nonconstant target polynomial `h`, algebraic
independence makes `h(P,Q)` nonconstant. It is not a unit of `S`, so
its zero locus has a source curve. Quasifiniteness prevents any component
from mapping to a point. Thus at least one retained divisor lies above
the target divisor `D=V(h)`, and it has ramification index one.

At the generic point of `D`, the finite normalization satisfies

    mu = sum_(E above D) e_E*f_E.

Here `e_E` is the normal ramification index and `f_E` the residue degree.
At least one summand is retained, of degree at least one. Consequently
every missing prime above every target curve has

    e_E <= mu-1.                                        (4)

This is the precise use of the actual source's constant units. It uses
the same pair `P,Q` as the positive integral. It includes index-one
omissions and makes no identification of residue degree with branch count.

### The local positive obstruction

Suppose `f not in A`. Normality gives a height-one prime `E` of `A`
with `v_E(f)=-a<0`, where `a` is a positive integer. Since `f in S`,
this prime is missing from the original source. Its image is a target
divisor, because `pi` is finite.

Choose a general smooth point of `E`, avoiding other missing divisors,
singularities, and exceptional residue-map points. On a small analytic
chart choose coordinates `(t,z)` and target coordinates `(u,v)` so that

    E={t=0},  pi(t,z)=(t^e,z),  f=t^(-a)*unit, e=e_E.

The source occupies the punctured chart `t!=0`. Analytic units and changes
of target coordinates only introduce bounded positive factors. Since
`dP wedge dQ=kappa dx wedge dy`, its source-volume density is comparable to

    |t|^(2(e-1)) dV_(t,z).

The target remains bounded here, so its Gaussian factor is bounded above
and below by positive constants. The transverse moment integral is
comparable to

    integral_0^epsilon r^(2e-2qa-1) dr.                 (5)

It is finite exactly when `qa<e`; equality gives logarithmic divergence.
By (4), `q>=mu-1` implies `qa>=e`, so the local contribution already
diverges. There is no cancellation in (5). This proves (1).

The argument needs only generic divisor charts for necessity and the
monic root bound for sufficiency. It makes no claim that generic charts
alone characterize every smaller moment at singular closed points.

## The finite positive carrier and the trace dual

Define the bounded-target local carrier

    M = {f in S : integral_(F^-1(C)) |f|^2 dV < infinity
                  for every compact target subset C}.

**Theorem 2.** This is a finite `R`-module, and

    A subset M subset A^vee,
    A^vee={b in L : Tr_(L/K)(b*A) subset R}.             (6)

No algebra structure or stability under the lifted coordinate derivations
is asserted. Equality `M=A^vee` is not asserted for singular `Y`.

**Proof.** Addition and multiplication by a target polynomial preserve
local square integrability. The monic bound and (3) give `A subset M`.
For `f in M` and `a in A`, the monic bound makes `a` bounded over each
compact target set. Thus `fa` is locally square integrable over its
inverse image. On the generic `mu`-sheet locus, Cauchy-Schwarz gives

    |Tr(fa)(w)|^2 <= mu*sum_(F(z)=w) |f(z)*a(z)|^2.

The area formula makes the rational target function `Tr(fa)` locally
square integrable everywhere. A rational function with a divisorial pole
cannot be locally square integrable: its transverse integral contains
`integral r^(1-2m) dr`, with integer `m>=1`. Hence normality puts
`Tr(fa) in R`. This proves `M subset A^vee`. The trace dual is finite over
the Noetherian `R`, so `M` is finite. The argument retains every singular
target point. Locally, (5) also recovers the codifferent bound
`v_E(f)>=1-e_E`, including index-one omissions.

**Power consequence, independently reconstructed by the reviewer.** The
largest `C`-subalgebra of `S` contained in `M` is exactly `A`:

    A = {f in S : f^k in M for every integer k>=1}.

Indeed a missing pole of order `a>0` makes `f^k` fail the local integral
as soon as `ka>=e`. Conversely every power of an integral element lies
in `A subset M`. For `mu>=2`, testing `f^(mu-1) in M` already suffices,
by (4). Extracting an algebra from this positive carrier recovers `A`;
it does not establish that the original coordinates belong to it.

This joins positivity to an existing canonical lattice; it does not
create a regular action on that lattice. In particular an integration
by parts argument still needs its domains and boundary terms justified.

## Controls and the attempted closure

**Arbitrarily high degree automorphisms.** For any integers `m,k>=2`, take
`a=x+y^m`, `P=a`, `Q=y+a^k`. Their inverse is
`y=s-r^k`, `x=r-(s-r^k)^m`. Reversing these substitutions proves all
four compositions. Here `mu=1`, `A=S=R`, and every source polynomial has
every Gaussian moment finite. Polynomial degree is never substituted
for field degree.

**Full-J Laurent control.** Translate the existing control's first output
and use `P=x^(-n)`, `Q=-x^(n+1)*y/n` on
`C[x,x^(-1),y]`, for any integer `n>=2`. Its Jacobian is one. Put
`t=1/x`, `v=Q`. Then

    A=C[t,v],  F=(t^n,v),  mu=n,
    x=t^(-1),  y=-n*v*t^(n+1),
    dV_source=n^2*|t|^(2n-2) dV_(t,v).

For integers `j>=0` and `lambda=1`, direct radial integration gives

    I_1(x^j)=n*pi^2*Gamma(1-j/n) for j<n;
    I_1(x^j)=infinity for j>=n.                         (7)

Its entire local square-integrable polynomial carrier is
`M=t^(1-n)*C[t,v]=A^vee`. In particular `f=t^(1-n)` lies in `M`, but

    f^2 not in M,
    D_P(f)=(1-n)/n * t^(1-2n) not in M.                 (8)

For every fixed `N`, choosing `n>N` makes every restriction of a source
polynomial in `C[x,y]` of total degree at most `N` square integrable.
The worst pole order of a monomial of that degree is `N`; at infinity
the Gaussian in `t^n` and `v` controls every remaining polynomial factor.
Thus no fixed finite set of these positive moments repairs polynomial
extension at this weakened source scope.

Crucially, `P=0` has no retained source sheet in this control. It drops
whole-plane polynomiality of `P` and the constant-unit source condition;
its missing index is `e=n=mu`. It therefore does not refute (4) or (1).

**Actual higher-dimensional Keller control.** The repository's original
three-variable map `(a,b,c)` has determinant `-2`, degree three, and the
three stated colliding source points. These exact identities were
recomputed in `verify.py`. Therefore the polynomial potential
`phi=|a|^2+|b|^2+|c|^2` is strictly plurisubharmonic, its complex Hessian
has determinant four, and its Gaussian mass is `3*pi^3/4` at `lambda=1`.
It is nevertheless noninjective. This defeats a dimension-independent
closure from finite positive mass, constant Monge-Ampere density, and a
whole polynomial source. It is not a plane Keller counterexample.

The whole-plane host surfaces and the finite-free cone family have no
new integral computed here. The former lack the same finite polynomial
pair; the latter have retained ramification and nonconstant Jacobian.
Their volume forms cannot be inserted into (3) as if they were `F`.

**First unsupported bridge.** The proposed closure was that finiteness
of mass and a polynomial frame make the finite positive carrier stable
under source multiplication or target differentiation. Equations (7)-(8)
refute those implications on the exact Laurent source. The actual
polynomial plane does not yet supply a different domain or tail bound.
In particular `I_(mu-1,lambda)(x)` and `I_(mu-1,lambda)(y)` are not proved
finite. Assuming their finiteness would be an inverse-strength premise.

If they were finite, (1) would put `x,y in A`, hence `S=A` and make `F`
finite etale. Triviality of a connected finite etale cover of `C^2` gives
`mu=1` and `S=R`. Writing `x=g1(P,Q)`, `y=g2(P,Q)` gives the two source
compositions; algebraic independence then gives
`P(g1(r,s),g2(r,s))=r` and `Q(g1(r,s),g2(r,s))=s` separately. This is
only a conditional suffix, not a constructed inverse.

## Archaeology and provenance

The selective search covered the configured live idea reservoir (1,480
documents at the read base), proof-graph claims and reviews, old queues,
and relevant result/proof packets, with selective historical retrieval at
archive commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.
Direct repository searches included
Gaussian integrals, weighted Bergman spaces, moment integrability,
collision correspondences, commuting derivations, and canonical duality.
No matching positive-integrability bridge was found. Global novelty is
unassessed; elementary change of variables and tame trace duality are
standard facts, not claimed discoveries.

The archived `research/general-pq-carry-20260911/rank-one-gaussian-defect-bound.md`
was read through line 118. It treats formal Gaussian derivative series
and a fiber-cohomology lower bound, rather than positive absolute moments.
The archived `docs/history/PLAN-before-coefficient-transfer-20260910.md`,
line 205, already records an operator-domain repair blocked by boundary
flux. Its complete external packet was not read. The general domain
warning is therefore inherited; the individual-element moment test and
the positive trace-carrier comparison are the new repository bridge.

The strongest relevant earlier pieces, and their first lost information:

- `research/jobs/B0/sol-global-pencil-20261002/sol-whole-family-bridge.md`:
  every target curve has a retained source divisor; ambient contractions
  need not avoid that divisor. This supplies the extra summand in (4).
- `docs/finite-boundary-carrier.md`, Sections 1-2: the complete codifferent
  counts ramified poles but needs a separate carrier for index-one
  omissions. Positivity detects a pole at index one immediately.
- `research/autonomous-20260922/a1-source-canonical/proof.md`:
  a nonzero target-linear functional on all of `S` forces finiteness.
  The positive carrier here is finite, but is only a submodule of `S`.
- `research/autonomous-20260922/de-rham-feec-max/proof.md`:
  linear contractions do not supply multiplication-compatible descent.
- `research/autonomous-20260922/variational-hamilton-jacobi-max/proof.md`:
  exact polynomial action does not supply compactness of inverse sheets.
- `research/autonomous-20260922/collision-boundary-max/checkpoint.md`:
  sparse secant boundary does not bound the finite collision relation.
- `research/jobs/B0/sol-global-dmodule-20261002/sol-weyl-20261002-synthesis.md`:
  finite adjoint extraction from the whole operator defect is impossible;
  a finite positive submodule is not that forbidden quotient or subspace.
- `research/jobs/B0/failure-synthesis-20261003/result.md`: Laurent, host,
  and finite-map controls lose different hypotheses and remain separate.

The Laurent input is the control recorded in
`B0_WEIGHTED_EULER_GLOBALIZATION_NOGO`; its Gaussian integrals are derived
here. The higher-dimensional formulas are in `docs/control-normalization.md`.
Its cited primary source is Gao, arXiv:2608.00222v1, Section 3.4 and
Appendix A.1. The local PDF's first two pages were read for provenance;
the polynomial determinant and collisions used here are independent
exact calculations. A web check of the primary abstract of
[arXiv:1506.05192](https://arxiv.org/abs/1506.05192) was limited to its
abstract; none of its results is imported or used to assess novelty.

No strategy, queue, proof graph, or acceptance status is modified.
The remaining mathematical need is a genuinely plane-specific source
estimate or algebraic mechanism, rather than another statement assuming
the critical moments. The result of this attempt is the integrality
bridge and the explicit failure of its automatic positive-carrier closure.
