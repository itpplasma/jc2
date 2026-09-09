# Source projective descent and the limit of linear directions

9 September 2026. Author proofs with an independent review and two exact
repairs. Mathematical base: `jc2@f85342b7af0565a20f81c16b74348ee81065684b`.
The complete original packet received a **REPAIR** verdict in
[source-cross-direction-review-medium.md](source-cross-direction-review-medium.md).
That review accepted the source descent and finite-control calculations,
identified the projective-parameter normalization issue, and required a
qualification of the pole-persistence statement. Both repairs are implemented here; the same reviewer checked the affected arguments afterward.
No second independent reviewer, formal verification, or terminal JC2 result
is claimed.

**Result.** The original rational source map on the full normalization
does extend to a morphism to `P²`. This is proved below, rather than
assumed. All generic linear source rulings consequently belong to one
three-dimensional linear series. That compatibility does not make the
source morphism proper or remove the boundary. An exact family of finite
normalizations has identical values on every affine-linear source
function while its canonical coefficient varies. A specialization also
satisfies the Keller canonical coefficient identity along the missing
boundary, with the remaining failure located on an explicit interior
critical curve.

The inputs are `docs/full-normalization-ruling.md`,
`research/incidence-coefficient-propagation-20260909.md`, and the existing
surface control in `docs/paper-producer-obstructions.md`. No inverse,
global coefficient-propagation theorem, or historical novelty is claimed.

## 1. The source P² map is an actual morphism

Let `F=(P,Q):U=A²→Y=A²` be an actual plane Keller map. Put
`R=C[P,Q]`, `L=C(x,y)`, and let `A` be the full integral closure of `R`
in `L`. Write `X=Spec A`, with its finite map `pi:X→Y` and original
open plane `U`. In fact the construction below works for every
quasi-finite polynomial plane map. Dominance follows automatically:
a map from the plane with finite fibers has two-dimensional image.

Take the reduced closure of the graph of `F` in

    Gamma ⊂ Y × P²_source.

It is integral, has function field `L`, and is projective over `Y`.
On the source affine chart its intersection is exactly the original
graph: that graph is already closed in `Y×A²_source`.

Let `m=deg P`, `n=deg Q`. The two equations

    P^h(X_0,Y_0,Z_0) - r Z_0^m = 0,
    Q^h(X_0,Y_0,Z_0) - s Z_0^n = 0

vanish on `Gamma`. Hence its source-infinity points lie in

    Y × T_0,
    T_0={Z_0=0, P_m(X_0,Y_0)=Q_n(X_0,Y_0)=0}.

