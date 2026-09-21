# Independent audit: nonordinary mutual-contact Euler correction

VERDICT: PASS (scoped and conditional on the packet's actual-source,
common-frame marking, own-centralizer, and jointly-generating-core premises).

REVIEWED SCOPE:

- Frozen packet `/tmp/astra-nonordinary-mutual-euler.md`, SHA-256
  `e4c243b2b2ad8df281b2339b3b0efc1889a06d81945e646b2e12d3463acecf1a`.
- The distinction between global components and analytic branches, the
  missing-orbit correction, intrinsic cusp/node tests at mutual points, and
  the global Euler ledger. C126 is used at its reviewed §§1--3 interface;
  T123 §§4--6 and any geometry producer are not promoted. No repository or
  Git state was changed.

FIRST BAD BRIDGE: none in the stated conditional scope.

EVIDENCE:

1. The packet counts the right objects. At a mutual point `p`, `k_p` is the
   number of distinct global components, while analytic branches (including
   multiple branches of one nodal component) are used only for local orbit
   tests. A component's intrinsic cusp/node normalization points remain in
   its core contribution; they are not re-counted as extra global-component
   intersections. Thus arbitrary tangency order and branch multiplicity do
   not enter Euler inclusion-exclusion.

2. The C126 orbit argument gives the exact local sign. For a missing normal
   point/orbit `O_y`, exactly one missing analytic source branch owns it.
   Every other analytic branch retains all of `O_y`; this includes both
   transverse slice views of a cusp when their actual common-frame paths are
   supplied, and both branches of a node. If `o(y)` is the owning global
   component, write `a_y=|A_(o(y),p) intersect O_y|>=0`. A retained source
   point is a singleton and contributes

       (k_p-1)+1-k_p=0.

   A missing orbit contributes

       (k_p-1)|O_y| - ((k_p-1)|O_y|+a_y) = -a_y.

   Therefore, with `n_p` the actual source fibre cardinality,

       C_p=mu*(k_p-1)+n_p-sum_i t_(i,p)
          =-sum_(missing y over p) a_y <= 0.

   This is an orbit-by-orbit calculation on the actual sheet set, not a
   consequence of commuting permutations or a guessed branch partition.

3. Smooth owners give the stronger cancellation claimed. Filling all other
   analytic branches leaves the complement of one smooth branch, whose local
   group is cyclic. Its action on a local orbit is transitive, hence a single
   cycle. A missing orbit of size greater than one has no fixed sheet; a
   missing singleton is absent along the owner branch by the degree-one
   finite-normalization section. Thus the owner smooth-branch test is empty.
   If the owner component is intrinsically nodal, its test intersection is
   contained in that branch test, so it is empty on the orbit as well. Only
   intrinsically cuspidal owners may leave a nonzero `a_y`, which is harmless
   because the correction is nonpositive.

4. The component core ledger remains valid at an intrinsic collision, under
   the packet's explicit actual-path hypothesis. For
   `r_i=n_i-1`, `v_i=binom(r_i-1,2)`, and
   `beta_i=(r_i-1)^2`, define

       E_i=mu*v_i+(1-beta_i)*d_i+sum_(p intrinsic to D_i) t_(i,p).

   Actual own-centralizer transport makes all adjacent and disjoint core
   pair counts uniform, and the C149 double-counting identity gives

       E_i=sum_x Q(s_i(x)),  Q(s)=(s-1)(s-2)/2.

   Each ordinary component has an intrinsic node. C126's actual branch union
   at that node, transported through the same core marking, makes missing
   sets for every nonadjacent Artin pair disjoint. Hence `s_i(x)<=2` even if
   another component passes through the intrinsic node, and

       E_i=|T_i|,
       T_i=intersection_a R_(i,a) subset Fix(B^(i)).

   No source Euler identity is applied to a fictitious one-component cover;
   `E_i` is only numerical bookkeeping on the global `Omega`.

5. The global ledger has the correct `k_p` correction. Since each graph-dual
   component has `chi(D_i)=1-v_i`, set inclusion-exclusion gives

       chi(C2 minus D)=1-h+sum_i v_i+sum_(p mutual)(k_p-1).

   If `J_i` counts mutual points where `D_i` is smooth, then its full-union
   smooth stratum has Euler characteristic `1-beta_i-J_i`. Substitution into
   the actual C31 source Euler formula and collecting the intrinsic terms
   gives exactly

       chi(X)=-mu*(h-1)+sum_i E_i+sum_(p mutual) C_p.

   This remains correct when a mutual point is an intrinsic cusp/node of one
   or several components: the corresponding `t_(i,p)` appears in `E_i` and
   is subtracted in `C_p`, preventing double counting. Replacing `k_p` by the
   number of analytic branches would be wrong; the packet does not do so.

6. With `C_p<=0` and `E_i=|T_i|`, joint generation and global transitivity
   finish the argument. A sheet in every `T_i` is fixed by all core groups,
   hence by `G`, impossible for a transitive action of degree `mu>1`.
   Therefore `sum_i|T_i|<=mu*(h-1)` and

       chi(X)<=-mu*(h-1)+sum_i|T_i|<=0.

   A plane source has `chi(C2)=1`, so the conditional contradiction follows.

REPLACEMENT ARGUMENT: none required. The source must retain the actual
common-frame cusp slice paths, actual node branch paths, full own-centralizer
transport, and C126's finite-normalization/no-isolated-omission hypotheses.

CONDITIONAL SUFFIX THAT SURVIVES:

Any reduced union of ordinary graph-dual components with arbitrary finite
mutual contacts, satisfying those actual-core and jointly-generating
hypotheses, has the asserted nonpositive source correction. Smooth tangencies,
higher contacts, triples, and intrinsic-singularity collisions require no
intersection-multiplicity term.

UNNECESSARY DEPENDENCIES:

- No product local group, transversality, C4, quotient/block Euler descent,
  or geometry classification is needed.
- No stronger claim `a_y=0` at an intrinsically cuspidal owner is needed.

NON-CLAIMS:

- This does not construct actual cores or common paths at degenerate contacts;
  those remain explicit geometric premises.
- It does not promote the unreviewed T123 §§4--6 argument, finite-action
  classifications, or unrestricted JC2.

REOPENING CONDITION:

Reopen if C126's one-missing-branch orbit statement fails, if cusp slice
tests cannot be transported in the common local frame, if intrinsic test
sets are replaced by fictitious component-source fibre counts, or if the
core subgroups fail joint generation. Under the frozen premises no first
gap remains.
