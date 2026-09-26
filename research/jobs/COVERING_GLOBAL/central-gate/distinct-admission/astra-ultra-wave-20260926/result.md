# Exact cubic image and infinity-contact admission

26 September 2026. **AUTHOR PROOF / SCOPED ADAPTER NO-GO; fresh independent
Luna review required.** Consumer: `COVERING_ROW8C_GATE`; worker distinct-admission.
Starting base: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
Only this worker's output directory is modified; no promotion is claimed.

## Frontier and mathematical delta

Fix one actual hypothetical Keller pair, `R=C[P,Q] subset S=C[x,y]`,
`K=Frac(R) subset L=Frac(S)`, and the integral closure `A` of `R` in `L`.
The full finite map is `pi:Spec(A)->Spec(R)` with its marked open source
`X=Spec(S)`. Assume two specified actual missing primes have the following
complete affine normalization maps in the **same target coordinates**:

```
phi_i(v)=(v^2+beta_i, L_i v^3+c_i v^2+d_i v+epsilon_i), L_i!=0.
```

The results below are exact curve theorems, conditional as actual-source
adapters on those maps being the actual restrictions. They introduce no
new source, discard no prime, and make no completeness claim for this pair.
Define the parameter-independent signature

```
ell_i=L_i^2, alpha_i=d_i/L_i-3 beta_i/2,
zeta_i=epsilon_i-c_i beta_i,
Sigma_i=(ell_i,c_i,alpha_i,zeta_i,beta_i).
```

**Image theorem.** The two reduced irreducible images coincide exactly when
`Sigma_0=Sigma_1`. Equivalently `beta,c,epsilon` agree and
`(L_1,d_1)=sigma(L_0,d_0)` for one `sigma` in `{1,-1}`.

**Infinity theorem.** For distinct images, let `m` be intersection
multiplicity at their unique common point `[0:1:0]` in the standard target
projective plane. Its complete classification is:

| First unequal signature entry | m |
|---|---:|
| ell | 3 |
| c, with ell equal | 4 |
| alpha, with ell,c equal | 5 |
| zeta, with ell,c,alpha equal | 6 |
| beta, with ell,c,alpha,zeta equal | 7 or 9 |

In the last row put `Delta=beta_1-beta_0!=0` and
`Astar=alpha+3(beta_0+beta_1)/4`. Then `m=7` iff `Astar!=0`, and
`m=9` iff `Astar=0`. Thus `m>=7` is **equivalent** to the four common
gluing invariants; no contact eight occurs in this normalized cubic family.
If the fifth entry is also equal, the images coincide and no finite
intersection multiplicity of two distinct branches is defined.

## Proof, including singular and infinity places

Put `z=X-beta` and `W=Y-cz-epsilon`. The reduced image equation is

```
g(X,Y)=W^2-z(Lz+d)^2
      =(Y-cX-zeta)^2-ell(X-beta)(X+alpha+beta/2)^2.       (1)
```

The function field is `C(v)`: `z=v^2` and
`W=v(Lv^2+d)` recover `v=W/(Lz+d)` as a rational function. The denominator
is not the zero polynomial because `L!=0`; its zeros are not removed from
the curve or its normalization. Also `v` is integral over the image ring
by `v^2=X-beta`. Hence the finite birational map from `A1_v` is the
normalization, and its image is closed. Formula (1) is irreducible: `z`
is not a square in `C(z)`, while `Lz+d` is nonzero. In particular a singular
image causes no exception to the field or normalization argument.

An equality of images identifies their normalization rings `C[v]`.
Its automorphism has the form `v->av+b`, `a!=0`. Equality of the target
X functions gives `v^2+beta_0=(av+b)^2+beta_1`; comparison yields
`a=+/-1`, `b=0`, `beta_0=beta_1`. Comparing Y gives precisely the stated
coefficient conditions. The converse follows by that substitution.
This proves the image theorem without confusing a degree-one map on
normalizations with injectivity of the singular affine image.

