# Retained extension preserves the connecting obstruction

21 September 2026. Codex/Astra author packet. **AUTHOR-PROOF; review pending.**
Source pin: `550ac6f129992f4705db18320180806a97db298e`.
Reader: the Route-A controller and an independent mathematical referee.

## 1. Exact question and result

The reviewed weighted-Jacobian packet `WM-75bb5782-astra` has a localized
constant-Jacobian control whose logarithmic correction is unavailable on the
whole source plane. The proposed continuation is to use extension across
every retained divisor to force the first collar coefficient to vanish.

The extension assertion is correct, but its proposed consequence reverses
the connecting sequence. A nonzero closed logarithmic trace with no closed
polynomial lift gives a **nonzero** trace-kernel class. It does not make the
logarithmic coefficient zero. This conclusion uses the actual SF/A0 complex,
without replacing the source or discarding a residue degree.

The new all-index control calculation uses the already reviewed polynomial
family `F=(y,x^(a+1)y+x)`, not a new family. Its polynomial source form

    lambda_a=-x^(a-1)y dx

has total differential trace `-dU/U`. Its differential represents a nonzero
class in the coordinate-free trace-kernel complex, despite extension of
`P,Q,x,y,lambda_a` through every retained height-one prime. The finite
normalization is smooth and the same top form is globally regular there.
All integers `a>=2` are covered by the proof.

This control is **not Keller**. It retains the extension premises but has
an interior critical `C*`. Its rational inverse-Jacobian coefficients have
actual poles on that retained divisor. The polynomial Keller coframe remains
the precise missing datum. No actual SF sector is excluded here.

## 2. The actual connecting sequence

Retain the reviewed SF hypotheses literally:

    R=C[P,Q] subset B=C[x,y], J(P,Q)=kappa in C*,
    K=Frac(R), L=Frac(B), mu=[L:K],
    T=Tr_(L/K)(B), K0=ker(Tr:B->T).

The finite normalization `S` is the actual one, `X=Spec(B)` is its specified
open, and exactly one missing prime `M` lies over the irreducible nonproper
curve `D={d=0}`. Its normal index is `a`, residue degree is the arbitrary
positive integer `f`, and the legal source coordinates have

    t=1/x, y=sum_(j=2)^a c_j t^j+t^(a+1)Z,
    m=min{j:c_j!=0}, 2<=m<=a.

These are scoped hypotheses, not a universal source reduction. The reviewed
A0 theorem identifies `H^1(T)=C[dlog d]`; the polynomial Keller coframe
identifies the exact sequence of complexes

    0 -> Omega(K0) -> Omega(B) -> Omega(T) -> 0.

Since the whole plane has `H^1(Omega(B))=H^2(Omega(B))=0`, its connecting map
is an isomorphism

    delta:H^1(Omega(T)) -> H^2(Omega(K0)).                 (2.1)

The reviewed WM form `beta` is polynomial on the whole original plane and
satisfies

    d beta=b dP wedge dQ,
    b=x^(m-1)-Tr(x^(m-1))/mu,
    Tr(beta)=kappa*f*c_m*dlog d+dG, G in R.              (2.2)

Therefore `delta[Tr(beta)]=[b]`. In particular, nonzero residue in (2.2)
implies `[b]!=0`. This is the reviewed class, not a new annihilation theorem.

More directly, suppose a polynomial source form `eta` had
`Tr(eta)=0` and `d eta=d beta`. Then `beta-eta` would be closed on `A2`,
hence `dH` for a polynomial `H`. Tracing gives `Tr(beta)=d Tr(H)`, which
has zero residue along every target prime. This contradicts (2.2).

The obstruction to a trace-zero primitive is thus the obstruction to a
closed polynomial lift of the logarithmic trace. The long exact sequence
does not turn the absence of either lift into the existence of the other.

## 3. The retained divisor forbids the localized correction

Because `x` is a legal polynomial source coordinate, `H={x=0}` is an actual
retained height-one divisor of `X`. At its generic point `dx/x` has residue
one, so a nonzero multiple cannot extend as a regular one-form there.

