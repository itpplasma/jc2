VERDICT: PASS

REVIEWED SCOPE:

I audited `/tmp/sol-all-ordinary-exclusion.md`, SHA-256
`ccc81e2945c81aebe672346620dc44f3450597adda799b0e0d0cca8efad68bc3`,
against immutable research commit
`f09ea62834f5086383bcc85a5b315aba7c3e58b6` (parent
`38a47ffc47dd285210e3f1e47f483cc8356256bc`).  Scope: `n>=4`,
`m=n-2`, squarefree `H_c`, the all-ordinary irreducible graph-dual divisor,
the literal root-map isomorphism on the entire squarefree locus, the actual
peripheral centralizer, actual node/cusp retained-label transport, C31 source
Euler, C4/P_n transitivity, and C60/C61 support contradiction.

FIRST BAD BRIDGE: none within this exact all-ordinary squarefree scope.

FROZEN INPUTS / SHA-256:

| input | SHA-256 at f09ea628 |
|---|---|
| C/68 generic marked braid | `0b2e5527eae1b18456bf773181758a20057b8e333d3419db43dbdaaf30c19681` |
| C/73 generic marked review | `5cf8dd0a2f6d190852b8fa4cb07ff05349e0d90186363af1c63748b5a6761601` |
| C/76 generic seed details | `2e1083a08863374715fd8985ff3926dd79d14cf0a50c80ebfc7d0c538b9ee6fd` |
| C/81 generic-seed review | `74ac14efd4da4d0532fb44e5bdeba89863d533a858a447b27db68c6b08f4b7c0` |
| C/79 all-W marked braid | `7fab57a8065db0b3129bbbdad901c3d3dc65a8ece27d78997dc76a69b4d59ac7` |
| C/82 all-W review | `0be9d1f82b8d7d30bbb9795eeae2070739e6406f33785eaf71e1f6c15c48f99b` |
| C/70 peripheral saturation | `3fd108e484906bfbde538a0e7f63f1b069f7f6715034c8c6f2774e794de71c2d` |
| C/77 peripheral review | `15042f66cd8e84f64b9cb353cbbb55454a446ff8352e6ba24c35d50a1c39f2f0` |
| C/31 local source Euler | `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` |
| C/62 source-Euler review | `36b9ec530abf2d7c8fde39f2688cbf07c5257d6a168ddb4c2e100039355a459e` |
| C/67 cusp-retention review | `7dd045048a76b8180ea98131994ff719fc8b2807df9fc636aceeebd34ce27275` |
| C/64 Euler/support adapter | `cfc5920fbe9c735817d312cd5f13d028733bb2e5d32018384df8b56fb9ea364f` |
| C/66 adapter review | `2fd4447014d99f49010fd4c3b4fb12bcb310073e31982e9c073a34aacee41a8a` |
| C/22 strand obstruction | `205dffd6f24004504ababc53dc50b38af2548f38db3ba1f05bb0426d674a95b9` |
| C/23 strand review | `ded6efc1dba1a12a90824d0cbee0466b626390238f7157952f0c385ba4eb35ab` |
| C/60 support weight | `d9c18845d14f943698fab9d089335178e0e6eb1cd1abfb9b11ad4f10336c92cf` |
| C/61 support review | `492d8639096338ffe5fb0dbefa0dc9c715cfae1f8509f4fed036f9903b08cb45` |

EVIDENCE:

1. C/76/C/81 repair the generic fixed-direction slice.  The caustic and
   Maxwell divisors in `(c,a)` are distinct irreducible nonvertical
   hypersurfaces.  The `(c,t)<->(t,q)` triangular coordinate change identifies
   the repeated-root incidence with the irreducible monic degree-`m`
   discriminant; the degree and nonzero leading coefficient of `J_c` give a
   finite dominant puncture cover.  After deleting the explicit critical,
   singular, collision, and infinity loci, a generic `a`-line meets both
   components transversely.  The C/68 two-stage Zariski--van Kampen argument
   then makes the fixed-plane root map an isomorphism to `B_n`, with curve
   meridians sent to half twists.  The required compactified pair and
   nonverticality hypotheses are explicit, not inferred from singularity
   counts.

