# R4 source admission and marked smoothing pivot

AUTHOR-LEVEL discovery and scoped obstruction; fresh independent Luna review required.
Consumer exclusively `COVERING_R4_RESIDUAL`. No integration, scheduling or prior change.

Base and HEAD at input freeze: `8d79d4c75b1371c08145689836c485408e20c8ab`.
Assigned capsule SHA-256: `da76fd2ac14f78227c0e9a0837394f2c685de1f52e57b3bf9550ee32cb2b4872`.
Exact scoped input patch SHA-256: `cf12007c9e2d87841f35ed14f8e7ecc6f2b598393540fa3e839f04df0f865675`.
The patch compares the base blobs (empty for absent files) with frozen input bytes,
using `git diff --no-index --binary` in the input order recorded below.
Snapshots, patch and manifest are under `/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-2/source-pivot`.
The initial capsule is separately frozen; shared state is concurrently edited by its owner.

## Frontier and result

MODE: DISCOVER / FALSIFY. Terminal consumer: discharge actual higher-residue
sources, here only its `(e,f)=(3,2)` sector. Established inputs are the scoped
C3 theorem, the pending tangent-smoothing result, and the conditional excluded
six-passport family. No fresh composition review or parent closure is claimed.

Two precise obstructions and a new marked monodromy condition emerge:

1. The actual `(3,2)` source class is closed under Keller postcomposition.
   If it is nonempty, its field degrees are unbounded. A uniform degree-eleven
   admission theorem is therefore already an exclusion theorem in strength.
   A viable admission repair must instead use a **minimal actual source** and
   prove a genuine descent or a complete marked-family producer.
2. Two missing `A_5` smoothing regions at different levels of a polynomial
   submersion on the unchanged affine plane need not have independent handle
   subspaces. An exact example below has generic genus three, while each
   region has genus two. Its complete seven-end ledger and source volume are
   explicit; they distinguish it from the actual C3 marked geometry.
3. At one common level, C3 supplies more than genus: synchronized compact
   handle monodromy and a cyclic permutation of the omitted punctures force
   the **squared cyclotomic factor** (M) below on affine-fibre homology.
   No global source/infinity upper bound for that factor is proved here.

All mathematics in this packet is AUTHOR-LEVEL. The finite oracle verifies
explicit controls; it does not certify the uniform geometric arguments.

## 1. Postcomposition preserves the actual residue-two prime

**Lemma.** Let an actual Keller map `F` have a missing prime `E` with
`(e,f)=(3,2)` and image normalization `D^nu=A1`. For any polynomial Keller
map `G` of the target plane, the *same* divisor embeds in the finite
normalizer of `G o F`, remains missing, and still has `(e,f)=(3,2)`.
Its selected finite branch germs have the same analytic types.

First, any etale polynomial `G` maps an A1-normalized polynomial curve `D`
birationally onto its image. Indeed the parametrization `A1 -> G(D)` is
finite: any nonconstant coordinate polynomial makes its parameter integral.
The image normalization is A1: its smooth completion is rational (dominated
by P1) and has only one point at infinity. The induced map of normalizations
is therefore a polynomial `h:A1 -> A1`. At every finite parameter, the
analytic local isomorphism G carries the selected branch and its normalized
parameter isomorphically to the image branch. Thus h is unramified everywhere
on A1, including parameters of cusps or collisions. In characteristic zero
its derivative has no zero, so h has degree one. Distinct branches may still
collide; neither injectivity of the plane curve map nor properness of G on
its entire plane is inferred.

Write `Y` and `Y_G` for the full finite normalizers of F and G o F in the
same source field. Their rings satisfy `A_G subset A`: integrality over
`C[G(F)]` implies integrality over `C[F]`. Thus `Y -> Y_G` is a birational
morphism. It is quasi-finite because `G o pi:Y -> A2` is quasi-finite.
Zariski's main theorem, with normal target, makes it an open immersion.
It agrees with the original source open `U=A2`; no point of E becomes a
point of U. Etaleness of G preserves the transverse index e. The preceding
normalization argument preserves f. This proves the lemma without replacing
U, the field, or the prime by an abstract covering action.

Apply it to `G=F^(n-1)`. The field degree is `mu^n`, the prime still has
`(3,2)`, and its selected cusp multiplicity m is unchanged. Consequently

    existence of one actual (3,2) source => unbounded degrees in this class.

This is a conditional source construction, **not a counterexample to JC2**.
It falsifies an attempt to treat a universal finite-degree bound as an easy
classification reduction; if established, such a bound itself proves the
class empty. It does not forbid a theorem about a minimal-degree source.

