# Independent audit: first-E6 generating-core extension

VERDICT: PASS (scoped and conditional on the cited actual root/peripheral,
finite-normalization, and jointly-generating-core interfaces).

REVIEWED SCOPE:

- Frozen packet `/tmp/codex-e6-generating-core-extension.md`, SHA-256
  `ba11b760ba12b200651530ff9793262bfe37211548b529ecc1d859bfb8be9f3b`.
- The committed C/149--155 dependency chain and first-E6 adapters C/97,
  C/106--107, and C/129--139 were checked at their listed source hashes.
- Only the intransitive-core E6 intrinsic Euler identity, actual retained
  labels, `s<=2`, and conditional union conclusion are reviewed. The compact
  separated-core construction is not independently promoted. No repository
  file was changed.

FIRST BAD BRIDGE: none in the stated conditional scope.

EVIDENCE:

1. The local E6 input is used at the right strength. C/106--107 supplies the
   literal local root image `B4` on the four colliding roots, but does not
   assert an E6 local group isomorphism. A local smooth-branch meridian and
   actual finite-normalization labels are enough: local root surjectivity
   lifts the conjugators for the three adjacent tests, while the component's
   full own-centralizer makes the global retained family well-defined. On
   sheets fixed by the local `B4`, C/31/C/67 identify the single E6 branch
   test with each of the three retained tests. Hence the E6 fibre count is
   the actual triple intersection. The ordinary cusp and node counts are
   likewise the actual adjacent-pair and disjoint-pair intersections.

2. For a first-E6 component set `r=n-1` and
   `nu=binom(r-1,2)`. Its singularities are one E6, `r-3` ordinary cusps,
   and `nu-1` ordinary nodes, with

       beta=(r-1)^2-3,  chi(D_reg)=4-(r-1)^2,
       chi(C2 minus D)=nu-1.

   Therefore the whole-sheet C31 source ledger is exactly

       E=mu*(nu-1)+(4-(r-1)^2)*d
         +(r-3)*A+(nu-1)*B+C.

   No transitivity of this component's core is used: `d`, `A`, `B`, and
   `C` are actual retained cardinalities supplied by the marked local
   adapters and core equivariance.

3. For a standard global chain, let `s(x)` be the number of failed retained
   tests and `m=r-s`. Pair conjugacy gives

       T=sum_x (s(x)-1)(s(x)-2)/2
        =mu*nu-r*(r-2)*d+(r-1)*A+nu*B.

   The consecutive E6 triple complement is, by inclusion-exclusion,

       C_E=mu-3*d+2*A+B-C.

   Direct coefficient subtraction gives `E=T-C_E`; this checks for every
   `r>=4`, including the whole-sheet value `Q(0)=1`. Thus the extension does
   not silently assume that a core action is transitive or that every sheet
   is tested by a retained set.

4. The `s<=2` step is valid for first-E6 components. Since `n>=5`, one has
   `r>=4` and `nu-1>=2` ordinary intrinsic nodes. Choose one such node. Its
   two actual branch labels satisfy C126's set equality
   `R_u union R_v=Omega`, hence their missing sets are disjoint. The core's
   full-centralizer marking and simultaneous conjugacy transport this set
   equality to every nonadjacent standard pair. Therefore a sheet cannot
   fail two tests at distance at least two; its failed indices form a clique
   in a path, so `s(x)<=2`. Consequently `C_E=0`, `Q(1)=Q(2)=0`, and

       E=|intersection_a R_a| = |T_i|.

   This uses actual retained sets, not moved-support disjointness or an
   abstract permutation action. The separate C/136--139 node adapter is
   compatible with, but is not substituted for, this retained-label step.

5. The union ledger is unchanged by replacing an ordinary component with an
   E6 component. For ordinary transverse mutual nodes and no finite triples,
   C31 additivity gives

       chi(X)=-mu*(h-1)+sum_i E_i+sum_q A_q,
       A_q=mu-d_i-d_j+n_q.

   C126's actual common-frame node relation gives
   `R_(i,q) union R_(j,q)=Omega`, while the two-branch local formula gives
   `n_q=|R_(i,q) intersect R_(j,q)|`; hence
   `A_q=|Omega minus (R_(i,q) union R_(j,q))|=0`. With the preceding
   `E_i=|T_i|`, this becomes

       chi(X)=-mu*(h-1)+sum_i |T_i|.

   Joint generation implies a sheet in every `T_i` would be fixed by the
   full global group. Global transitivity with `mu>1` forbids that, so each
   sheet lies in at most `h-1` sets. Therefore `chi(X)<=0`; a plane source
   `X=C2` has `chi=1`, giving the conditional contradiction.

6. No hidden downstream input is used. The argument does not invoke C4,
   pure-braid transitivity, a quotient/block action, source-Euler descent,
   or an E6 local group isomorphism. C/129--139 remain the conditional
   literal root/peripheral/local-label contracts; C/149--155 supply the
   abstract core/union interface. The conclusion is therefore valid for an
   intransitive individual E6 core once those interfaces and joint
   generation are actually supplied.

REPLACEMENT ARGUMENT: none required. The hypotheses that must remain explicit
are the E6 local `B4` root-image surjection, actual one-branch retention,
full own-centralizer transport, at least one actual ordinary node per core,
C126's common-frame union equality, and joint generation.

CONDITIONAL SUFFIX THAT SURVIVES:

For any finite union of ordinary and first-E6 components satisfying the
listed ordinary mutual-node/no-triple geometry and supplying the marked
generating cores, every connected source cover of degree `mu>1` obeys
`chi(X)<=0`. Hence it cannot be a plane source. The separated-core and
relative infinity construction remains an external adapter, as the packet
states.

UNNECESSARY DEPENDENCIES:

- No classification of the individual core actions, C4, pure-braid support,
  or quotient Euler identity is needed.
- No equality `T_i=Fix(B^(i))` is needed; `T_i subset Fix(B^(i))` suffices.

NON-CLAIMS:

- This does not prove the all-degree root/peripheral adapters, the existence
  of separated E6 generating cores, or transport across arbitrary shifts.
- It does not cover higher degenerations, multiple nonreviewed E6 profiles,
  finite tangencies/triples, reducible source divisors, or unrestricted JC2.

REOPENING CONDITION:

Reopen if the local E6 branch tests cannot be identified with the three
equivariant retained sets on fixed local sheets, if no ordinary node is
available to force `s<=2`, if C126's actual node union fails, or if the core
subgroups do not jointly generate the global complement group. Under those
failures only the local arithmetic suffix remains conditional.
