# Fixed quartic core and the first-E6 specialization kernel

21 September 2026. REPAIR / AUTHOR-PROOF; fresh independent review required.
Scratch only: no repository edits, Git mutations, or status promotion.

Frozen candidate: `/tmp/astra-general-first-e6-geometry.md`, SHA256
`382294a17197a323dfdba5e3a1f18bb600e55681f8234165eb4ded4ae407b2c6`.
Frozen review: `/tmp/luna-review-general-e6-root.md`, SHA256
`58ba738a12dde384cb0dc815b0e52c499cf4a50787df076a360a184a9dfee868`.
The initial research HEAD was `0faa01453f6502376867d4449c5cc8a96c669129`;
the shared checkout advanced to `6b565270cc71e915e473640518ef2be9dc05d4c8`.
This packet replaces only the local-topology passage in candidate §3.
Candidate §4 remains conditional on the literal degree-five seed. Nothing
here concerns candidate §5 or its independent peripheral review.

## 1. Contract and the necessary boundary convention

Let f be a complex polynomial, normalized by lawful nonzero scalings to

    f(z)=z^4+O(z^5),

and suppose the other roots of f are simple and nonzero. Put
`f_eta=f+eta z^2`, and let D_eta be the discriminant of
`f_eta(z)+az+b`. In the intended application this is the first-E6 fibre;
the stated root condition follows from absence of another multiple root
at its distinguished target point. Write UConf_k(V) for unordered
configurations of k distinct points in V.

Explicitly, if the original quartic coefficient is c4!=0, divide f,a,b,
and eta by c4. The inverse coordinate change multiplies a,b,eta by c4,
and multiplication of the fibre polynomial by 1/c4 leaves every root
unchanged. No root marking is lost in the normalization.

There are a fixed small bidisc U in (a,b), a fixed root disc Delta_r,
and eta_0>0 such that, for every 0<|eta|<=eta_0:

1. D_eta in U has exactly two ordinary cusps and one ordinary node.
2. The literal four-small-root map
   `nu_eta: U\D_eta -> UConf_4(Delta_r)` induces an isomorphism to B4.
3. The boundary collars of (U,D_0) and (U,D_eta) admit compatible pair
   trivializations, with a homotopy of their literal four-root maps.
4. With those markings, `ell=(nu_0)_*: pi1(U\D_0)->B4` is onto, and
   `q=(nu_eta)_*^(-1) ell` respects both boundary inclusions.

The sole non-elementary group input is the already established **literal**
ordinary-quartic root isomorphism for `w^4+w^2+Aw+B` from C/79 and its
review chain. An abstract B4 presentation is insufficient. Everything
needed to restrict that theorem to the chosen finite core is proved below.

Boundary precision matters. D intersects the a-face in a transverse link;
it avoids the b-face. Thus the entire parameter boundary does not miss D.
Moreover, an isotopy literally equal to the identity on an *unidentified*
collar cannot carry its moving D-intersection to a different one. Here
"collar-fixed" means: first trivialize the collar pair, then construct the
remaining pair isotopy relative to that fixed collar. The root-map homotopy
restricts to the same chosen collar homotopy. This is the relative diagram
needed for gluing; no pointwise constancy of varying polynomial roots is
asserted.

## 2. An elementary projection-core fact

Suppose a curve in `Delta_R x Delta_S` has d distinct punctures in every
vertical fibre over an annulus `r<=|a|<=R`, with no projection exception
there, and all these punctures lie in a smaller b-disc. Then projection
annulus removal induces a homotopy equivalence of complements.

Here is an explicit construction. Move a radially to the circle |a|=r,
fixing |a|<=r. The d punctures move without collision. Lift their velocities
to a vector field on the b-disc by disjoint small neighbourhoods and bump
functions, zero near its boundary. Sum over the punctures, so no global
labelling is required. The compact annulus gives a positive minimum
separation. Integrating along each radial segment and stopping at |a|=r
gives a deformation retraction of pairs; its restriction is a deformation
retraction of complements. It fixes a chosen inner collar when the
compression starts just outside that collar. Harmless collar adjustments
identify the resulting radius with r.

