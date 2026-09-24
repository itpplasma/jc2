# Independent review: R4 special-fibre triad incidence

24 September 2026. Fresh scoped audit of the frozen incidence reduction.

## Verdict

**PASS-WITH-SCOPE.** Under the actual degree-eleven R4 `f=2,r=4` source contract, the reviewed three-polar residue adapter, and the reviewed five-horizontal source adapter, the proof correctly identifies the omitted whole vertical fibres as exactly the seminormal triple-point fibres. Its fibre contributions are `0,1,2,3` for irreducible, double, three-component chain, and triple-point fibres respectively. Combining this with `n=4+s` gives `a+2b+2s=4`, hence `s<=2`, `n=4+s<=6`, and exactly the six listed count passports.

**FIRST BAD BRIDGE:** none within the stated conditional reduction. The result constructs no compatible R4 source and excludes none of its six remaining passports. The actual R4 carrier and unrestricted JC2 remain open.

## Frozen input and dependencies

- Base commit: `77291e665180ccd32f81d5e533704990a0483823` (also current `HEAD`).
- Patch SHA-256: `30b0dda37133625a8c4de8473c5572352acf18bc41706eb4a4a3f994e17a4813`.
- Proof SHA-256: `3076c64944dabcbe2c680e8dcf4e8fb4f7a60d0ef57bd5e3c009836cbda6bbf4`.
- Checker SHA-256: `762c7969be3cd5735dfca58615f2d24b4ac6f6ed56718437bb6ba51fef5698a4`.
- Every listed proof/checker/output and dependency hash in `freeze.json` matches the files at review time.

I reused the scoped Luna reviews of the actual R4 `mu=11,r=4` reduction, the three-polar residue adapter (including seminormal triple fibres), and the five-horizontal divisor balance. The latter already proves `n=4+s`; the new claim is the special-fibre incidence classification and its consequence, not a fresh proof of those source adapters.

## Reconstruction of the fibre calculation

Each connected reduced arithmetic-genus-zero fibre is a tree of smooth rational components with only seminormal multiple intersections. Every component carries at least one of the three distinct smooth polar marks, so there are at most three components. The genus-length equality rules out cycles, self-intersections, extra intersections, and any other local incidence type. With one component, all three marks lie on it. With two, the tree has one node and the marks distribute `(1,2)`. With three, there is one mark on each; the tree is either a two-node chain or a single triple point.

For each component, the restrictions of `alpha0,alpha1` are determined by their residues at marked points and intersection branches: on its normalization `P1`, simple-pole differentials are uniquely determined by residues. At an ordinary node, the branch residue is the sum of the marked residue vectors on the opposite side of the cut. At a seminormal triple point, each component has just one mark and one triple-point branch; the two residues on that `P1` are opposite. The vectors are nonzero, and the three global marked vectors sum to zero, so this also satisfies the triple-point residue condition.

These data give rank two on a one-component fibre; rank one on the one-mark terminal of a double fibre and rank two on its two-mark component; rank one on each chain end and rank two on its middle component; and rank one on each component of a triple-point fibre. Rank one makes precisely one of `A,B,W` vanish identically there, according to whether its mark is `0,1,infinity`. Rank two makes `t=B/W` nonconstant; each relevant combination has its two simple poles at distinguished points and no zero on the component's smooth source locus. Thus the double, chain, and triple fibres contribute respectively `1,2,3` irreducible `V(ABW)` components. Only the triple-point fibre has every component in `V(ABW)`, so only it is absent as an entire vertical divisor from the open image. Partial contracted fibres cannot remove the whole target fibre because a surviving component maps nonconstantly and densely into it.

Writing `c=s` for the number of triple-point fibres, the total component count is therefore `n=a+2b+3s`; the whole-fibre omissions number `s`. Substitution into the reviewed `n=4+s` yields `a+2b+2s=4`. Nonnegative integer solutions are exactly `(a,b,s,n)=(4,0,0,4),(2,1,0,4),(0,2,0,4),(2,0,1,5),(0,1,1,5),(0,0,2,6)`. Hence `s<=2` and `n<=6`.

## Checker and scope controls

I ran `check.py`; it returned the four asserted fibre contribution records and the six passports. As an independent arithmetic check, I enumerated `s=0,1,2`, `b>=0` and set `a=4-2b-2s`; the resulting six tuples agree. These finite checks corroborate the combinatorics only; the component classification and residue argument above are the proof.

The reviewed three-polar adapter explicitly allows seminormal triple points, so no node-only restriction has entered. The nearby three-hyperbola control has an extra horizontal section and vertical omission, and therefore is not an exact R4 source control. The existing three-contracted-component model calibrates local triad behavior but is not an original-plane Keller realization. The proof accurately keeps those controls outside its conclusion.

The registry already records the R4 triad reduction and five-horizontal balance; I found no prior entry for the new exact identification of omitted fibres with triple-point fibres or for these six incidence passports. The novelty claim is limited to that scoped incidence reduction.
