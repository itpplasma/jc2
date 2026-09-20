# Independent Luna review: nonaffine primitive reduction

VERDICT: PASS

REVIEWED SCOPE:

- Frozen candidate `/tmp/astra-nonaffine-primitive.md`, SHA-256
  `e3dac18d5b2229754fcc04ae1ef9927e247b2347d5730ec909e69175dbc6e628`.
- Group-theoretic claim (A), its product/diagonal/regular case proof, the
  O'Nan--Scott case split, the fixed-point ratio to Euler-gap implication,
  and the equivariant-refinement inequality.
- Source pin `9d31431809138eac0a7aee10e07fcb833bc45c7e`; no repository edits or
  status promotion. The source-Euler adapter C/31 is treated as an explicit
  external conditional premise, not as independently proved here.

FIRST BAD BRIDGE: none in the reviewed group-theoretic reduction. The first
unresolved dependency is the already-declared C/31 affine-open/source-Euler
adapter when (E) is applied to an actual canonical-quartic source; this is a
scope limitation, not a defect in (A).

EVIDENCE:

1. Primary O'Nan--Scott check. Liebeck--Praeger--Saxl, J. Austral. Math. Soc.
   44 (1988), Section 1 and Theorem in Section 2, explicitly gives types I,
   II, III(a), III(b), III(c). Type I is affine; type II is almost simple;
   III(a) is the diagonal action (including the k=2, P=1 case with two
   regular minimal normals); III(b) is product action with a type-II or
   type-III(a) base; III(c) is twisted wreath with a regular T^k normal
   subgroup. Thus the packet's AS/regular/SD/product enumeration is complete.
   The BLS 2013 Section 10 four-way formulation independently matches this
   as AS, regular minimal normal, simple diagonal, and product type with AS or
   simple-diagonal base. The regular cases include HS, HC, and TW: a regular
   minimal normal subgroup Q is a direct product of nonabelian simple groups
   and hence perfect.

2. Meridians normally generate. From `aba=bab` and `bcb=cbc`, the displayed
   conjugacies put b and c in the normal closure of a. Hence `a` normally
   generates G and is nonidentity for a transitive action of degree >1. If
   a^2=1, all three meridian squares are one and the image factors through
   the Coxeter quotient S4. Since S4 is solvable, no such image contains a
   nontrivial perfect subgroup. This is exactly the needed exclusion for the
   diagonal r=2 swap branch; it does not assume every meridian is
   non-involutive in unrelated cases.

3. Product action. For `G <= Sym(Delta) wr S_l`, if the top projection of a
   is one, normal generation forces the whole top projection of G to be one.
   The coordinate-fiber partition is then G-invariant, contradicting
   primitivity. Thus the top permutation has a nontrivial cycle and
   `c(pi) <= l-1`. The cycle-by-cycle fixed-point count gives
   `|Fix(g)| <= m^c(pi)` and hence fpr <= 1/m. In the ONS PA/CD cases the
   base is AS or SD and contains a nontrivial perfect subgroup, so its faithful
   action on Delta cannot have m<=4 (S4 is solvable); m>=5 follows. This
   proves the 1/5 bound without assuming a base-only meridian is impossible.

4. Diagonal conventions and multiplier. With the packet's right action on
   left cosets `D\\N`, a point is represented by `D(t_1,...,t_r)` and a
   point-stabilizer element acts as
   `[t_i] -> [alpha(t_{pi^-1(i)})]`. Fixedness is exactly the existence of a
   *common* u in T with
   `alpha(t_{pi^-1(i)}) = u t_i`; no illicit u=1 substitution occurs.
   A point-fixed element can be conjugated by N to fix D. Preservation of D
   forces all factor automorphisms to be the same alpha. Any ambiguity in the
   point-stabilizer action centralizing transitive N and fixing D is identity.

   - If pi=1, the normalized representative t_r=1 forces u=1. A nonidentity
     point-stabilizer element then has nonidentity alpha, and its fixed cosets
     are `Fix_T(alpha)^(r-1)`, bounded by `5^(-(r-1))`.
   - If pi has a fixed coordinate, normalize that coordinate to 1; u=1 and
     one seed per remaining cycle gives at most `n^(c(pi)-1)` points, hence
     fpr <= 1/n.
   - If pi has no fixed coordinate and r>=3, count all representative tuples
     together with u. There are at most `n^(c(pi)+1)` pairs; u is unique per
     tuple and every fixed coset has exactly n representatives. Thus at most
     `n^c(pi)` fixed cosets and fpr `<= n^(c-r+1) <= 1/n`.
   - For r=2 and a coordinate swap, normalized points obey
     `t -> alpha(t)^(-1)` and the square is alpha^2. The meridian's square is
     not one by the Coxeter argument, so alpha^2 is nonidentity. Its fixed
     subgroup has index at least five, giving the required bound. The plain
     swap involution is correctly excluded; it fixes 16/60 A5 diagonal
     cosets.