Indeed, when `d!=0`, the two distinct parameters `v=+/-r`, `r^2=-d/L`,
map to the same node. Their tangent slopes are `c+Lr` and `c-Lr`, so
both analytic branches must be retained. Away from that pair the map is
injective, and its differential is nonzero everywhere. When `d=0`,
`v=0` instead gives the ordinary cusp `(z,W)=(v^2,Lv^3)`; it is the only
affine singularity. Neither case changes the normalization uniqueness.

The projective normalization is the degree-three morphism

```
[s:t] -> [s^2 t+beta t^3 : Ls^3+c s^2 t+d s t^2+epsilon t^3 : t^3].
```

It has no base point. Its sole infinity place is `t=0`, with image
`[0:1:0]`. In the chart Y=1, `xi=X/Y~t/L` and `eta=1/Y~t^3/L`
(put s=1). This place is smooth and the infinity line has contact three.
The homogeneous equation also has `partial g^h/partial Z=1` there.

For distinct images define the nonzero polynomial
`H(v)=g_1(phi_0(v))`, of degree D. Homogenizing the substitution shows
`g_1^h(phi_0([s:t]))=t^9 H(s/t)`. Since the normalization is a local
isomorphism at infinity, this proves directly

```
m=9-deg(H).                                             (2)
```

All finite zeros of H retain their parameter multiplicities, including
both normalized parameters of a node; (2) drops no branch by division.
For explicit verification put `b=beta_0-beta_1`, `C=c_0-c_1`, and
`E=epsilon_0-epsilon_1-c_1 b`. Then

```
H=(L_0 v^3+C v^2+d_0 v+E)^2
  -(v^2+b)(L_1(v^2+b)+d_1)^2.                          (3)
```

Successively its highest coefficients are `L_0^2-L_1^2` at v^6;
`2L_0(c_0-c_1)` at v^5 when the first vanishes;
`2ell(alpha_0-alpha_1)` at v^4 when the first two vanish; and
`2L_0(zeta_0-zeta_1)` at v^3 when the first three vanish.
This proves the first four rows of the table. When all four agree,
direct subtraction of (1) gives

```
g_1-g_0=ell Delta(Astar X+Kstar),
Kstar=alpha^2+alpha(beta_0+beta_1)
      +(beta_0^2+beta_0 beta_1+beta_1^2)/4.              (4)
```

If `Astar!=0`, H has degree two. If `Astar=0`,
`Kstar=Delta^2/16!=0`, so H is a nonzero constant. Equation (2) gives
seven or nine. Equation (4) also says that the m=7 affine intersection
has scheme length two, even at a node/tangency, whereas m=9 has none.

## Actual split-chart admission and preserved source data

