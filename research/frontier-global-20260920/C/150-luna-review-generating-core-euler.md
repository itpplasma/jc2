# Independent audit: generating cores and source Euler obstruction

VERDICT: PASS (scoped to §§1--4 and conditional on the explicitly listed
actual-source, retained-label, peripheral, and jointly-generating hypotheses).

REVIEWED SCOPE:

- Frozen packet `/tmp/astra-transitive-mixed-kernel.md`, SHA-256
  `d73aec3eb5138982cdca2934442c853ad80f43d585187e1c8068d7424d142f11`.
- Only the abstract marked-core argument, intrinsic Euler ledger, C126
  retained-label transfer, and global union ledger in §§1--4.
- The compact-core construction in §5 is treated as conditional and was not
  audited. C31/C67, C84/C85, and C126 were used at the packet's frozen
  hashes. No repository file was changed.

FIRST BAD BRIDGE: none in the stated scope.

EVIDENCE:

1. The source labels are used at the required strength. For each core, the
   actual peripheral subgroup containing the full half-twist centralizer
   makes `R_s=rho(g)R` independent of the conjugator carrying the base
   meridian to `s`; this is an actual-set statement, not an abstract group
   identification. C126's local equality at every ordinary node,

       R_u union R_v = Omega,

   therefore gives `M_u intersect M_v=empty` for one standard disjoint pair,
   and equivariance transports that set equality to every standard
   nonadjacent pair in the Artin chain. The argument requires the packet's
   stated simultaneous-conjugacy and full-centralizer hypotheses; support
   disjointness alone would not suffice.

2. For a chain of `r_i=n_i-1>=3` generators, a sheet can be missing from at
   most two adjacent retained tests: two missing indices at distance at least
   two are forbidden by the preceding set equality. Thus `s_i(x)<=2`, with
   no assumption that the core action on `Omega` is transitive. Every sheet
   in `T_i=intersection_a R_(i,a)` is fixed by all chain generators, hence
   by the core.

3. The intrinsic Euler identity has the claimed pointwise form. There are
   `r_i-1` adjacent cusp pairs and
   `v_i=binom(r_i-1,2)` nonadjacent node pairs, while
   `beta_i=(r_i-1)^2`. Since all chain retained sets have the same cardinality
   `d_i`, C31/C84--85 give

       E_i = mu*v_i + (1-beta_i)*d_i
             + sum_(all intrinsic pair intersections).

   If `ell_i(x)` is the number of retained chain tests and
   `s_i(x)=r_i-ell_i(x)`, distributing the middle term as
   `(1-beta_i)/r_i * sum_a |R_(i,a)|` gives per sheet

       v_i + (1-beta_i)*ell_i/r_i + binom(ell_i,2)
       = (s_i-1)(s_i-2)/2 = Q(s_i).

   Hence `E_i=sum_x Q(s_i)`. With `s_i<=2`, `Q(0)=1` and
   `Q(1)=Q(2)=0`, so `E_i=|T_i|`. This is a direct ledger identity and does
   not descend source Euler to a quotient or use C4.

4. The union ledger is exact before any action classification. For each
   component, `chi(D_i minus Sing D)=1-beta_i-N_i`; for the union,

       chi(C2 minus D)=1-h+sum_i v_i+N,

   because every mutual node is an ordinary two-component intersection and
   there are no triples. Substitution into the C31 source Euler identity
   yields

       chi(X) = -mu*(h-1) + sum_i E_i + sum_(mutual q) A_q,
       A_q = mu-d_i-d_j+n_q.

   At a mutual node, C126 gives `R_(i,q) union R_(j,q)=Omega`, while the
   actual local count is `n_q=|R_(i,q) intersect R_(j,q)|`. Therefore

       A_q = |Omega minus (R_(i,q) union R_(j,q))| = 0.

   This uses the actual common-frame labels and both node branches; it is not
   a cardinality-only or quotient argument.

5. The remaining contradiction is elementary. If a sheet belonged to every
   `T_i`, it would be fixed by every jointly generating `B^(i)`, hence by
   `G`. Global transitivity with `mu>1` forbids such a sheet. Thus each sheet
   lies in at most `h-1` of the `T_i`, so

       sum_i |T_i| <= mu*(h-1),
       chi(X) = -mu*(h-1)+sum_i |T_i| <= 0.

   For a plane source `X=C2`, `chi(X)=1`, giving the claimed impossibility.
   No C4 retained-normal-generation condition, mixed-kernel classification,
   source-Euler descent, or finite braid-action classification is used.

REPLACEMENT ARGUMENT: none required. The exact hypotheses that must remain
visible are actual retained labels in one common frame, full-centralizer
conjugator independence, C126's set-level node equality, and joint
generation by the core subgroups.

CONDITIONAL SUFFIX THAT SURVIVES:

Once §5 or another construction supplies the abstract core hypotheses for
separated ordinary translates with only ordinary mutual nodes and no triples,
the §§1--4 ledger excludes every connected degree-`mu>1` plane source. The
result is independent of how the global action behaves on mixed-root kernels.

UNNECESSARY DEPENDENCIES:

- No C4, source factorization, quotient Euler identity, or action
  classification is needed.
- No equality `T_i=Fix(B^(i))` is needed; the inclusion
  `T_i subset Fix(B^(i))` suffices.

NON-CLAIMS:

- This report does not validate the §5 compactness/separation construction,
  the existence of the required generating cores, or any extension to small
  translation differences.
- It does not promote a theorem when C126's full-SNC/actual-source
  hypotheses or the full centralizer interface are absent.

REOPENING CONDITION:

Reopen if a proposed core supplies only an abstract braid action, moved-support
disjointness, or separately chosen branch labels; if mutual-node labels are
not transported to a common frame; if a core pair is not jointly conjugate to
an actual intrinsic node pair; or if the source has isolated omissions or
fails the C31/C126 finite-normalization interface.
