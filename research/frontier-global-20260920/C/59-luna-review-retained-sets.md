# Independent audit: retained-three-set source-label composition

VERDICT: REPAIR

REVIEWED SCOPE:

I audited only the source-label composition in the two frozen packets: the
well-defined transported sets (R_s), their C/30/C/31 local-count interface,
and the inclusion--exclusion deduction of the ordinary common-moved bound.
The C/21 centralizer equality, its mapping-class/topological proof, C/30
interval/path computations, and C/31's source-Euler theorem are consumed as
explicit premises, not reviewed here.  No subgroup classification or JC2
claim is made.

FROZEN INPUTS:

- research pin: `51f49ac49749a38d2970f967e2e3f881af68dee1`
- `/tmp/sol-retained-three-set-bridge.md`, SHA256
  `759fe6a8a4e35f0967cb1bea5d675bcdb1f118999698a4e8d5ed15ce466289ba`
- `/tmp/sol-half-twist-centralizer.md`, SHA256
  `f683d9ab52bdcbb987fe7bffa3cedd0d9120daf43b619664eb706808fae177aa`
- C/21 blob SHA256
  `74e0e005f1b2b93dbd0a99fa159dd6cc5eef4655d73bfe72e05d936e22eeb3de`
- C/30 blob SHA256
  `ef634b830f326aeac56cb63643951dfbbe867dacb1223eb459b27f1621161b32`
- C/31 blob SHA256
  `1c604866196e191fabf48e7a8360a365f4f876e95c100ad2f6e273a59a303ca4`

The source packet's intended premises are

    Gamma = C_B4(a),    R subset Fix(a),    rho(Gamma) R = R,

the C/30 marked pairs

    cusp -: (a,b),   cusp +: (eae^-1,e), e=c^-1bc,
    node: (c,c^-1ac) or (a,aca^-1),

and C/31's exact retained-label local formula and quartic Euler identity.

FIRST BAD BRIDGE:

The implication in the retained packet's (10), “since each (R_s) is
contained in `Fix(s)`, C/31's local formula says that a retained count for a
pair `(s,t)` is `|R_s intersect R_t|`,” is not justified by those containments
alone at a cusp.  A cusp has one analytic branch at the singular point, while
the transverse slice has two meridian generators.  C/31 supplies one
branch-retention condition, not automatically two independent conditions.

EXACT REPAIR (the source-label compatibility lemma):

For a cusp pair (s,t), let (G_q=\langle s,t\rangle) be the local group and
let (S_q) be C/31's retained set for the unique analytic branch.  The
marked source transport must satisfy

    Fix(rho(G_q)) intersect S_q
      = Fix(rho(G_q)) intersect R_s
      = Fix(rho(G_q)) intersect R_t.                 (L)

This is not an extra retained condition.  Both slice meridians are the two
generic-fibre views of the same connected smooth analytic branch.  The
retained degree-one sheets form a finite local system on that branch's smooth
locus; transport along a path in that locus permutes the retained sheets and
therefore preserves their set.  Thus, after the C/30 common-frame transport,
membership in the one branch condition is independent of whether the local
meridian is represented by (s) or (t), at least on the full local fixed
set.  This proves (L), provided the C/30 paths are the paths used to define
C/31's transported labels.  It does **not** assert (R_s=R_t) globally.

Since (R_s\subseteq Fix(rho(s))) and (R_t\subseteq Fix(rho(t))), their
intersection is already contained in (Fix(rho(G_q))).  Hence (L) gives

    |Fix(rho(G_q)) intersect S_q| = |R_s intersect R_t|.

This is the needed cusp formula, with no invented second analytic branch.
If (L) is not included in the C/30--C/31 source adapter, the packet must
remain conditional at exactly this bridge; the group algebra cannot supply it.

VALIDATED ALGEBRA AFTER (L):

1. For (s=gag^{-1}), define (R_s=\rho(g)R).  If also
   (s=g'ag'^{-1}), then (h=(g')^{-1}g\in C_{B_4}(a)=\Gamma), so
   (\rho(h)R=R) and the definition is independent of (g).  Equivariance
   (\rho(k)R_s=R_{ksk^{-1}}) follows immediately.  Also
   (R_s\subseteq Fix(\rho(s))) and (|R_s|=|R|=d).

2. At a node there are two analytic branches.  C/31 therefore uses the two
   branch sets, and the displayed node pairs give
   (n_0=|R_a\cap R_c|): in the `(+sqrt(3))` pair,
   (c^{-1}ac=a), and in the other pair (aca^{-1}=c).

3. At either cusp, (L) gives the pair formula.  Thus

       n_- = |R_a\cap R_b|,
       n_+ = |R_{eae^{-1}}\cap R_e|.

   Applying (\rho(e^{-1})) to the latter intersection gives
   (n_+=|R_a\cap R_e|), because equivariance sends
   (R_{eae^{-1}}) to (R_a) and (R_e) to itself.  Since (c\in\Gamma),
   (\rho(c)R_a=R_a), while (cec^{-1}=b); hence

       |R_a\cap R_e|=|R_a\cap R_b|.

   Finally δ=`abc` satisfies
   (\delta a\delta^{-1}=b) and (\delta b\delta^{-1}=c) by the Artin
   relations, so equivariance gives
   
       |R_a\cap R_b|=|R_b\cap R_c|.

   Therefore the three C/31 counts are exactly

       n_- = |R_a\cap R_b|,
       n_+ = |R_b\cap R_c|,
       n_0 = |R_a\cap R_c|.

4. If the monodromy action is transitive with μ>1, a point in all three
   retained sets is fixed by the generating meridians (a,b,c), hence by the
   whole image.  Therefore (R_a\cap R_b\cap R_c=\varnothing).

5. Inclusion--exclusion now gives

       |Omega \ (R_a union R_b union R_c)|
         = μ - 3d + n_- + n_+ + n_0.

   C/31's exact quartic source equation is the same right-hand side equal to
   one.  Consequently the retained complement has cardinality exactly one.

6. Since (R_a\subseteq Fix(a)), and similarly for (b,c),

       Omega \ (Fix(a) union Fix(b) union Fix(c))
         subseteq Omega \ (R_a union R_b union R_c),

   so the ordinary common-moved set has cardinality at most one.

CONDITIONAL SUFFIX THAT SURVIVES:

With the repaired cusp label lemma and the explicitly accepted C/21, C/30,
and C/31 adapters, the retained-complement and ordinary-common-moved
conclusions are valid.  Equality for the ordinary common-moved set is not
claimed: the single point outside the retained union may be a missing fixed
sheet for one or more meridians.  The result is only a canonical-quartic
source constraint; combining it with zero/singleton analyses does not close
JC2.

UNNECESSARY DEPENDENCIES:

No braid-generator power relation, subgroup enumeration, C4 descent, or
topological proof of the centralizer is needed in this composition review.
The centralizer equality is needed only as the stated premise ensuring that
the actual peripheral invariance implies well-definedness of (R_s).

NON-CLAIMS / REOPENING CONDITION:

This report does not review C/21's interval or framing work, the mapping-class
centralizer proof in the companion packet, C/30's source-path computation, or
C/31's affine-open/Euler proof.  Reopen the repaired route only with an
explicit marked-source statement proving (L) for the two meridians at each
cusp (or an equivalent C/31 path-compatibility statement).
