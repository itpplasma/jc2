# Logarithmic canonical sections on the original plane

22 September 2026. Author: Astra Max, `unrestricted_producer_strategy_max`.
Writing base: `c0543bc10febd93180a422ae7bdc968cfc4346c0`.
**AUTHOR-PROOF; independent review required.**

This handoff is for the worker seeking an unrestricted producer from the
reviewed polar-section family. The proposed producer is one relative
logarithmic dualizing section nonzero everywhere on the original plane.
Such a section would contradict the polynomial mate in every genus.
The construction reaches a finite module generating the source cotangent
line, but the upgrade to one such section fails as an abstract algebraic
implication, even with independence on every fibre. No new genus class
or historical novelty is claimed.

## 1. The universal carrier

Let `(u,v)` be any polynomial target-coordinate transform of an original
plane Keller pair on `X=Spec S`, `S=C[x,y]`. Set

    du wedge dv=kappa dx wedge dy,             kappa in C*,
    L=C(x,y),    B=C[u],    K=C(u).

Normalize `A1_U x P1_V` in this same field, obtaining
`rho:Z -> A1_U x P1_V`, and put `f=pr_U rho`. Its finite V-chart is
the entire actual finite normalizer `Y`, containing the specified `X`.
Let `D` be the reduced inverse image of V-infinity. Its points count
mate-polar ends, rather than all punctures of a source fibre.

The reviewed complete-support and exterior-cover arguments give `k>=1`
disjoint sections comprising `D`, with `f` smooth near them. The family
is projective and flat, its generic fibre is smooth and geometrically
integral of genus `g`, and every fibre component meets both `X` and `D`.
Their arbitrary-genus use is justified below. The inputs are the
[source proof](../two-polar-source-sections/continuation-max.md) and its
[review](../two-polar-source-sections/review-source-astra/review.md),
together with the [directional proof](../universal-two-map-geometry-max/01-directional-ramification-bound.md)
and its [review](../universal-two-map-geometry-max/review-astra/review.md).
No conic presentation or singular-fibre classification is imported.

The attempted unrestricted implication is

    noninvertible original source
      => for some polynomial target coordinate u,
         H0(Z,omega_(Z/A1)(D)) contains a section
         nonzero everywhere on X.                         (P)

The original carrier is retained for every direction, without a genus
or degree bound. Section 3 gives the consumer. The first checkpoint
is whether generation of the cotangent line by all the sections already
produces (P). Section 4 gives an exact negative answer to that checkpoint.

## 2. A module in every genus

**Theorem.** Put `r=g+k-1` and assume `r>0`. There is a finite free
`B`-submodule `M subset S` of rank `r` satisfying

    (i)   M S=S;
    (ii)  M/(u-c)M -> S/(u-c)S is injective for every c in C;
    (iii) M intersect K = {0} inside L.

In particular `M` is saturated over `B`. It is the coefficient module
of all relative logarithmic dualizing sections, under

    du wedge eta = a_eta dx wedge dy,       eta |-> a_eta.  (1)

The claim includes non-Gorenstein normalizers and singular fibres.

Every missing prime is nonvertical by the reviewed complete-support
theorem. A fibre component maps finitely onto the vertical target P1,
so meets `D`. If its finite part missed `X`, it would be a vertical
missing prime. At its generic point in `X`, `u` is a smooth parameter,
so its multiplicity is one. Normal surface local rings are
Cohen--Macaulay, and quotienting by `u-c` gives no embedded points.
Thus all fibres are reduced. Generic geometric integrality and Stein
factorization over the normal base give connected fibres. Proper flat
cohomology makes their arithmetic genus constant. None of these steps
requires `g=0`.

The finite morphism `rho` is flat: its pushforward is maximal
Cohen--Macaulay over the regular target surface, hence locally free.
Finite duality constructs `omega=omega_(Z/A1)` by

    rho_*omega = Hom(rho_*O_Z, omega_(A1 x P1/A1)).         (2)

Local freeness of the first argument makes this formula commute with
`U=c` and gives the fibre dualizing modules. The module is flat over
`B`. This is the finite-duality construction in the
[residue adapter](../two-polar-source-sections/rational-residue-triad-max.md)
and its [review](../two-polar-source-sections/review-triad-astra/review.md).
Twisting by `D` is legitimate because it is Cartier in the smooth locus.

