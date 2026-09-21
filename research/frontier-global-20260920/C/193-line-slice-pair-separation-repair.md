# Independent audit: exact line-slice criterion

VERDICT: REPAIR.  The stated triple-rank condition is insufficient: it
controls concurrence but not distinct slopes.  The hypotheses `1,p in L_0`
do not repair this, because both evaluate to the same constant on every
fibre of `p-u_0`.  Adding the exact pair-separation condition repairs the
criterion and preserves the later line-slice consumer conditionally.

## REVIEWED SCOPE

Frozen source: `cd858b3d584f66cc83e59565d902218cdc825f1b`, file
`research/unblock-round-20260920/torsion/34-exact-criterion-and-single-point-
strata-theorem.md`, §1 only.  The source blob was read with `git show`; no
repository or canonical state was edited.

The reviewed claim is: for `V=ev_{ijk}(L_0)`, `W=ev_{ijk}(L)`, existence of
one `m in L_0` and `q_0 in L` whose line-slice has distinct slopes and no
three concurrent is equivalent to the linear span of the evaluations of
`L` being `C^3` for every triple.

## FIRST BAD BRIDGE

The invalid implication is

    span(ev_{ijk}(L)) = C^3 for every triple
       => one m in L_0 has pairwise distinct evaluations on all roots.

The determinant condition only handles three-line concurrence.  Distinct
slopes require, independently, that for every pair `a!=b` the difference
functional `m |-> m(xi_a)-m(xi_b)` is not identically zero on `L_0`.

## EXACT POLYNOMIAL COUNTEREXAMPLE

Take `r=3`, `s=4`,

    p(z)=z^3-z,       u_0=0,       q_*(z)=z^4,
    L_0=span_C{1, p, z(z+1)},     L=q_*+L_0.

The roots of `p-u_0` are `xi_1=-1, xi_2=0, xi_3=1`, and the members of
`L` are monic quartics.  Their evaluations are

    ev(1)       =(1,1,1),
    ev(p)       =(0,0,0),
    ev(z(z+1))  =(0,0,2),
    ev(q_*)     =(1,0,1).

Hence `V=span{(1,1,1),(0,0,1)}`, while `ev(q_*)` is outside `V`; therefore
`span(ev(L))=C^3` (the sole triple satisfies the source criterion).  But
every `m in L_0` has `m(-1)=m(0)`, so the first two slice lines always have
the same slope.  No general-position slice exists.

This satisfies the explicit polynomial hypotheses `p` monic,
`p-u_0` squarefree, `L` affine monic of degree `s`, and `1,p in L_0`.
It is therefore an exact counterexample to §1 as stated.  If a narrower
notion of “singularity stratum” imposes further constraints, pair
separation must be proved from those constraints; it does not follow from
`1,p in L_0`.

## REPLACEMENT ARGUMENT: EXACT REPAIRED CRITERION

For every pair `a<b`, impose

    (P_ab)  V_ab := ev_{ab}(L_0) is not contained in
            { (s_a,s_b): s_a=s_b }.

Equivalently, some direction `m in L_0` separates that pair.  For every
triple `i<j<k`, retain

    (T_ijk)  span(ev_{ijk}(L)) = C^3.

Then a general-position line slice exists if and only if all `(P_ab)` and
all `(T_ijk)` hold (with the triple conditions vacuous for `r<3`).

Necessity is immediate.  For sufficiency, each failed-slope locus
`{m:m(xi_a)=m(xi_b)}` is a proper linear subspace by `(P_ab)`.  Their finite
union has a nonempty complement over `C`.  For a triple, write
`V=ev_{ijk}(L_0)` and `W=t_*+V=ev_{ijk}(L)`.  The determinant

    D_ijk(s,t)=det[(1,s_i,t_i)_{i,j,k}]

is nonzero for some `s in V,t in W` exactly when
`dim(V+C t_*)=3`, which is `(T_ijk)`.  Thus each concurrency locus is a
proper closed subset of `L_0 x L`.  Avoiding the finitely many pair and
triple closed loci simultaneously gives the required `(m,q_0)`.

The source proof's case `dim V=2` is valid only after this pair condition:
one must choose a vector in `V` outside all pair-equality hyperplanes.  The
counterexample has the required triple rank but lacks that vector.

## EFFECT ON THE CONDITIONAL SUFFIX

The implication “a line-slice certificate gives universal group `Z`” can
survive after replacing §1's certificate by `(P)+(T)`, assuming Lemma S,
Hattori, and Lemma L as imported there.  The claimed necessary condition in
§2 does not survive in its stronger form: nonabelianity only implies that,
for every `u_0`, at least one pair condition fails or at least one triple
condition fails.  It does not force a deficient triple alone.

If a separate stratum lemma proves `(P_ab)` for every squarefree fibre and
every pair, then the original triple-rank test becomes valid for that
stratum and the downstream classification suffix may be reopened.

## UNNECESSARY DEPENDENCIES / NON-CLAIMS

No Hattori, van Kampen, or single-point theorem was needed to find the
linear-algebra gap.  This audit does not review §2's generic-member
identification or any later theorem, and it does not claim the displayed
counterexample is an equisingular stratum of a particular singularity type.

## REOPENING CONDITION

Reopen the original triple-only criterion only after an independent proof
that every actual `L_0` under consideration separates every pair of roots.
Otherwise use the repaired pair-plus-triple criterion above and weaken all
“deficient triple for every `u_0`” conclusions accordingly.