**Exact admission premise still missing.** Choose a least-degree actual
counterexample within this sector. One must prove that this same map admits
an affine target frame satisfying *all* of: `mu=11`; globally
`D:v^2=u^3`; exhaustive missing primes `E(3,2),E'(2,1)` with the recorded
finite marks; partner normalization of u-degree four; generic u-profile
`(0,3)`; and the actual three-polar/residue-extension/five-horizontal adapter.
C3 gives `mu>=11`, a local cusp, and per-component marks; these are not the
opposite inequality, the global cusp equation, or rational three-polar
admission. Budget saturation only becomes usable after its saturation
premise is proved. The old six-passport suffix then applies conditionally.
No smaller source is produced merely by factoring a residue map or changing
a curve normalization: descent must give polynomial maps on A2, constant
nonzero Jacobian, smaller field degree, and a surviving `(3,2)` prime.

## 2. Exact affine-plane control defeats cross-level independence

On the original affine plane set

    a=x(x-1),     p=x+a^2 y^6.

This is a submersion: `p_y=6a^2 y^5`, and at either `a=0` or `y=0` we have
`p_x=1`. Its only finite exceptional levels are 0 and 1. Away from them the
following marked cyclic covers have distinct branch locations and give a
smooth compact family with its punctures retained.

For generic t its completion C_t is the normalization of

    y^6=(t-x)/(x^2(x-1)^2).

The zero at x=t has order one, so this cover is connected. The complete
projection/end ledger is below. Its indices are **x-projection indices**,
not normal indices of a Keller map.

| x-place | number of points | projection index | ord(y) | in the affine p-fibre? |
|---|---:|---:|---:|---|
| 0 | 2 | 3 | -1 | omitted |
| 1 | 2 | 3 | -1 | omitted |
| t | 1 | 6 | 1 | retained |
| infinity | 3 | 2 | 1 | omitted |

Riemann--Hurwitz gives `2g-2=-12+8+5+3=4`: g=3, with seven punctures and
`dim H1(p^-1(t))=12`. This is an exact cover of an actual polynomial fibre,
not a manufactured monodromy tuple.

To see the two missing singularities, glue the chart

    Z: x(x-1)=w v^3,       y=1/v,       p=x+w^2

to A2 along `v!=0`. Near `x=c in {0,1},v=w=0`, Z is smooth because
`2x-1!=0`. Its added divisors are `E_c: v=0,x=c`, each an A1 parametrized
by w. Solving x analytically, the germ of `p-c` is

    w^2 +/- w v^3 + terms of weight >6,  wt(w)=3, wt(v)=1.

The critical w-section starts `w=-(+/-)v^3/2`; substitution gives
`-v^6/4+O(v^12)`. Analytic completion of the square proves the exact A5 type.
Each local Milnor fibre has genus two. Removing its finite intersections
with E_c leaves its genus unchanged, so its four-dimensional symplectic
handle space injects into the completed nearby *original* p-fibre.
Transport from the two levels to a common generic fibre produces two such
subspaces of a six-dimensional symplectic space. Their intersection has
dimension at least two. They cannot be independent. No choice of transport
can overcome this dimension obstruction. Contractibility of A2 does not
repair it; these cycles disappear through the boundary, not critical points
inside A2.

**Precisely what this control lacks.** Here `ord_(w=0)(p|E_c-c)=2` and

    dx wedge dy = -v/(2x-1) dw wedge dv.

The original-plane volume has order **one** on E_c. Actual C3 at m=2 has
`tangent-coordinate order 6` on E and source-volume order **two** there,
since `dP wedge dQ=kappa dx wedge dy` and the normal index is three.
The control has the A5 handles, an unchanged A2, two disjoint added A1's,
and complete infinity data, but has neither those joint marks nor a Keller
mate. It therefore defeats unmarked/cross-level topology only.

Its missing mate has an exact independent certificate. The Gelfand--Leray
form on C_t is `eta=-dx/p_y=-y dx/[6(t-x)]`. Its orders at the four rows
of the table are respectively `1,1,0,0`, so it is a nonzero holomorphic
one-form on the entire compact genus-three curve (zero divisor degree four).
A polynomial mate q would give `dq=kappa eta` on the fibre. A meromorphic
function with holomorphic differential on a compact curve is constant,
which is impossible here. This is an actual source-volume obstruction,
not a nonconstant-J assertion about a chosen arbitrary companion.