Fix a closed fibre `C=Z_c`. It is proper, reduced, connected, and
one-dimensional, hence Cohen--Macaulay. Each component contains a mark,
so `H0(C,O_C(-D_c))=0`. Curve duality gives

    H1(C,omega_C(D_c))=0,
    h0(C,omega_C(D_c))=g+k-1=r.                          (3)

For the dimension, `omega_C(D_c)/omega_C` has length one at each
marked smooth point. Duality gives `h0(omega_C)=g`, `h1(omega_C)=1`,
so its Euler characteristic after twisting is `g-1+k`.
The precise duality inputs are
[Stacks 53.4.2--53.4.3](https://stacks.math.columbia.edu/tag/0E31);
they apply to the dualizing module without its being invertible.

Hence `E=f_*omega(D)` is locally free of rank `r`, commutes with
restriction to each fibre, and is free over `B`. For base change use
the perfect cohomology complex in
[Stacks 30.22.1](https://stacks.math.columbia.edu/tag/07VK).
Over the local PID, constant `h0=r`, zero `h1`, and zero higher fibre
cohomology exclude all nonunit elementary divisors. This proves local
freeness without a Gorenstein assumption on `Z`.

To prove generation, take a smooth point `p` of `C` outside `D_c`.
The evaluation exact sequence and duality reduce surjectivity at `p` to

    H0(C,O_C(p-D_c))=0.                                (4)

Both `p` and `D_c` are Cartier. On every component not containing `p`,
a section in (4) is a regular function vanishing at its mark, hence
is zero. If `C` is reducible, the component containing `p` meets
another component. On its normalization the section vanishes at a
preimage of that intersection and at its own mark. These are distinct
points, while the only allowed pole is simple at `p`. A nonzero
principal divisor cannot have more zeros than poles. Thus the section
is zero on that component as well.

If `C` is irreducible, a nonzero section in (4) would be a nonconstant
function regular away from `p`, with one simple pole. It defines a
finite degree-one morphism `C -> P1`; normality of P1 makes it an
isomorphism. It also requires `k=1`, since the function cannot vanish
at two distinct marks. Thus `g=0,k=1,r=0`, contrary to the assumption.
This proves (4), including irreducible singular fibres. No generation
at a non-Gorenstein point is claimed.

On `X`, the relative dualizing module is the relative cotangent line.
Wedge with the nowhere-zero `du` gives (1), identifying that line
with `O_X`. No absolute lift of `eta` is needed. The coefficients
are polynomials, and generation at every source point gives (i).
The smooth-open identification is the open-local relative-duality
construction in
[Stacks 48.28.5](https://stacks.math.columbia.edu/tag/0E2X),
followed by the smooth-curve identification in the curve duality input.

Restriction of a section to the retained open is injective. Fibrewise,
a section zero on the dense retained open of every component is zero:
a curve dualizing module is torsion-free and has no point-supported
submodule. Together with base change this proves (ii). The same density
argument injects `E` into `S`, giving `M`. Finally (ii) for every `c`
proves saturation over the PID `B`.

## 3. The pole obstruction

If `a_eta=h(u)` in `K` is nonzero, then on the complete generic curve
the Keller equality and (1) give

    eta = (h(u)/kappa) dv.                             (5)

The left side has at most simple poles at the marked points. A pole
of `v` of order `m>=1` gives a pole of `dv` of order `m+1>=2` in
characteristic zero. A nonzero member of `K` does not change that order
on the generic curve. This contradiction proves (iii).

A section nonzero everywhere on `X` would have a source-unit coefficient,
hence a nonzero constant. Therefore (P) gives the desired contradiction.
It requires neither a target-linear functional on all of `S` nor finite
generation of `S` over the target ring.

If `r=1`, property (i) forces the module generator to be a source unit,
contradicting (iii). These cases are exactly `(g,k)=(0,2)` and `(1,1)`.
This common formulation adds no class to the existing exclusions and
makes no claim about their historical novelty. If `r=0`, then
`(g,k)=(0,1)`, with the unchanged directional coordinate consumer.

## 4. A saturated source-plane countercontrol

The module properties are consistent in every rank `r>=2`. Retain
`S0=C[x,y]`, the nonsingular polynomial `u0=x`, and `B0=C[x]`. Define

    M_r = B0 y + B0 y^2 + ... + B0 y^(r-1)
          + B0 (x y^r-1).                            (6)

Comparing powers of `y` proves the displayed elements independent over
`B0`. They generate the source unit ideal, because

    (x y^(r-1)) y - (x y^r-1) = 1.                  (7)

For every `c`, the specialized polynomials

    y, y^2, ..., y^(r-1), c y^r-1

are linearly independent: the last has a nonzero constant term, while
the preceding monomials do not. Thus specialization is injective on
every fibre, and the module is saturated. However
`M_r intersect C(x)=0`. In a combination belonging to `C(x)`, its
`y^r` coefficient forces the last coefficient to vanish; each lower
power then kills its corresponding coefficient. This also proves
the assertion after localization to `C(x)`.

This improves the simpler control `x,xy-1`, whose specialization loses
independence at `x=0`. It preserves finite freeness in every surviving
rank, source nonsingularity, generation, fibrewise independence,
saturation, and avoidance of all nonzero base functions. The displayed
coefficient argument proves it for every integer `r>=2` without a cutoff.

The module in (6) is not claimed to be the logarithmic dualizing
module of a Keller normalizer. For the actual automorphism `(x,y)`,
the completion has `g=0,k=1`, and its logarithmic module is zero.
The control refutes only an argument using the derived module
properties. It is not a counterexample to (P), a realization of the
surviving geometric source, or a Keller counterexample.

Differential closure adds an unsupported hypothesis. With
`delta=Jac(x,-)=partial_y`, one has `y in M_r` and
`delta(y)=1 notin M_r`. On the actual normalizer, ramification causes
the already recorded unbounded derivative poles; stability is not an
available replacement for the missing unit section.

## 5. Dimensional test and allocation

The plane-specific step uses duality and a one-simple-pole function on
a proper curve, obtaining rank `g+k-1` and the source coefficient module.
In the exact [C3 control](../../../docs/control-normalization.md),
a one-coordinate fibre is a surface. Neither the curve rank formula
nor the proof of (4) applies. Smooth finite normalization and a polynomial
coframe cannot substitute for this step, so the control remains intact.

The module supplies information beyond the preceding canonical/trace
attempt: finite freeness over `C[u]`, independent specializations, and
generation on the whole original plane. It does not extend finite trace
duality to `S`; that separate extension is already a finiteness criterion.

MODE / RESULT: DISCOVER then FALSIFY; the all-genus source module is
constructed, and the abstract upgrade to a unit section is refuted.

FIRST GAP: prove (P), or contradict the geometric logarithmic module
using information beyond (i)--(iii). The rational residue identity
supplies additional information in its stated scope; no corresponding
arbitrary-genus identity is supplied here.

SURVIVING CONDITIONAL SUFFIX: (P) contradicts the pole order of `dv`
in every genus, and a universal producer would settle the target.
The rank-one cases coincide with existing exclusions.

ALLOCATION: More work on freeness, units, saturation, or linear
combinations alone would not pay: (6) defeats their combination in
every surviving rank. Continuation needs an explicit geometric identity
for the same module, using the mate or its marked canonical map.
No such producer, new genus restriction, canonical torsion, or literal
integrality is claimed.

## 6. Frozen dependencies

The primary Stacks statements and proofs above were read on
22 September 2026. Existing source reviews are reused at their stated
scope. The arbitrary-genus extension and basepoint argument require
a new independent audit. No author self-review, computation run, or
formal verification is asserted. Only the assigned directory was written.

SHA-256 values at writing:

    two-polar-source-sections/continuation-max.md
      ceafae0abd0a5413649285b752207e55448639631b012919891a23fe78477717
    two-polar-source-sections/review-source-astra/review.md
      a9a49d50b460c2418d65996756458be2a106856d86a6139877901b6973469629
    two-polar-source-sections/rational-residue-triad-max.md
      d17f755d65be4d4fa225700989a7aaffc0dcd36b5dc1aeebd1177cb846ce04fc
    two-polar-source-sections/review-triad-astra/review.md
      aebb6f23a8e150cfbd54a30150d765ef2f1c66c03dc03135dbb365cef0859c07
    universal-two-map-geometry-max/01-directional-ramification-bound.md
      aaf2125c0c8267ffc55cb64e2244a8b95f6cb206803ef0bdef97e4118aba3dac
    universal-two-map-geometry-max/review-astra/review.md
      3125995e4b2cc4965981daf18f093f9d926a767ab7751b61c6023d7c39953d70
    docs/control-normalization.md
      6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5