If all punctures over the remaining a-disc lie inside |b|<s<S, remove the
outer b-annulus by radial compression supported outside their containing
disc. These constructions give actual homotopies in the original
complement. Therefore every continuously defined root map is carried by
the same homotopies, not just by an abstract group identification.

We will also use the following elementary Zariski--van Kampen consequence.
For a projection over a disc with finitely many exceptional values and a
section near the b-boundary, a generic punctured b-fibre surjects on pi1
of the total complement. Indeed, loops avoid the exceptional fibres by
general position. Over the punctured base the bundle group is generated
by its fibre group and lifted base loops. The latter become nullhomotopic
through the boundary section when the exceptional fibres are restored.
This proves the surjectivity assertion without guessing local relators.

## 3. A fixed quartic core, with quantitative separation

Choose lambda with eta=lambda^2, and set

    z=lambda w,  a=lambda^3 A,  b=lambda^4 B,
    F_lambda(w)=lambda^(-4) f(lambda w)+w^2
               =w^4+w^2+E_lambda(w),
    P_lambda(w;A,B)=F_lambda(w)+Aw+B.

The formula extends holomorphically to lambda=0, with E_0=0. All its
w-derivatives converge uniformly on fixed discs. Fix once and for all

    K={|A|<=10, |B|<=100},       root circle |w|=4.

For sufficiently small |lambda|, arrange
`|E_lambda|,|E_lambda'|,|E_lambda''|<=1` on |w|<=4; shrink further below
for the ordinary charts. Uniformly on K, Rouché on |w|=4 gives exactly
four roots, because

    |w^2+Aw+B+E_lambda| <= 16+40+100+1=157 < 256.

For `F_lambda'(w)+A`, Rouché on |w|=2 and |w|=4 gives exactly three
roots in each disc: respectively `4+10+1<32` and `8+10+1<256`.
Thus every critical point relevant to the four small roots is in |w|<2.
Its discriminant coordinate satisfies

    B=w F_lambda'(w)-F_lambda(w)
     =3w^4+w^2+w E_lambda'(w)-E_lambda(w),
    |B|<48+4+2+1=55.

Consequently the discriminant misses the full collar |B|>=75; neither
roots nor critical values can cross the indicated root or fibre boundaries.

For completeness, the ordinary singularities and their isolation follow
from equations, not a singularity count. At lambda=0 the cusp parameters
are `w=+/- i/sqrt(6)`, with `A=-(4/3)w` and `B=-1/12`.
They persist as two simple zeros of F_lambda'', hence as ordinary cusps.
For two distinct critical parameters t,u put s=t+u and p=tu and define

    T1=(F_lambda'(t)-F_lambda'(u))/(t-u),
    T2=[(F_lambda(t)-F_lambda(u))/(t-u)
        -(F_lambda'(t)+F_lambda'(u))/2]/(t-u)^2.

Both extend holomorphically across t=u. Equal critical values at equal A
are equivalent, for t!=u, to T1=T2=0. At lambda=0 they are exactly

    T1=4(s^2-p)+2,          T2=-s.

Their unique unordered solution is (s,p)=(0,1/2); the Jacobian determinant
in (s,p) is -4. Its two parameters `+/- i/sqrt(2)` are distinct and have
different tangent slopes -t,-u. This gives the ordinary node (A,B)=(0,1/4).
On the compact set |t|,|u|<=2, uniform convergence of the divided
differences excludes other solutions: away from that unordered pair the
two limiting functions have no common zero, including on the diagonal.
The implicit-function theorem supplies exactly one nearby unordered pair.
There are no other cusp parameters, by Rouché for F_lambda'' on |w|=2.
After shrinking |lambda| uniformly, the three exceptional A-values are
distinct and lie in |A|<1. In particular the A-face |A|=10 is regular.

