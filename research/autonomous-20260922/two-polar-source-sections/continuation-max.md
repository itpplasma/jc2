# Two polar ends and the actual plane source

22 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Author: Astra Max, `next_universal_strategy_max`. Writing base:
`abd26e9aa9fcd5307e6dcbdd0e12f73a166cf45c`.

The reader is an independent referee checking the source-to-conic argument.
The [polar-section theorem](proof.md) and its
[independent scoped review](review-astra/review.md) are unchanged inputs.
This continuation excludes their equality case by retaining the original
affine plane inside its entire finite normalization. No unrestricted JC2
conclusion or historical priority claim is made.

## 1. Statement and source data

Let `(u,v)` be a polynomial Keller pair on the original plane
`X=Spec C[x,y]`, with `du wedge dv=kappa dx wedge dy`, `kappa!=0`.
Let

    X open in Y --pi--> A2_(U,V)

be its actual finite normalization, of field degree `mu`. Let `Z` be the
normalization of `A1_U x P1_V` in `C(x,y)` and let

    rho:Z -> A1_U x P1_V,       f=pr_U rho.

The finite chart of `Z` is exactly `Y`; this identification fixes the
original open subset `X`. Suppose the generic fibre of `u` has genus zero
and has exactly two ends at which its actual mate `v` has a pole.

**Theorem.** These hypotheses are impossible.

Consequently the reviewed directional identity gives, for a noninvertible
plane Keller map and **every polynomial target coordinate** `U`,

    R_U >= mu+1.

Indeed, the previous bound was `R_U>=mu`, and equality is precisely the
case addressed here. No upper bound on any `R_U` is proved. At the next
value `R_U=mu+1`, the identity permits `(g_U,k_U)=(0,3)` or `(1,1)`.

The reviewed complete-support argument applies to the hypothesis above
just as in the equality packet. It gives disjoint sections `D0,Dinf` of
`f`, smoothness of `Z` near them, and

    (rho^-1(A1_U x {infinity}))_red = D0 disjoint-union Dinf.

Near either section the finite map is analytically `(u,z)->(u,z^e)` in
the target coordinate `1/V`. In particular `f` is smooth there, and the
sections meet every scheme-theoretic fibre transversely at distinct points.
Every component of the complete nonproper set is finite over `A1_U`.
Unramified missing primes are included in this statement.

## 2. Every special fibre is a reduced genus-zero curve

