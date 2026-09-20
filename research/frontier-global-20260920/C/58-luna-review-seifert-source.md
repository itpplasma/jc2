# Independent Luna audit: Fable T3 Seifert criterion

Frozen input: `research/unblock-round-20260920/torsion/17-t3-seifert-criterion.md`
at research `main@51f49ac49749a38d2970f967e2e3f881af68dee1` (introduced at
`fc3bd314611abeba34b640a51f87077b37ead600`; unchanged blob
`7dc43bb85f37fd1c6e671e31ba02e71a8e7f4863`, SHA-256
`0325422126f5410d071094905d004d0260d933bd8ce41d5c69e6a37a1e7d259a`).
No existing review of this note was found in the formal/research review files.
Notes 11 and 12 were not used as reviewed premises.

## Verdict

VERDICT: FAIL WITH SCOPE

REVIEWED SCOPE: Section 2's source-end-to-filling bridge, including the
one-place hypotheses on missing components, the assertion that the target
truncation is a disc with the zero framing of the torus-knot longitude, and
the determinant/lattice normalization by the peripheral orbit size. Section
3's Seifert conclusion was checked only conditionally on a genuine closed
Seifert filling.

## First bad bridge

FIRST BAD BRIDGE:

```text
E_j has one place at infinity
    => D_j = E_j cap B^4 is a smooth disc,
and consequently its image F(D_j) = h cap B^4 is a disc.
```

One place at infinity counts ends of the normalization. It does not imply
smoothness of `E_j`, genus zero of `E_j` (unless that is separately supplied),
an embedded realization in the normal surface, or transversality to the
chosen ball. Even the stronger available source-side fact
`Etilde_j ~= A^1` does not remove finite singularities of `E_j`: the
normalization can identify two finite points (a nodal rational curve), and
the compact truncation then is not a disc as an embedded/topological surface.
The framework's phrase “affine rational curve” and the later normalization
result therefore cannot silently be replaced by “smooth embedded affine
line.” A smooth one-place elliptic curve already disproves the bare
implication; a nodal rational curve disproves it even after granting
normalization `A^1`.

This is not a merely hypothetical issue in the reviewed scope. The dual of
the graph used by the note is explicitly described in note 07 as having
affine cusps and a node (the `(3,4)` control has two cusps and one node).
Thus one-place-at-infinity does not put the missing component into the
`p_j >= 2` graph-manifold case only: a one-ended component with finite nodes
or other singularities also has a non-solid-torus neighborhood.

## Second unsupported bridge: the target framing

`F(D_j) = h cap B^4` is not a disc for the same reason. Its normalization
may be a disc, but the image is a singular curve. At a node two interior
points are identified; at a cusp the image is not locally a smooth/locally
flat surface. A regular neighborhood of the singular curve is therefore not
in general a solid torus. In particular, the affine singularities of the
dual-of-graph `h` are inside every sufficiently large ball used to define
the link at infinity.

The boundary `K=T(k-1,k)` has a zero-framed longitude `lambda_K` defined by
an embedded Seifert surface. The singular rational normalization of `h cap
B^4` is not such a surface. For `k>2`, the nontrivial torus knot also cannot
be the boundary of a smooth embedded disc in `B^4`; the algebraic curve is a
singular disc map/quotient instead. Its normal push-off can acquire local
node/cusp (and ramification) twists. Hence the sentence “that framing is the
lift of the 0-framed longitude” is unproved and generally has no reason to
be true.

When a finite singularity is resolved, the missing component contributes a
plumbing piece and a source-labelled normal framing. The slope need not be
the pure lift `c_l lambda_K`; write it, after fixing the target basis, as

```text
s_O = a_O mu_K + c_l lambda_K.
```

The integer `a_O` is precisely the missing framing/twist information (and a
singular missing divisor may not admit a single solid-torus slope at all).
The note sets `a_O=0` without a source or resolution argument.

## What the lattice calculation does and does not establish

The division by `|O|` is correct as a conditional covering-lattice
calculation. Let

```text
Lambda_O = { (a,b) in Z^2 : rho(sigma^a lambda_K^b) fixes a chosen sheet in O }.
```

Then `[Z^2:Lambda_O]=|O|`. If the lifted regular fibre is
`f_O=c_f((k-1)k,1)` and the actual filling slope is `s_O=(a_O,c_l)`,
their intersection on the covering torus is

```text
q_O = |det(f_O,s_O)|/|O|
    = c_f * |(k-1)k*c_l - a_O|/|O|.
```

The displayed formula in Section 2 is the special case `a_O=0`; it is not
validated by the orbit computation. The script `t3_seifert.g` computes this
special-case arithmetic, not the source framing or the existence of the
solid-torus cap.