The standard node and cusp product charts used in C/79 can also be read
directly here. At a node the two smooth branches have independent tangent
directions, so their local equations are coordinates. At a cusp, translating
its parameter and target gives X=v^2 and
`Y=E(X,lambda)+v^3 C(X,lambda)`, with C a unit; replacing Y by
`(Y-E)/C` gives the exact fixed cusp. These are parameter-dependent
ambient charts. They supply the required local products, not only jets.

## 4. Compact pair isotopy and its literal root homotopy

The preceding charts cover the singular sections of the compact family in
K. Away from them the curve is relatively smooth. At the A-face its
projection is a submersion, so local sheets B_j(A,lambda) allow a horizontal
parameter lift with A fixed. At the B-face the curve is absent. Corners
therefore cause no difficulty; they may equally be rounded inside the
divisor-free B-collar.

First choose these lifts on a collar of the boundary. Patch by a partition
of unity, keeping them tangent to the boundary, and integrate along the
straight lambda-segments. This gives a specified collar trivialization
Psi_lambda. Extend its horizontal field into K using the ordinary product
charts and a partition of unity that leaves it unchanged on a smaller
collar. All lifts project to the same parameter vector and preserve the
curve strata, so their patched field does too. Compactness gives the flow
for the whole segment. It gives diffeomorphisms of pairs

    Phi_lambda: (K,D_0^quartic) -> (K,D_lambda^core)

that agree with Psi_lambda on the chosen collar. After collar straightening
the remaining isotopy is the identity there: extend just the collar's
ambient vector field by a cutoff to an ambient S_lambda; then
`S_lambda^(-1) Phi_lambda` is the identity on the smaller collar and
identifies D_0^quartic with `S_lambda^(-1) D_lambda^core`.
Uniqueness of the flow, also
on the singular sections, prevents a smooth curve stratum from reaching
a singular section in finite time. Thus this is an isotopy of the entire
embedded pair.

Define rho_lambda to be the four roots of P_lambda in |w|<4. For x in
`K\D_0^quartic` the formula

    H(s,x)=rho_(s lambda)(Phi_(s lambda)(x)),  0<=s<=1,

is a continuous homotopy in UConf_4(Delta_4). It is defined on the whole
complement, and its restriction to the collar is precisely the homotopy
coming from Psi. Transport the root-space basepoint along H(s,x_*).
Then the induced root homomorphisms commute exactly, rather than up to
unrecorded independent conjugacies. This is the promised simultaneous
pair/root-map identification in the relative homotopy category.

A strict relative representative can also be given explicitly. On the
straightened complement choose a continuous cutoff chi, zero on the fixed
collar and one outside a slightly larger collar. Then
`H_hat(s,x)=H(s chi(x),x)` is stationary on the fixed collar. Its endpoint
is homotopic to the literal endpoint H(1,x) by
`H(chi(x)+u(1-chi(x)),x)`. On the collar this endpoint correction is
exactly the prescribed original root homotopy H(u,x). Thus strict relative
representatives lose no literal marking and add no unrecorded boundary
conjugacy. They do not assert that the original roots themselves are fixed.

Finally the inclusion of the quartic core in the complete affine quartic
complement induces a pi1 isomorphism. All projection exceptions of the
quartic are the three values just found, in |A|<1. Given any compact loop
or nullhomotopy in its affine complement, enclose it in a sufficiently
large bidisc whose B-radius contains every critical value for its bounded
A-disc. The construction in §2 compresses first to |A|<=10, then to
|B|<=100. Applying this to loops proves surjectivity, and applying it to
nullhomotopies proves injectivity. The homotopies are in the complement,
so the root marking is the literal marking throughout.

The ordinary-quartic input now proves that rho_0 on K is an isomorphism
on pi1. Its squarefree-H hypothesis holds literally: for w^4+w^2,
`q(t,w)=w^2+2tw+3t^2+1` and
`H(t)=(12t^2+2)(-8t^2-4)` has four distinct roots. Inclusion of a root
disc into C induces the usual B4 isomorphism
(radial embeddings give inverse homotopies on configuration spaces).
The preceding pair/root homotopy therefore proves the same statement for
rho_lambda on this **fixed** K, uniformly for small |lambda|.