This remains true after adding an exact rational differential: an exact
differential has zero normal residue. More generally, a rational closed
one-form regular at every height-one prime of `A2` is polynomial, since its
coefficients in `dx,dy` lie in the intersection of those DVRs. Polynomial
de Rham exactness then makes it `dH`, so its field trace has zero residues.

Consequently there is no globally closed, retained-regular correction whose
trace has the nonzero residue in (2.2). This proves the extension assertion
suggested by WM. It proves nontriviality of the connecting class again; it
does not force `kappa*f*c_m=0`, target descent, or trace regularity.

## 4. A whole-plane control in the differential trace complex

For a generically finite polynomial map, differential trace is defined in
the fraction fields by the separable identification

    Omega_L^p = L tensor_K Omega_K^p.

Trace the coefficient in `L`; this operation commutes with exterior
differentiation. Define complexes

    C^p=Omega_B^p,
    I^p=Tr(C^p) subset Omega_K^p,
    N^p=ker(Tr:C^p->I^p).

They give `0->N^bullet->C^bullet->I^bullet->0`. For every such whole-plane
source, polynomial de Rham exactness gives

    H^1(I^bullet) ~= H^2(N^bullet).                      (4.1)

For a Keller pair these are exactly the complexes of Section 2 in its
polynomial coframe. Without that coframe, `I^p` need not be
`T tensor_R Omega_R^p`; no such identification is used for the control.

**Theorem RE.** For every integer `a>=2`, let

    P=y, Q=x^(a+1)y+x, U=P, V=Q,
    lambda_a=-x^(a-1)y dx, omega_a=d lambda_a.

Then the actual field degree is `mu=a+1`, and

    Tr(lambda_a)=-dU/U, Tr(omega_a)=0,
    [omega_a]!=0 in H^2(N^bullet).                     (4.2)

All source functions and `lambda_a` extend across every retained divisor.
There is exactly one missing prime, with index `a` and residue degree one.
The form `omega_a` extends regularly across the entire finite normalization
but has no global regular primitive there. Nevertheless
`Tr(x^a)=-a/U`, and the source translation `partial_x` does not descend to
the target field.

### Complete normalization and source extension

The reviewed whole-plane control supplies the full normalization

    Y={U T^(a+1)+T S^a-V S^(a+1)=0}
      subset A2_(U,V) times P1_[T:S].                    (4.3)

The chart `S!=0` is the whole original `X=A2_(x,y)`. The chart `T!=0` is
`A2_(t,v)`, with

    x=t^(-1), y=-t^a+t^(a+1)v, V=v.                    (4.4)

The middle coefficient in (4.3) is one, so its projective fibres are finite.
Thus the projection is finite. The two charts prove smoothness, normality
and the common function field, so this is the actual integral normalization.
Its only missing divisor is `M={t=0}`, mapping isomorphically to `D={U=0}`.
Since `U=t^a(-1+tv)`, its normal index is `a`. The retained point over
`(0,V)` is `(x,y)=(V,0)`; no retained factor is deleted from a trace.

Every original polynomial extends through every retained height-one prime,
including `x=0` and the critical prime described below. There is no global
closed polynomial correction for `-dlog U`, by Section 3.

### Total trace calculation

The irreducible generic equation and its derivative are

    F(X)=U X^(a+1)+X-V,
    F'(X)=(a+1)U X^a+1.

For its distinct generic roots `xi`, Lagrange interpolation gives

    sum_i xi^k/F'(xi)=0             (0<=k<a),
    sum_i xi^a/F'(xi)=1/U.                             (4.5)

Indeed interpolate `X^k` using `F(X)/((X-xi)F'(xi))` and compare the
coefficient of `X^a`. The relation
`X^(2a)=(V/U)X^(a-1)-(1/U)X^a` modulo `F` gives

    sum_i xi^(2a)/F'(xi)=-1/U^2.                       (4.6)

Implicit differentiation gives

    dx=(dV-x^(a+1)dU)/F'(x),
    lambda_a=U*x^(2a)/F'(x)dU-U*x^(a-1)/F'(x)dV.