The retained calculation itself is sound under its stated local input. If
`sigma` fixes all sheets of `O`, transitivity of the full action gives
`|O|=c_f=N` and
`Lambda_O=< (1,0),(0,N) >`. Thus the lifted meridian `(1,0)` and fibre
`N((k-1)k,1)` have intersection `N/N=1`, so that local filling is regular.
This does not identify which fixed sheets are actually retained, nor does it
repair missing fillings.

## Retained-label scope issue

The note takes `R=Fix(rho(sigma))` as a maximal retained set. The source
passport only gives `R_actual` as a source-labelled subset: unramified
missing components can also have meridian-fixed sheets. Filling every fixed
sheet is not a monotone operation for the conclusion `Z_can ~= S^3`; it can
change the boundary manifold, and a fixed missing orbit needs its missing
component's (possibly non-regular) attachment. Therefore failure of the
maximal fixed-sheet Seifert model does not by itself exclude a source with a
smaller retained set. A full peripheral/source label is required before the
conditional calculation can be applied.

## Replacement argument

There are two honest repairs, neither available from the note's hypotheses.

1. **Narrow Seifert repair.** Add as explicit hypotheses, for every missing
   orbit, that the corresponding component is smooth in the chosen compact
   model, its truncation is a properly embedded transverse disc, the target
   attachment is a solid torus, and the boundary framing pulls back to the
   target zero framing (`a_O=0`). Also use the actual retained/missing prime
   labels, not `Fix(sigma)` alone. Under these hypotheses Section 2's
   fillings and its determinant formula are valid.

2. **General source repair.** Resolve the target curve and the normalization
   simultaneously, mark the full inverse image of the missing divisor,
   retain the actual normal-disc pieces, and compute the boundary plumbing
   and slopes from the resolved normal bundles. This preserves a graph
   manifold, but not necessarily a Seifert manifold or one solid-torus
   filling per missing orbit. A new slope-comparison theorem would be needed
   to recover the formula in the note.

The first repair is a genuine strengthening, not a repair under the claimed
hypotheses; the second is the source-faithful replacement construction.

## Conditional suffix that survives

CONDITIONAL SUFFIX THAT SURVIVES: If one independently supplies an actual
closed oriented Seifert manifold obtained from the cover `M~` by the stated
fillings (with all source labels, solid-torus caps, and slopes verified), and
if `Z_can` is diffeomorphic to `S^3`, then its base after capping has genus
zero and at most two exceptional fibres; if there are two, their orders are
coprime. The base Euler calculation

```text
chi(filled base) = n_(k-1) + n_k - D + tbar
```

and the conditional regular-fibre determinant calculation remain valid. The
script's negative rows are therefore arithmetic evidence only for this
explicit, separately verified Seifert model.

UNNECESSARY DEPENDENCIES: No result about notes 11 or 12 is needed for this
audit. The finite-singularity and framing gap occurs before Seifert sphere
recognition; the computation cannot discharge it.

NON-CLAIMS: This audit does not refute the conditional Seifert theorem, does
not assert that every actual source has a non-Seifert end, and does not audit
the independent canonical normalization-filled-end construction.

REOPENING CONDITION: Reopen only after a source-labelled compactification or
resolution supplies (i) smooth/embedded cap data or the full plumbing for
each missing component, (ii) the actual retained subset, and (iii) an exact
comparison of each boundary slope/framing with `(mu_K,lambda_K)`. Then audit
the resulting manifold independently before using the T3 exclusions.

## Latest delta check: `34723095`

The later origin commit `34723095dedae2d3e4a4aded6605dc3c0b4bc1a7` changes the
note to blob `da696755893ba38014de07ded291534c64a21719` (SHA-256
`4a4dd80feddce4b04298e7498dea7aebec47edc29caf1e990415a21525692e23`) and adds
sections 6--8. It does not repair the first bad bridge above.

Actual smooth compactifications can have dicritical proper components that
are `P^1`, so they may supply rationality for a **resolved proper transform**.
That does not identify the contracted component `E_j` in the normal finite
model with a smooth open `P^1`, nor remove finite singularities or ambient
surface singularities. Section 6 explicitly assumes smooth affine rational
`E_j`; its assumption is not derived by the added argument. Consequently
Corollary 7.1's `E_j=A^1` conclusion remains conditional on that assumption.

There is also a separate first gap in Theorem 6.1's new incompressibility
argument. `M~_ret` is the manifold before the other missing components are
attached. A torus boundary that is incompressible in `M~_ret` can become
compressible after Dehn fillings on the other boundary tori. The elementary
control is `(pair of pants) x S^1`: all three boundary tori are initially
incompressible, but suitable fillings on two boundaries produce a solid torus,
where the remaining boundary torus compresses (a suitable final
fibre/longitude filling can even produce `S^3`). Thus “incompressible on both
sides” for the single
`Z_j`/`M~_ret` split does not survive arbitrary other missing fillings. The
same issue affects the `p_j=2` self-identification case. Sections 6--8 therefore
do not establish that a multi-component `Z_can` cannot be `S^3`; a simultaneous
graph-of-groups/filling-stability proof is required.