## 5. A fixed original bidisc and the region outside the shrinking core

Shrink r>0 until, on |z|<=r,

    |f(z)-z^4| <= |z|^4/16,
    |f'(z)-4z^3| <= |z|^3/16.

Put `alpha=r^3/16`, `beta=r^4/8`, and
`U={|a|<=alpha, |b|<=beta}`. Shrink r further so all other polynomial
roots remain simple in disjoint discs outside Delta_r for parameters in
a neighbourhood of U and eta=0. This is possible by the implicit-function
theorem at the finitely many simple nonzero roots of f. The same remains
true for all sufficiently small eta.

For |eta|<=r^2/64, the perturbing terms on |z|=r have total size at most

    (1/16+1/64+1/16+1/8)r^4 = (17/64)r^4 < r^4.

Thus the polynomial has exactly four roots in Delta_r over all of U.
For its z-derivative, Rouché on |z|=r/3 gives exactly three zeros there:

    1/432 + 1/96 + 1/16 < 4/27.

Rouché on |z|=r also gives exactly three, so no relevant critical point
lies between these circles. Every discriminant b-coordinate then satisfies

    |b| <= (3+1/8)(r/3)^4 + (r^2/64)(r/3)^2
          = (25/648+1/576)r^4 < r^4/16 = beta/2.

Hence the b-face has a fixed divisor-free collar, and a generic fibre has
exactly three punctures counted by the three critical points.