The set `T_0` is finite: a nonzero homogeneous polynomial on the source
line `P¹` has finitely many zeros. Every geometric fiber of `Gamma→Y`
therefore has finite support. Its affine part is finite by quasi-finiteness
of `F`, and its infinity part is contained in the fixed finite set `T_0`.
Thus `Gamma→Y` is finite by the proper finite-fiber criterion
([Stacks, Tag 02LS](https://stacks.math.columbia.edu/tag/02LS)).

Write `Gamma=Spec B`. Then `B` is finite over `R`, is contained in `L`,
and has fraction field `L`. The integral closures of `B` and `R` in `L`
coincide: one containment uses transitivity of integrality, and the other
uses `R⊂B`. That common integral closure is the unchanged `A`.
Consequently the normalization map `X→Gamma`, followed by the source
projection, gives

    p_X:X→P²_source,
    p_X|U=[x:y:1],
    p_X^(-1)(A²_source)=U,
    p_X(X minus U)⊂T_0.                              (1)

The inverse-image assertion follows because normalization is an
isomorphism over the normal open graph `U`. The morphism is unique by
separatedness of `P²` and density of `U`.

This proof uses quasi-finiteness, not the constant value of the Jacobian.
It constructs neither a proper morphism `p_X` nor a proper blowdown of
its boundary curves. Indeed its image omits all but finitely many points
of the source line at infinity.

### The connected-fiber descent also checks

The resolved model in the supplied ruling proof gives a proper birational
map `rho:W°→X`, with `rho^(-1)(U)=U`, and a source morphism
`p:W°→P²` carrying `W° minus U` into a finite set `T`.
Stein factorization and normality of `X` give
`rho_*O_(W°)=O_X` and geometrically connected fibers
([Stacks, Tag 03H0](https://stacks.math.columbia.edu/tag/03H0)).
The intermediate finite birational scheme is `X` itself, by normality.

Over `U`, a fiber of `rho` is its original point. Over the boundary,
the connected fiber has image under `p` in finite `T`, hence has a
single image. Form the reduced closed image `G` of `(rho,p)` in
`X×P²`. The map `(rho,p)` is proper, by its graph and base change of
`rho`; therefore its image is closed. The projection `G→X` is proper
with one point in each fiber. It is finite, integral, and birational,
hence is an isomorphism by normality
([Stacks, Tag 0AB1](https://stacks.math.columbia.edu/tag/0AB1)).
This recovers (1) by scheme-theoretic graph descent. Connectedness is
used for `rho`; it does not assert connectedness or properness of the
fibers of `p_X`.

## 2. What all generic linear rulings actually share

Put `M=p_X^*(H_infty)` and `L_1=p_X^*O_(P²)(1)`. The pullbacks of
`X_0,Y_0,Z_0` are three sections generating `L_1` everywhere. The divisor
of the last section is the effective Cartier divisor

    M=sum_j m_j E_j,    m_j>0.

For a linear form `ell=aX_0+bY_0` nonzero at every point of `p_X(E)`,
the pair of sections `[ell:Z_0]` has no common zero on `X`. It defines
the ruling `tau_(a,b)` and has pole fiber exactly `M`. Thus every such
direction has the same boundary multiplicities; the different rulings
are members of this single linear series.

This is compatible in actual coefficient parameters as well. Write the
finite set of source centers as `[A_j:B_j:0]` and define

    G_good={(a,b)∈A²\{0}: aA_j+bB_j!=0 for every j}.

The inequalities are independent of the representatives of the centers.
When the boundary is empty, the conditions are vacuous and
`G_good=A²\{0}`. On `X×G_good`, the parameters `a,b` are regular
functions, so `aX_0+bY_0` and `Z_0` are sections of the same pulled-back
line bundle. They have no common zero: `Z_0` is nonzero over `U`, and
the first section is nonzero over the boundary by the defining inequalities.
Consequently they define a morphism

    X×G_good→P¹,       (x,a,b)↦[aX_0(x)+bY_0(x):Z_0(x)].

Every good projective direction is represented in this family. Scaling
`(a,b)` scales the affine target coordinate, so the parameter space here
retains that scalar choice; it is not the projective direction line.

At a boundary divisor over `[A:B:0]`, every affine-linear function
`a x+b y+c` with `aA+bB!=0` has value `-m_j` under its divisorial
valuation. A direction with `aA+bB=0` cancels this leading term.
The generic family supplies no bound on the later order after that
cancellation; that order is data of further infinitely near points.

One must also distinguish joint regularity on `G_good` from a morphism
over all nonzero coefficient pairs. Individual extension at an exceptional
pair need not give a regular extension of the family there. The explicit
example below exhibits the distinction on the affine parameter line
`(a,b)=(a,1)`.

## 3. All linear values can remain fixed while the volume order changes

Fix integers `m>d>=2`. Consider the surface

    X_(m,d)={z T^m+T^(m-d) S^d-w S^m=0}
               ⊂P¹_[T:S]×A²_(z,w).                         (2)

On `S!=0` it is the original plane `U=A²_(t,z)`, with

    w=t^m z+t^(m-d).

On `T!=0`, write `s=S/T`. The second chart is `A²_(s,w)`, with

    z=s^m w-s^d.                                            (3)

Both charts are smooth and integral and have dense overlap. Their
complement to the original plane is exactly `E={s=0}=A¹_w`.
The middle coefficient of the binary form in (2) is one; every target
fiber is a nonzero binary form of degree `m`. Hence projection
`phi_(m,d):X_(m,d)→A²_(z,w)` is finite. Its degree is `m`, either by
the generic polynomial equation or by the hypersurface sequence on `P¹`.
The latter sequence also gives a free module of rank `m`, just as in
the repository's case `m=2d`. Smoothness makes this the full normalization
in `C(t,z)`. Thus (2) is an actual affine surface with the original
plane open and an actual finite free map, not only a local chart.

The source map (1) is explicit:

    p_X=[t:z:1] on U,
    p_X=[1:s z:s] on the second chart.                       (4)

It sends the entire affine curve `E` to `[1:0:0]`.
For every affine-linear function `ell=a t+b z+c`, equation (3) gives

    v_E(ell)= -1,   if a!=0;
               0,   if a=0 and c!=0;
               d,   if a=c=0 and b!=0.                     (5)

For fixed `d`, these values are identical for every `m>d`.
For `a!=0`, the extension to `P¹` is explicitly

    [a+b s z+c s:s],                                       (6)

with affine inverse image exactly `U` and pole fiber `E`, reduced.
For `a=0`, the function is globally regular because `z` is. Hence
every individual affine-linear function extends to `P¹` in this
example, including the exceptional direction. The whole family cannot
extend across `a=s=0`: for `ell=a t+z`, its value on `E` is infinity
for every `a!=0` and is zero for `a=0`. A morphism from the parameter
line to separated `P¹` cannot make that jump.

Nevertheless the original volume form satisfies

    dt wedge dz=-s^(m-2) ds wedge dw,
    ord_E(dt wedge dz)=m-2.                                (7)

Its order is therefore unbounded while all values in (5) remain fixed.
The first displayed nonlinear function already detects the difference:

    t^d z+1=s^(m-d) w,
    v_E(t^d z+1)=m-d.                                      (8)

Equations (5)--(8) are a precise valuative obstruction: varying every
linear direction does not determine this nonlinear cancellation order
or the canonical coefficient. The entire compatible family of linear
rulings is present, not merely its separate numerical budgets.

For `d>=2` the original primitive also extends:

    -z dt=(s^(m-2)w-s^(d-2)) ds,
    d(-z dt)=dt wedge dz.

This retains the global regular primitive of the existing control.

## 4. The coupled finite map still fails at a global source curve

The actual Jacobian of (2), on the original plane, is

    J_(t,z)(z,w)
       =-t^(m-d-1)(m t^d z+m-d).                          (9)

Along `E`, equation (3) shows that the finite map has ramification
index `d` and residue degree one over `z=0`.
Choose `m=d+1`. Then the canonical coefficient from (7) is exactly
`d-1`, matching the ramification coefficient of this finite map along
the whole missing boundary. Moreover

    J=-(1+(d+1)t^d z)=d-(d+1)s w.                         (10)

It is nonzero everywhere on `E`, and equals `-1` on the entire retained
line `z=0` in the original plane. All source critical points lie instead
on the explicit interior curve

    1+(d+1)t^d z=0.

Thus the boundary canonical coefficient and regularity above every
retained point of the nonproper target divisor do not detect the
failure of the global Keller identity, even with all linear rulings
simultaneously present.

The coefficient-incidence formulation makes the same obstruction
explicit in every good direction. For `a!=0`, the primitive source
coordinate `ell=a t+b z+c` has irreducible equation

    H_ell(V;z,w)
       =z(V-bz-c)^m+a^d(V-bz-c)^(m-d)-w a^m.              (11)

Its coefficient ideal is the unit ideal: the leading coefficient is
`z`, and modulo `z` the coefficient of `V^(m-d)` is the nonzero
constant `a^d`. The leading coefficient remains the same nonunit `z`
for every good direction. These equations fit the actual common
surface and arise by linear changes of the same source functions.

In the specialization `m=d+1`, put `D=1+(d+1)t^d z`.
The target inverse derivatives for these directions are

    partial_z ell=b-a t^(d+1)/D,
    partial_w ell=a/D.                                   (12)

Both are regular at every retained point over `z=0`, simultaneously
for all directions. At the missing generic point, the first has order
`-d-1` when `a!=0`; its pole is permitted by exactly the missing-root
formula in the supplied input. Their global failure of polynomiality
is the interior divisor `D=0`. Every constant linear combination retaining
a nonzero `t` coefficient still has this pole. Indeed, for such a
combination `ell=A t+B z+C` with `A!=0`, the numerator of its
`partial_z` derivative is `B D-A t^(d+1)`, which is nonzero on `D=0`
because `t` is invertible there; its `partial_w` derivative is `A/D`.
Combinations whose `t` coefficient cancels yield functions in
`span_C{z,1}` and do remove the pole. They cannot supply two independent
regular affine-linear source coordinates.

This is not a Keller counterexample or a refutation of the full global
polynomial-derivative lemma. It refutes the narrower inference from
all-direction incidence compatibility, boundary valuations, and retained
regularity to that global conclusion.

## Exact endpoint

The proved first step is the source-projective morphism (1), on the
same full normalization. Its scheme proof does not assume a proper
source contraction. The compatible linear series in Section 2 follows
from it without any new boundary deletion.

The attempted next implication fails at a concrete place: values of all
linear source functions do not control the nonlinear cancellation (8),
and boundary regularity of all directional inverse derivatives does
not control their interior poles in (12) for combinations retaining a
nonzero `t` coefficient. An argument using the actual
global Keller condition to exclude those poles remains necessary.
No such exclusion was obtained here.

The primary scheme sources opened for this packet are the three linked
Stacks lemmas. Only their theorem content is used; the proofs and the
family formulas above were derived here. The family extends the exact
`X_d` control already present in the repository, with `X_d=X_(2d,d)`.
No valuative-tree classification theorem or finite degree search is used.
The independent review and its two repairs are recorded above. No proof
of the remaining global Keller exclusion is asserted.