5. Regular perfect case. If Q is a normal regular perfect subgroup and the
   meridian has a fixed point, conjugate to a point o and identify Omega with
   Q via q -> q.o. The meridian acts by an automorphism alpha of Q. If alpha
   were identity, the meridian would centralize Q and fix o, hence fix every
   point, contradicting nonidentity. Fix(alpha) is therefore a proper
   subgroup. Any proper subgroup of a finite perfect group has index at least
   five, since an index <=4 coset action would give a nontrivial perfect
   quotient of solvable S4. Thus fpr <=1/5; a derangement is even easier.
   This covers the regular minimal normals in HS/HC/TW (and is independent of
   the later C/34 fold-kernel specialization).

6. The remaining arithmetic is sound. Every nonaffine, non-AS ONS case has a
   nontrivial perfect subgroup, so mu>=5. Therefore f<=mu/5 gives
   `mu-3f >= 2mu/5 >= 2`. Under the C/31 source premise,
   `1=mu-3d+sum n_q`, `d<=f`, and `n_q>=0` imply `mu-3f<=1`. For an
   equivariant transitive surjection with fiber e,
   `f_Omega<=e f_Lambda`, hence
   `|Omega|-3f_Omega >= e(|Lambda|-3f_Lambda)`; this correctly excludes any
   actual source action having a primitive nonaffine/non-AS quotient.

INDEPENDENT ORACLE:

- Re-ran the supplied checker with Python 3.14.7; exit 0, reproducing its
  recorded output. Checker SHA-256
  `a2e9ee50b7903cf1a26a5b8424c1ccc8158f2e42e9fae289375d465d51052a80` and
  log SHA-256
  `75eb57703d775380e86e345674bf90448c5844c2c9c49a1031a3fa396959197a`.
- Independently reconstructed A5^2 and A5^3 diagonal coset actions in GAP
  4.12.1 using `RightCosets`, a diagonal subgroup, and explicit coordinate
  automorphisms. The plain coordinate swap gave 16/60 fixed cosets; the pure
  3-cycle gave 21/3600, matching the packet and separately validating the
  common-multiplier convention on actual cosets.

REPLACEMENT ARGUMENT: none; no repair required.

CONDITIONAL SUFFIX THAT SURVIVES:

The primitive quotient reduction and its transitive-refinement consequence
survive exactly as stated, conditional on the C/31 retained-sheet/source-
Euler adapter and the actual marked B4 source identification. This review
does not certify those geometric inputs.

UNNECESSARY DEPENDENCIES:

C/22--23, C/32, C/40, Burau hypotheses, finite representation searches, and
the supplied finite checker are unnecessary for the proof of (A). C/34 is not
needed for the abstract regular fixed-point bound once its elementary
automorphism argument is written as in the packet; it is only the geometric
source consumer.

NON-CLAIMS:

No affine exclusion, almost-simple exclusion, universal C/31 source coverage,
unrestricted JC2 result, or promotion of any named research node follows.

REOPENING CONDITION:

Reopen only if a faithful primitive ONS PA/CD action has a normally generating
meridian with trivial top projection, or if a non-involutive r=2 diagonal
swap violates the alpha^2 fixed-subgroup bound, or if an independent review
finds a missing ONS type or a counterexample to the C/31 retained-sheet
formula. None was found here.