The surface `Z` is integral and normal. The projective morphism `f` is flat:
its local rings are torsion-free over the PID `C[U]`, since the nonconstant
function `u` is transcendental over `C` in its function field. Its generic
fibre is `P1_C(u)` by the polar-section theorem. The proper connected-fibre
criterion [Stacks, Lemma 37.53.6, tag 0AY8](https://stacks.math.columbia.edu/tag/0AY8)
therefore gives `f_*O_Z=O_A1` and connected fibres. Its hypotheses hold
because the base is normal, `Z` is integral and dominates it, and the generic
fibre has only `C(u)` as its global functions.

Fix a finite value `c` of `u`, and consider an irreducible component `T` of
the fibre `Z_c`. Finiteness of `rho` implies that `rho(T)` is the entire
curve `{U=c} x P1_V`, rather than a point. Thus `T` meets the finite chart
`Y` and contains a point above `V=infinity`.

Moreover, `T` meets the retained source `X`. Otherwise its dense affine
part in `Y` would be contained in the closed set `Y-X`. An irreducible
curve in that set is a missing prime vertical for `u`. Its finite image
would be the line `{U=c}` in the nonproper set. This contradicts the
reviewed complete-support statement that each nonproper component is finite
and nonconstant over `U`. Isolated missing points cannot contain `T`.

On `X`, the polynomial `u` is a submersion, since `(u,v)` is Keller. Hence
each component of `Z_c` has multiplicity one. There are no embedded points:
a normal surface is Cohen--Macaulay, and quotienting its local rings by the
nonzerodivisor `u-c` gives Cohen--Macaulay rings of dimension one. A
one-dimensional Cohen--Macaulay scheme which is generically reduced is
reduced. This argument includes singular points of the finite normalizer.

Flatness and properness make `chi(O_Zc)` constant and equal to one. One
precise input is [Stacks, Lemma 30.22.1, tag 07VK](https://stacks.math.columbia.edu/tag/07VK):
for a coherent sheaf flat over the Noetherian affine base, cohomology is
computed after every base change by a bounded complex of finite projective
base modules. The alternating sum of their ranks is constant. Applied to
`O_Z`, it gives this Euler characteristic without a smoothness assumption.

Every component of `Z_c` contains a point of `D0 union Dinf`. The two such
points are smooth points of the fibre, so each lies on just one component.
There are therefore at most two components. Connectedness, reducedness
and `chi(O_Zc)=1` give exactly the following possibilities:

1. `Z_c` is a smooth `P1`;
2. `Z_c` is two smooth copies of `P1` meeting at one ordinary node, with
   `D0` on one component and `Dinf` on the other.

For completeness, normalize the reduced connected curve. If it has `r`
components, their genera and the normalization quotient satisfy
`sum g_i + length(nu_*O_normal/O_Zc)=r-1`. For `r=1` both terms vanish.
For `r=2`, connectedness requires a quotient of length at least one, so
the genera are zero and that length is exactly one. It is a single
ordinary intersection of two smooth branches. No irreducibility of all
original source fibres has been assumed.

## 3. The whole finite normalizer is a multiplicative surface

Set `D=D0+Dinf`, as a reduced divisor, and `L=O_Z(D)`. This is an invertible
sheaf: each section is a Cartier divisor because `Z` is smooth near it,
and away from the sections the divisor is empty. Its canonical section
`z` has zero scheme exactly `D`, without a vertical component.

On a smooth fibre, `L` is `O_P1(2)`. On a reducible fibre its restrictions
to the two components are both `O_P1(1)`. Consequently, for `r>=0`,

    H1(Z_c,L^r)=0,             dim H0(Z_c,L^r)=2r+1.

In the reducible case this follows by gluing the two spaces of degree-`r`
sections at their common node. For `r=1`, the complete system is a closed
embedding as a smooth conic or two distinct intersecting lines.

Cohomology and base change now give free `C[U]`-modules

    E_r=f_*L^r,               rank E_r=2r+1,

with their stated fibre spaces, and `R1 f_*L^r=0`. Here the line bundles
are flat over the base because `Z` is flat. These consequences can also
be read directly from the finite projective complexes in tag 07VK:
locally cancel invertible differential entries; a complex with every
residue-field cohomology concentrated in degree zero is then a free module
in that degree. Finite projective modules over `C[U]` are free.

Evaluation `f^*E_1 -> L` is surjective on every fibre and hence everywhere
by Nakayama's lemma. It defines a morphism

    i:Z -> P(E_1)=P2_A1.

This is a closed immersion, with no prior projective-bundle trivialization
of `Z` assumed. Indeed it is proper and has finite fibres, so is finite by
[Stacks, Lemma 37.44.1, tag 02LS](https://stacks.math.columbia.edu/tag/02LS).
The cokernel of `O_P2 -> i_*O_Z` vanishes on every base fibre, since those
maps are the closed embeddings just described. Finite pushforward commutes
with these base changes, and Nakayama's lemma makes the cokernel zero.

Push forward the divisor sequence

    0 -> O_Z --z--> L -> L|D -> 0.

Since `H1(Z_c,O_Zc)=0`, it gives

    0 -> C[U] z -> E_1 -> C[U]^2 -> 0.

The two summands on the right are the line bundles on the two sections;
they are trivial because each section is `A1`. Choose lifts `a,b` of their
respective generators. Thus `(z,a,b)` is a basis of `E_1`, and the sections
are `[0:1:0]` and `[0:0:1]` in these coordinates.

The multiplication map `Sym^2(E_1)->E_2` is surjective: this is true on
each conic fibre, and hence over the base. Its kernel is a free module of
rank one and commutes with base change. A generator is a homogeneous
quadratic equation which defines every fibre conic. Because both sections
lie on it, it has the form

    delta(U) a b + beta(U) a z + gamma(U) b z + alpha(U) z^2=0.

The coefficient `delta(c)` is nonzero for every `c`. Otherwise the line
`z=0` would be a component of the fibre conic, whereas the zero scheme of
`z|Z_c` consists of the two distinct reduced section points. Thus `delta`
is a nonzero constant. Scale the equation to make `delta=1` and complete
the product:

    (a+gamma z)(b+beta z)=h(U) z^2,
    h=beta gamma-alpha in C[U].

The polynomial `h` is nonzero because the generic fibre is a smooth conic.
This equation defines `Z` globally, not just its fibres. Its conic
hypersurface `W` is flat over `C[U]` (on each standard affine chart the
equation has no common base factor and its quotient is torsion-free).
There is a closed immersion `Z -> W` which is an isomorphism on every
base fibre. The kernel of `O_W -> O_Z` has zero fibre at every base point:
use flatness of `O_Z` to preserve injectivity when tensoring. Nakayama's
lemma then makes that kernel zero.

The finite `V` chart is precisely `Z-D`, and here `z` is invertible.
Consequently the actual finite normalization has the global presentation

    Y = Spec A,
    A=C[u,xi,eta]/(xi eta-h(u)),
    xi=(a+gamma z)/z,       eta=(b+beta z)/z.             (1)

All functions in (1), including the original `v`, belong to the actual
normalizer ring inside `C[x,y]`. No coordinate was extracted only over
`C(u)`, and no alternate plane source was introduced. Multiple roots of
`h` are permitted; they account for possible singularities of `Y`.

## 4. The polynomial mate contradicts source units

On the smooth locus of the surface (1), the rational form

    omega0=du wedge dxi/xi = -du wedge deta/eta          (2)

is regular and nowhere zero. The displayed expressions prove this where
`xi` or `eta` is nonzero. At a smooth point with `xi=eta=0`, one has
`h'(u)!=0`, and differentiating (1) gives

    omega0=-dxi wedge deta/h'(u).

These expressions also verify the signs and gluing. Points where all of
`xi,eta,h'` vanish are exactly the singular points and are outside `X`,
because `X` is a smooth open subset of `Y`.

The restriction of (2) to the **whole original plane** is therefore a
regular nowhere-zero two-form. It equals `c dx wedge dy` for a polynomial
unit `c` in `C[x,y]`, and hence for a constant `c in C*`. This is the
additional plane-source information absent from the punctured calibration.

Consider the global derivation of `A`

    D(u)=0,                D(xi)=xi,              D(eta)=-eta.

It preserves the relation in (1). On the dense chart `xi!=0`, elementary
differentiation of the actual regular mate gives

    du wedge dv = D(v) omega0.

Thus on `X`, the Keller equation forces `D(v)=kappa/c`, a nonzero
constant. Both sides are regular on the integral surface `Y`, so the same
identity holds in `A`.

This identity is impossible. Give `A` the integer grading

    weight(u)=0,          weight(xi)=1,          weight(eta)=-1.

The relation is homogeneous. Every element has a unique finite expansion

    b0(u) + sum_(r>=1) br(u) xi^r + sum_(r>=1) cr(u) eta^r.

Uniqueness follows by embedding in `C(u)[xi,xi^-1]` with
`eta=h(u)/xi`; here `h!=0`. The derivation `D` kills the degree-zero
part and multiplies every other homogeneous term by its nonzero integer
weight. Its image has zero degree-zero part. It cannot contain a nonzero
constant. This contradiction proves the theorem.

The two coordinates have different indispensable roles. The complete finite
map `(u,v)` supplies the compactification with exactly two polar sections
and prevents a fibre component from being contracted. The polynomial mate
then supplies a constant source volume ratio. Rationality of `u` alone
does not provide either conclusion.

## 5. Calibration and exact scope

The reviewed nonplane example is exactly the model `h=1`, `xi=t`,
`eta=t^-1`, `v=t+t^-1`. In that example

    D(v)=t-t^-1,
    du wedge dv=(t-t^-1) omega0.

After deleting `t=1,-1`, the factor is a nonconstant unit. It is allowed
on that retained surface, so the example satisfies the conic presentation
and the derivative identity while failing the original-plane unit step.
This identifies the exact additional source hypothesis used above.

More generally, `xi eta=h(u)` with `v=xi+eta` is finite of degree two over
`(u,v)`: `xi^2-v xi+h(u)=0`. Its determinant factor is `xi-eta`, and the
target discriminant is `v^2-4h(u)`. Deleting that factor gives the same
nonplane obstruction to removing the unit hypothesis even when special
fibres split. For `h=u(u-1)`, the surface is smooth and has two reduced
nodal special fibres; for `h=u^2`, its singular node is also deleted.

The companion `continuation-check.py` checks the conic completion, the
two-form coefficients on the three smooth charts, and these finite-map
calibrations by multiplication matrices. It also verifies that three
marked poles give degree pattern `(2,1)` on a two-component fibre, hence
four rather than three sections: the conic argument does not extend to
three polar ends by changing the number in its statement. These exact
checks calibrate the proof; they do not certify its global geometry.

This removes the infinite actual-source class `g_U=0,k_U=2`, without a
degree bound, a residue-degree restriction, smoothness of the normalizer,
or irreducibility of all source fibres. It does not exclude all rational
components or construct a target coordinate with small `R_U`. It cannot
replace a missing upper bound or a rationality producer by assertion.

## 6. Comparison and provenance

Razar's criterion and Neumann--Norbury's coordinate theorem require all
fibres of the rational polynomial to be irreducible. The present argument
allows the two-component fibres described above. Chau's actual theorem in
[arXiv:0804.3172v3](https://arxiv.org/pdf/0804.3172v3), Theorem 2,
requires two rational polynomial components; no rationality of `v` is
assumed here. Theorem 2 and its proof, and the discussion in Section 5,
were read at that version. The Section 5 assertion that a hypothetical
noninvertible map with one rational component has exactly two polar
branches is not proved there and is not an input of this continuation.
The erroneous stronger conclusions in earlier versions are not used.

The [older generic-line packet](../../r30-general-polar-rules/frontier-survivor-gluing-20260919/06-projection-rigidity-and-discriminant-budget.md)
states `deg Delta>=mu+1`, using two independent generic rational directions
when that inequality fails. This continuation makes no claim to improve a
generic-direction bound: its additional scope is the exceptional direction
with rational generic fibre and two mate-polar ends, for every polynomial
target coordinate. A stronger existing generic-direction estimate is
compatible with that scope. Historical novelty has not been established.

Dependency SHA-256 values at writing:

    proof.md:
      fe535bb6f1f41070a07826738f65cda8a76a47e4cf0c508297fb73c24a30d837
    review-astra/review.md:
      01c2c65055768bc8b3a7de6364c6a03c190f0e2e957bcd2e4eedb08315d92350
    ../universal-two-map-geometry-max/01-directional-ramification-bound.md:
      aaf2125c0c8267ffc55cb64e2244a8b95f6cb206803ef0bdef97e4118aba3dac
    ../universal-two-map-geometry-max/review-astra/review.md:
      3125995e4b2cc4965981daf18f093f9d926a767ab7751b61c6023d7c39953d70

The three Stacks lemmas linked above were read with their proofs on
22 September 2026. Their hypotheses were checked where each was applied.
The conic construction and the source-unit contradiction are proved here,
not imported as an unverified classification theorem. The proof uses no
bounded search, new computational cutoff, or formal axiom.

Observed author calibration run:

    /Users/ert/code/infra/.venv/bin/python -B research/autonomous-20260922/two-polar-source-sections/continuation-check.py
    PASS: 31 exact conic, volume, finite-map and mutation calibrations

The heading/prose checker also returned `PASS`. These runs do not constitute
independent review of the geometric theorem.

Only this continuation and its calibration checker were authored. The
polar-section packet, existing reviews, authoritative state and Git index
were not changed by this worker. Independent review must reconstruct the
special-fibre and global conic arguments before this claim is promoted.