Equations (4.5)--(4.6) prove `Tr(lambda_a)=-dU/U`. They use the full
degree-`a+1` field, including its retained local factor. Also

    omega_a=x^(a-1)dx wedge dy,
    Tr(omega_a)=d Tr(lambda_a)=0.

The target residue of `-dU/U` is `-1`. A rational exact differential has
zero residue, so its class in `H^1(I^bullet)` is nonzero. Equation (4.1)
gives `[omega_a]!=0`. Equivalently, a trace-zero polynomial primitive
`eta` would make `lambda_a-eta=dH` and force `-dU/U=d Tr(H)`, impossible.

### A global regular form without a global regular primitive

In the missing chart,

    lambda_a=(-1/t+v)dt, omega_a=-dt wedge dv.

Thus `omega_a` is regular on all of `Y`. Its primitives on the two affine
charts can be chosen as `lambda_a` on `X` and `v dt` on the missing chart.
On their intersection `G_m times A1`, their difference is `-dt/t`.

If there were a global regular primitive, its difference from each of these
primitives would be a closed polynomial form on an affine plane, hence
polynomial exact. Their difference on the intersection would make `dt/t`
rational exact, contradicting its residue one. This argument needs no
comparison theorem or cohomology assertion about a singular normalization.

The reviewed Newton identity gives `Tr(x^a)=-a/U`. Finally
`partial_x P=0` and `partial_x Q=F'(x)`. If `F'(x)` belonged to `K`, the
element `x` would satisfy a nonzero polynomial over `K` of degree `a`,
contradicting its minimal degree `a+1`. Target-field descent fails.

## 5. The missing Keller datum is at an actual retained prime

The Jacobian in this control is

    J=-F'(x)=-1-(a+1)x^a y.

It is `-1` on every retained point over `D`, but vanishes on the retained
curve

    Ccrit={y=-1/((a+1)x^a)} ~= C*,
    Bcrit={(a+1)^(a+1) U V^a+a^a=0}.

The critical value curve is disjoint from `D`. The full branch support of
the finite map is `D union Bcrit`, not just `D`. This is the same explicit
non-Keller defect as in the reviewed control; it is not a Keller-compatible
counterexample.

The polynomial form `lambda_a` is regular across `Ccrit`. Its coefficients
in the target coframe nevertheless have genuine simple poles there:

    U*x^(2a)/F'(x), -U*x^(a-1)/F'(x).

Both numerators restrict to nonzero rational functions on `Ccrit`, and
`F'` vanishes simply. Thus regularity of the source form is not regularity
of its target-coframe coefficients. For a genuine Keller map, the constant
Jacobian makes this coframe polynomial at every retained prime.

The distinction also changes the top coefficient. In this non-Keller control
`omega_a=(x^(a-1)/J)dP wedge dQ`, whose coefficient is not in `B`.
Although the separate scalar trace `Tr(x^(a-1))` is zero, (4.2) is not an
assertion about the actual SF scalar module `K0/(D_U K0+D_V K0)`.

## 6. Consumer, first gap, and checks

The Route-A consumer should retire only the inference

    no retained-regular logarithmic correction
      => first collar class vanishes.

The correct connecting implication goes in the opposite direction.
Extension alone also does not imply target descent or trace regularity, as
Theorem RE shows. The actual Keller coframe remains available and essential;
the control does not prove that it is insufficient when combined with every
other actual-source hypothesis.

The first remaining implication is a Keller-specific compatibility involving
the polynomial target coframe and the retained/missing normalization data
that annihilates the existing nonzero class or proves trace regularity.
Simply proving absence of the localized correction has now been completed
and cannot supply that annihilation. No new sufficient criterion is claimed.

`check_retained_extension.py` checks (4.2) by multiplication matrices, rather
than the Lagrange interpolation proof. It also checks the two chart forms,
Jacobian and genuine critical denominators, retained sheet, and sign,
ramification-factor and denominator-deletion mutations. These finite tests
do not prove the all-index statement, exactness of the complexes, or absence
of an actual Keller source. No independent review, Lean build or full
repository gate is claimed. Novelty is unresolved; the family, SF class and
connecting theorem are explicitly reused from the reviewed packets.