2. C/79/C/82 propagate that *literal* root-map isomorphism from the generic
   seed to every `c` with squarefree `H_c`.  The finite cusp and node charts
   are parameter-dependent embedded product charts.  At infinity the exact
   normalization formula

       [A:B:Z]=[-uG:G-F:u^n]

   gives `Dbar: y=x^n v(x,c)` with `v` a holomorphic unit, so the pair with
   `L_infinity` is locally fixed.  Strata-tangent horizontal fields patched
   on compact `P^2` integrate to pair diffeomorphisms fixing the line at
   infinity.  The total literal root map is homotopic along these flows;
   path connectedness of the nonempty Zariski-open squarefree locus propagates
   the seed isomorphism.  This closes the earlier generic-to-all-simple gap.

3. C/70/C/77 give the actual peripheral saturation for every squarefree
   `H_c`, independently of complement injectivity.  In the universal smooth
   discriminant, the puncture bundle over
   `F_c=C\Z(H_c)` has fibre image normal in the mixed braid group.  Flex and
   node-parameter loops are positive meridians of the two irreducible
   hypersurfaces `q(t)=0` and `disc(q)=0`; their normal closures generate the
   mixed group.  The normal circle maps with degree one to the half-twist
   fibre, and cabling gives exactly the full centralizer
   `C_Bn(a)`, including its center.  C/79's literal isomorphism identifies
   this root image with the actual peripheral subgroup in the complement
   group.  The general-peripheral checker (SHA-256
   `bb945e97384a0a4ae8ac08c3e931675410f863f9a09af9f3a824504626f4f435`)
   was rerun at the frozen source with exit 0; stdout SHA-256
   `6ad41f9c0831f1e75c61aea035d225fa066df0b1dff0b30b6c429289136bcb3c`,
   stderr was empty.

4. The retained-label application is source-labelled, not an abstract-pair
   shortcut.  Let `R` be the actual retained set on a smooth normal fibre.
   Full peripheral invariance and `Gamma=C_Bn(a)` make
   `R_s=rho(g)R` well-defined for every conjugate half twist.  For a node,
   the two normalization parameters give two actual branch paths and the two
   disjoint local half twists `s,t`; C31 therefore gives

       n_q=|Fix(rho(<s,t>)) intersect R_s intersect R_t|
           =|R_s intersect R_t|.

   For a cusp, the two transverse slice meridians are sharing-endpoint half
   twists on the one irreducible punctured normalization branch.  Choose the
   paths from the global basepoint to the two slice points along that actual
   branch.  On labels fixed by the full local group, C31/C62's finite-
   normalization section argument makes the missing-divisor status constant
   along the punctured branch and at its endpoint.  Thus, with `S_q` the one
   branch-retained set and `F=Fix(rho(<s,t>))`,

       F intersect S_q = F intersect R_s = F intersect R_t.

   Since `R_s intersect R_t subset F`, the cusp count is also
   `|R_s intersect R_t|`.  This is exactly C/64's compatibility condition
   (C), now supplied by actual normalization paths.  Pair conjugacy in the
   literal root model makes all cusp intersections one value `k_adj` and all
   node intersections one value `k_dis`; no simultaneous assignment to one
   fixed Artin chain is used.

