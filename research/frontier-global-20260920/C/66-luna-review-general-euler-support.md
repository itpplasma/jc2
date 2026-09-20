# Independent Luna review: generic Euler/support adapter

VERDICT: PASS

REVIEWED SCOPE:

- Frozen packet `/tmp/sol-general-euler-support-adapter.md`, SHA-256
  `c677147d6bac350662a11596363daa8c36bdac355dc71cb2fe691f78077ec945`.
- The conditional algebra from C/31's Euler formula through the marked-pair
  identity and the pointwise support-weight bound.
- Hypotheses treated as explicit: the B_n marking, full centralizer/path-
  independent transport (P), ambient conjugacy of marked local cusp/node
  pairs, node branch-label compatibility, and cusp compatibility (C).
- The generic saturation theorem and all source-label geometry remain outside
  scope. C/21 is not accepted as independently reviewed evidence.

FIRST BAD BRIDGE: none under the stated conditional hypotheses. The first
unsupported source application is the proposed generic proof of (P) (and the
separate cusp compatibility (C)); the packet correctly identifies these as
open. In particular, C/21's description as proving the quartic (P) must remain
conditional until its actual marking/path-transport review is complete.

EVIDENCE:

1. C/31 Euler arithmetic. For the graph-dual setup with r=n-1, c=r-1 cusps,
   nu=binom(r-1,2) nodes, and normalization A1, the normalization points over
   the affine singular locus are beta=c+2nu=(r-1)^2. Hence
   `chi(D_reg)=1-beta`, `chi(D)=1-nu`, and
   `chi(A2\D)=nu`. Under the stated connected finite source cover, affine-open
   and C/31 hypotheses, its stratification formula is exactly
   `1=mu*nu+d*(1-beta)+sum_q n_q`.

2. Centralizer reduction. If R is the retained set fixed by rho(a), and the
   actual oriented normal peripheral image is the full C_Bn(a), then for
   `s=gag^(-1)` the set `R_s=rho(g)R` is independent of g: two choices differ
   by an element of C_Bn(a), whose actual peripheral monodromy preserves R.
   Also `R_s subset Fix(rho(s))`, and the family is B_n-equivariant. This is
   the exact place where (P), rather than an abstract complement isomorphism,
   is needed.

3. Marked local pairs. With the stated local compatibility, a cusp pair is
   ambient-conjugate to an adjacent Artin pair and a node pair to a disjoint
   nonadjacent pair. Equivariance and pair conjugacy make every cusp
   intersection have one cardinality k_adj and every node intersection one
   cardinality k_dis. The node statement requires the actual two branch
   retained sets to be the transported R_s and R_t; this is included here as
   the marked-local-pair hypothesis, not inferred from singularity counts.
   There are r-1 adjacent pairs and nu=binom(r-1,2) nonadjacent pairs.

4. Cusp branch qualification. At a cusp let F=Fix(rho(<s,t>)). The stated
   set equality
   `F intersect S_q = F intersect R_s = F intersect R_t`
   does imply the contribution is `|R_s intersect R_t|`: since
   `R_s subset Fix(s)` and `R_t subset Fix(t)`, their intersection lies in F;
   conversely equality of the two F-intersections puts every point of
   `F intersect R_s` into R_t. Thus the cusp count is not silently replacing
   a one-branch retained set by two branch sets.

5. Combining the local counts with C/31 gives
   `1=mu*nu-r(r-2)d+(r-1)k_adj+nu*k_dis`, because
   `1-beta=-r(r-2)`. For any fixed Artin chain and R_i=R_(g_i), pair
   conjugacy gives
   `sum_(i<j)|R_i intersect R_j|=(r-1)k_adj+nu*k_dis`.
   No simultaneous marking of all singularities by one chain is used; only
   the common transported family and pair types are used.

6. Pointwise identity. Put m(x)=#{i:x in R_i}, s(x)=r-m(x). A point cannot
   lie in every R_i, since each R_i is fixed by its standard generator and
   the full monodromy is transitive with mu>1. Thus s(x)>=1. The exact
   identity
   `binom(r-m-1,2)=binom(r-1,2)-(r-2)m+binom(m,2)`
   and double counting yield the sum in (6) equal to 1. Since R_i is contained
   in Fix(g_i), the number t(x) of moved standard generators satisfies
   t(x)<=s(x). Monotonicity of `binom(max(u-1,0),2)` gives W<=1. The finite
   support theorem C/60 then supplies the conditional contradiction when the
   P_n image is transitive.

INDEPENDENT ORACLE:

- Checked the combinatorial identity independently on all membership patterns
  with m<r for r=3,...,7; all cases satisfied it. The geometric equation is
  also directly verified by substituting beta=(r-1)^2.
- No computation is needed for the conditional proof; finite checks do not
  certify (P), (C), or C/31 applicability.

REPLACEMENT ARGUMENT: none; no repair required under the explicit hypotheses.

CONDITIONAL SUFFIX THAT SURVIVES:

The stated B_n marking, (P), marked local pair transport, (C), and C/31 imply
the Euler identity, W<=1, and—using the independently reviewed finite support
theorem—the pure-braid obstruction. This is conditional and does not extend
beyond the declared graph-dual family.

UNNECESSARY DEPENDENCIES:

Simultaneous identification of all singularities with one fixed Artin chain,
singularity counts alone, and a generic-slice Lefschetz theorem are not used
once (P) and the marked local-pair hypotheses are supplied.

NON-CLAIMS:

No proof of generic peripheral saturation, no proof of cusp compatibility for
the generic family, no certification of C/21's actual marking review, no
universal source exclusion, and no JC2 conclusion follows.

REOPENING CONDITION:

Reopen if a local node branch set cannot be identified with R_s/R_t under the
stated marking, if the C set equality is weakened to cardinality equality, or
if an independent all-degree proof of (P) is offered. Until then the adapter
must remain conditional.