The archived `ROW8C-MULTICHART-GLUING/result.md` and its independent
review were read at `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, not
reconstructed from a current idea bank. Their exact common chart has
`t=xy`, `x^3 y^2=1+ts`, leading `P=t^-2[s(s-1)]^2`, exact pole pair
`(2,3)`, complete same-output active projection `n_P(W)>=2`, and the
full polynomial nonzero constant-J pair. Under those hypotheses the
actual missing primes `M_0!=M_1` have `(e,f)=(3,1)` and the theorem gives

```
L_i=lambda sigma_i, sigma_0=-1, sigma_1=1,
c_i=theta, d_i/L_i=alpha+3 beta_i/2,
epsilon_i=theta beta_i+zeta.
```

Thus their four high-contact invariants agree. The **additional** image
admission condition is exactly `beta_0!=beta_1`. At `beta_0=beta_1`,
both actual primes persist over the same reduced image; their separate
generic degree contributions are `3+3`, before all other actual primes.
No generic degree identity alone contradicts this contribution.

To enter this existing m7/m9 consumer from a broader literal/historical
class one must first produce the exact chart, complete projection gate,
actual normalizations and common-frame coefficient identities, then prove
this nonvanishing or discharge its complement. Degree `(2,3)` by itself
only supplies the six-case table, not the common gluing invariants.
In particular archived central orbit length `o` is unrelated to the
signature test; no `o=1` or `e_j|k_j` conclusion has been obtained.

All other components, their factors, retained/missing prime marks, every
analytic branch and infinity place remain in the full carrier. Index-one
fixed sheets cannot be called retained without the actual marking.
Any topology consumer additionally needs the same complete reduced
divisor complement, based connector and **ordinary** generation used for
its source budget; normalization and curve contact imply none of these.
The full divisor/RH/norm ledgers remain conditional suffixes on that same
source, with both P and Q and all their correction terms.

## Two tested admission repairs and exact obstructions

**Variant 1: change coordinates on the same source.** A common target
automorphism is injective on image curves, hence preserves equality and
distinctness. It merely changes generators of the same `R`; the marked
finite normalizer, actual prime identities and `(e,f)` remain unchanged.
Reparametrization of either normalization is already included in the
image theorem. A boundary completion change likewise cannot separate
equal affine images. Thus this repair cannot force `beta_0!=beta_1` for
a fixed pair whose marked images coincide.

Affine linear target changes extend to projective automorphisms, so
preserve the actual infinity intersection multiplicity. A nonlinear
polynomial target change need not preserve standard-projective degree,
infinity smoothness or numerical contact. For an exact negative control,
take the two nodal parametrizations

```
C0: X=v^2,       Y=v^3+v;
C1: X=v^2-4/3,   Y=v^3-v.
g0=Y^2-X(X+1)^2, g1=g0-4/27.
```

They have no affine intersection and m=9. Under the common shear
`(X,Y)->(X,Y+X^2)`, both are quartics with one infinity place. Their
equations still differ by a nonzero constant, hence their projective
intersection is entirely at infinity and has multiplicity sixteen.
Equivalently the degree-four homogeneous pullback has order sixteen.
The new infinity branches are singular (`xi~t^2`, `eta~t^4`). The
shear preserves image distinctness but leaves the cubic m7/m9 consumer's
hypotheses. Transporting the entire completion preserves the marked
geometric data only with its actual maps; a fresh standard projective
closure is not permission to reuse the old numerical contact.

**Variant 2: perturb the image while retaining the gluing equations.**
Set `ell=1,c=zeta=0,alpha=1,beta_0=0,beta_1=tau`. For every `tau!=0`
with `tau!=-4/3`, the images are distinct with m=7; at `tau=-4/3`
they give the m=9 control; at `tau=0` the images coincide. Each cubic
family is flat: its equation is monic quadratic in Y, so its ring is
free of rank two over `C[tau,X]`. But the product defining the union
specializes to `g0^2`; its reduced image loses one component at zero.
Thus even this gluing-preserving curve deformation does not transport a
constant reduced divisor complement or its marked meridian frame.
It is target-curve data, not a deformation of an actual Keller source.
To use it for admission would additionally require a source-preserving
Keller deformation with all marked maps and a valid specialization
theorem. Neither follows from flatness of the target curves.

After these two failures, retire only coordinate normalization or
unjustified generic perturbation as producers of distinct-image admission.
The cubic recognition theorem and all valid conditional downstream
theorems survive. No impossibility of a different source argument follows.

## Evidence, first gap, and next source tactic

`check.py` uses exact rational arithmetic. An independent resultant
elimination checks the implicit image and equality controls. A separate
local implicit-function recursion at `[0:1:0]` computes contact directly
as the first unequal coefficient of the two local graphs, testing all
six contacts without using `9-deg(H)`. Node/cusp, sign-reversal, wrong-sign,
and nonlinear-shear controls are included. These finite checks calibrate
the uniform proofs; hashes identify inputs and are not mathematical tests.

FIRST GAP: no same-source theorem forces `beta_0!=beta_1` for all required
literal sources, and the broader central configurations have not been
shown to supply the exact chart/projection hypotheses in the first place.

NEXT SOURCE TACTIC: after the actual-prime inventory passes the split-chart
gate, compute `beta_i=F(i)-R(i)^2/4` from the **same original polynomial
coefficient tower** `P=t^-2 h^2+t^-1 hR+F+...`. Derive a nonvanishing
condition for their difference from later exact-J and original-ring
membership equations, or use a separate coincident-image consumer.
Do not use this target-curve classification as such a producer.

NON-CLAIMS: no Keller source or deformation is constructed, no full literal
or m7/m9 exclusion is proved, no historical central gate or R6/R7 consumer
is closed, no full-support generation result is supplied, and no project
status is promoted. Current idea-bank claims are not premises of this proof.