5. The Euler arithmetic is exact.  Put `r=n-1`, `nu=binom(r-1,2)` and
   `beta=(r-1)^2`.  The normalization is `A1`, so

       chi(D_reg)=1-beta,   chi(A2\D)=nu.

   C31/C62 gives, with actual local counts,

       1=mu*nu-r*(r-2)*d+(r-1)*k_adj+nu*k_dis.

   For any standard Artin chain `g_1,...,g_r`, set `R_i=R_(g_i)`.  Pair
   conjugacy gives the corresponding pair-intersection sum.  No sheet lies
   in every `R_i`, because that would be fixed by all standard generators in
   a transitive action of degree `mu>1`.  With `ell(x)=#{i:x in R_i}` and
   `s(x)=r-ell(x)`, the exact pointwise identity gives

       sum_x binom(s(x)-1,2)=1.

   Since `R_i subset Fix(rho(g_i))`, the number `t(x)` of moved standard
   generators satisfies `t(x)<=s(x)`, hence C60's support weight obeys `W<=1`.
   This derivation also remains valid for `R=emptyset`; no nonemptiness is
   silently used.  If the source assumption is stated only as C4, C4 itself
   rules out `R=emptyset` for `mu>1`, since the nontrivial stabilizer could
   not be normally generated by an empty retained set.  Thus the candidate's
   C2 sentence is not a load-bearing extra premise.

6. C4 gives the pure-braid input.  The source point stabilizer is normally
   generated by retained meridian lifts, and the literal marking sends each
   such lift to an element conjugate in `B_n` to a standard half twist or its
   inverse.  Therefore the C/22 hypothesis `N_ret<=N_half` is satisfied;
   C/22/C/23 force `rho(P_n)` to be transitive.  The strand oracle (SHA-256
   `1bf82c83cfa9101f19ed0152753453d2177d5889352c46fee5c9a830537c0cf3`)
   was rerun with exit 0, stdout SHA-256
   `792811d56f49a39ec54d3fe552f0643aeeb719e4c97f9a661cb8f88803d779cb`,
   empty stderr.

7. C/60/C/61 give `W>=2` for every finite nontrivial transitive `B_n` action
   with transitive pure-braid image, `n>=4`.  This contradicts the Euler
   bound `W<=1`.  The all-ordinary source exclusion follows.

INDEPENDENT CONTROLS:

The frozen all-ordinary checker (SHA-256
`48b0009810ec701b4967efd9c2768910ff15c56ced2df7726be4bd352c4c565e`) was
rerun with exit 0; stdout SHA-256
`8a9ba15c37f939b854fddecc89f7717a03ea93a9804959a4392884d04ba14ece`,
empty stderr.  It verifies the Maxwell determinant, infinity identities,
simple-critical witnesses for `n=4,...,12`, and the quartic cusp controls.
These are behavioral/algebraic controls, not proofs of the global topology.

REPLACEMENT ARGUMENT: none; no repair is required in the stated composition.

CONDITIONAL SUFFIX THAT SURVIVES:

No degree-`mu>1` Keller source with complete nonproper divisor equal to an
all-ordinary graph dual with squarefree `H_c` can satisfy C4.  The exact
Euler/support bound survives under the explicit actual-source, complete-cover,
root-marking, peripheral, and cusp-path hypotheses.

UNNECESSARY DEPENDENCIES:

No generic-plane Lefschetz theorem, path-tree identification, individual
Artin-word enumeration, quartic-specific transport, nonsquarefree analysis,
cover enumeration, maximal retention, projective filling slope, or C70
injectivity claim is needed beyond the separately supplied C79 root-map
isomorphism.  The C64 algebra needs only local pair conjugacy and actual
branch labels, not one simultaneous Artin-chain assignment.

NON-CLAIMS:

This does not cover nonsquarefree `H_c`, degenerate flexes/bitangents,
additional affine or infinity singularities, arbitrary dual curves,
reducible divisors, weakened C4, or unrestricted JC2.  The Sage/Python
controls and imported topological/mapping-class inputs are not Lean/kernel
certificates.  No promotion or publication claim follows.

REOPENING CONDITION:

Reopen if the squarefree locus is not the stated all-ordinary locus, if the
generic seed or all-W root-map propagation loses literal marking, if the
peripheral normal circle does not map onto the full centralizer, if cusp
paths are not chosen along the same analytic branch, if an isolated missing
endpoint is allowed by the affine-open hypothesis, or if retained lifts do
not lie in the C/22 half-twist normal closure.  None of these failures occurs
in the frozen reviewed inputs.