We next exclude **every** extra projection event between the small core
and this fixed boundary. Let

    q_eta(t,z)=[f_eta(z)-f_eta(t)-f_eta'(t)(z-t)]/(z-t)^2.

At eta=0, f'' has order two at t=0. Also `disc_z q_0(t,z)` has order
two there: its two small roots are
`z=(-1 +/- i sqrt(2))t+O(t^2)`, while its remaining roots are distinct,
nonzero, and mutually separated. The discriminant is therefore t^2 times
a nonzero unit. Choose r so these two functions have no other zero in
|t|<=r. Uniform Rouché on the **fixed** circle |t|=r gives exactly two
zeros of f_eta'' and two zeros of disc_z q_eta for all sufficiently small
|eta|. This assertion includes every 0<|eta|<=eta_0, after one choice
of eta_0; it is not a pointwise asymptotic assertion.

All exceptional projections of the three local punctures arise either
from f_eta''=0 or from two distinct critical parameters with equal critical
value. The latter make q_eta(t,z) have a repeated root at the other
parameter, hence make its z-discriminant vanish. There is no escape through
the root boundary, by the bounds above. The fixed quartic core of §§3--4
already supplies the two cusp parameters and both parameters of its one
node. For small lambda these are in |t|<r/3. They exhaust the two Rouché
counts. Thus there is no further local projection event outside that core.

There is also a uniform quantitative separation throughout the annulus,
in the necessary scaled sense. Set `rho=|a|^(1/3)`, `theta=a/|a|`, and
`xi=eta/rho^2`. If |a|>=10|lambda|^3, then `|xi|<=10^(-2/3)<1/4`.
After z=rho u, the critical-point problem converges uniformly, with all
derivatives, to that for `u^4+xi u^2+theta u`, on the compact parameter
set `|theta|=1, |xi|<=1/4`. Its three critical points are in |u|<1.
A repeated critical point would require `27 theta^2+8 xi^3=0`, which
is impossible since `8|xi|^3<=1/8<27`. Equality of two distinct critical
values forces theta=0: the same T1,T2 calculation gives s=0,p=xi/2,
and hence their common derivative is zero. This too is impossible.

The three unordered critical points and their three critical values thus
have positive minimum pairwise separations on that compact parameter set.
Reducing r uniformly makes the higher terms of f preserve half those
minima. Consequently there is a constant c>0, independent of eta and a,
such that distinct local discriminant punctures satisfy

    |b_i(a,eta)-b_j(a,eta)| >= c |a|^(4/3)

on the whole intervening annulus. This is the uniform projection separation
for its horizontal lifts. An eta-independent positive *unscaled* lower
bound near the shrinking core would be false and is not required.

Shrink lambda_0 once more so

    10|lambda|^3<alpha,  100|lambda|^4<beta,  4|lambda|<r.

The scaled copy
`K_lambda={|a|<=10|lambda|^3, |b|<=100|lambda|^4}` is inside U; the
complex scalings a=lambda^3 A, b=lambda^4 B identify it with K. Its three
projection events have |a|<|lambda|^3. Over the entire intervening annulus
`10|lambda|^3<=|a|<=alpha`, the three punctures are distinct and lie in
|b|<beta/2. Apply §2 to compress that annulus. Over the resulting small
a-disc, the bound |B|<55 places every puncture in
`|b|<55|lambda|^4`; now compress the b-annulus to radius 100|lambda|^4.
This proves that

    K_lambda\D_eta -> U\D_eta

is a homotopy equivalence. During these homotopies all four roots stay in
the same fixed Delta_r. On K_lambda their root map is exactly rho_lambda
followed by scaling w by lambda and inclusion of the smaller root disc.
Both root-disc maps induce B4 isomorphisms. Section 4 therefore proves

    (nu_eta)_*: pi1(U\D_eta) -> B4 is an isomorphism.       (L)

This is the actual nearby local root isomorphism, including its inclusion
and root markings. No conclusion about this group was inferred merely
from the numbers of cusps and nodes.

## 6. The common outer collar and local quotient map

At eta=0 the only local projection event is a=0. For sufficiently small
eta all events lie in the interior just described. On a fixed collar of
the a-face the three punctures consequently remain distinct and smooth
through eta=0. Their local equations b_j(a,eta) give horizontal lifts with
a fixed. On the b-face D is absent. The boundary construction in §4,
now applied to f_eta on this **outer** collar, therefore gives a pair
trivialization C_0 -> C_eta over the whole small eta-disc, including zero.
Here C_eta denotes the collar complement. It may fix a chosen basepoint
in the divisor-free part of the b-face.

The actual four roots over this total collar complement stay in Delta_r.
Their continuous variation supplies a homotopy from nu_0 to nu_eta after
the collar identification. Use its basepoint path to identify the two B4
targets. Thus, writing j_i for the inclusions of the common C,

    (nu_0)_* (j_0)_* = (nu_eta)_* (j_eta)_*.             (C)

Take a generic b-fibre over |a|=alpha, which lies in C; push it slightly
inward if using open domains. The collar construction preserves this
a-value. By §2 its pi1 maps onto L_eta=pi1(U\D_eta). Equation (L) and
the boundary root homotopy show that its image under nu_0 is all B4.
Consequently ell=(nu_0)_* is onto. Define

    q=(nu_eta)_*^(-1) ell: L_0 -> L_eta.

This is a surjection with `ker(q)=ker(ell)`. Equation (C) and injectivity
of (nu_eta)_* give the exact boundary compatibility

    q (j_0)_* = (j_eta)_*.                              (B)

This constructs the local specialization homomorphism with its actual
marking. No claim that the E6 and nearby embedded pairs are isotopic is
made or needed. The E6 local complement is also generated by its three
generic-fibre meridians, by the same §2 argument with exceptional set {0}.

## 7. Global van Kampen identity, with all maps specified

Now impose the candidate's global hypothesis: f belongs to S_n, so outside
the single E6 neighbourhood its affine singularities are the separated
ordinary nodes/cusps, and its projective infinity pair has the reviewed
fixed analytic chart. Those charts give a trivialization of the compact
outside pair over small eta, including eta=0. Choose its horizontal field
to agree with the already chosen collar field; a partition of unity equal
to one on a smaller collar preserves this prescribed agreement.

Let O be the resulting common outside complement, C the common connected
collar complement, and A=pi1(O), H=pi1(C). Slightly thicken the two pieces
for the open-cover version of van Kampen. With one basepoint and its
recorded transport, it gives categorical group pushouts

    G_0   = A *_(H) L_0,
    G_eta = A *_(H) L_eta.

No injectivity of a boundary homomorphism is assumed. Identity on A and
the quotient q on L_0 respect the H-maps by (B). They induce a surjection
`sp:G_0->G_eta`. A group pushout with one factor replaced by its quotient
is the quotient by the normal closure of that factor's kernel: this
follows immediately either from the universal property or from adjoining
the kernel relators to a pushout presentation. Therefore

    ker(sp)=<< image(ker ell -> G_0) >>_(G_0).          (VK)

This is exactly candidate §3, equation (6).

It is compatible with the complete n-root maps, not just four-root maps.
On U the other n-4 roots are single-valued simple holomorphic functions
in disjoint discs outside Delta_r; they contract there to fixed strands.
On the common outside the full root maps are homotopic along the pair
trivialization. Consequently, after the same basepoint transport, the
full root homomorphisms satisfy `nu_0^global=nu_eta^global o sp`.

Finally ker ell is finitely normally generated. The three fibre meridians
generate L_0, and their images generate B4. Choose a finite presentation
of B4 on those three images (Tietze transformations from an ordinary
finite presentation give one). Images in L_0 of its finitely many relators
normally generate ker ell. The meridians themselves are not kernel
generators: their root images are nontrivial half twists. The finite set
required by candidate §4 consists of these relator words.

## 8. Scope, evidence and continuation

MODE / RESULT: REPAIR / author proof of the fixed-core lemma and (VK).

CLAIM AND SCOPE: for every sufficiently small nonzero complex eta, the
actual nearby four-root map is an isomorphism and the actual boundary
homomorphisms yield (VK). All choices are uniform after one eta_0 is fixed.
Different square-root choices only change the chosen identifications;
the result uses the recorded paths and never mixes independent conjugacies.

ESTABLISHED INPUTS: the literal ordinary-quartic root theorem and the
ordinary finite/infinity product charts of C/79 and their review chain.
C/79 SHA256 is
`7fab57a8065db0b3129bbbdad901c3d3dc65a8ece27d78997dc76a69b4d59ac7`;
C/82 SHA256 is
`0be9d1f82b8d7d30bbb9795eeae2070739e6406f33785eaf71e1f6c15c48f99b`.
Those hashes were unchanged at final dependency inspection, when research
HEAD was `f840fca29fa910f6100c6a5d2dc09e11290f3e2e`.
No new literature theorem is imported. The projection compression,
relative flow construction and pushout kernel calculation are proved here.

BOUNDED EXACT CHECK: an independent elimination calculation with SymPy
1.14.0 (exit 0) gave, directly from P=w^4+w^2+Aw+B,

    D=disc_w(P)=-27A^4+144A^2B-4A^2+256B^3-128B^2+16B,
    Res_B(D,partial_B D)=2^24 A^2(27A^2+8)^3.

Thus its projection exceptions agree with the separate normalization
calculation: A=0 and A^2=-8/27. Direct divided differences independently
returned `T1=4t^2+4tu+4u^2+2`, `T2=-t-u`, and
`disc_w(q)=-4(2t^2+1)`. Exact rational arithmetic gave positive margins
7/96 for the outer derivative inequality and 115/5184 for the outer
critical-value inequality. These are algebra checks only; no repository
gate, Lean build, CI, or topological verifier was run or claimed.

FIRST GAP: none identified in this author repair; independent review is
still required. In particular a finite symbolic check cannot verify the
relative topology or substitute for that review.

SURVIVING CONDITIONAL SUFFIX: candidate §4 may consume (VK), its finite
relator-word kernel set, and the coherent root markings. Its degree-raising
claim still assumes the actual degree-five root-isomorphism seed and the
reviewed ordinary-family input. No seed, peripheral theorem, general X_b
coverage, or unrestricted JC2 completion is claimed here.

NEXT DISTINCT ACTION: fresh Luna review of this complete frozen repair,
especially the compact-to-outer-core compression, collar marking, and
the exact universal-property argument giving (VK).
