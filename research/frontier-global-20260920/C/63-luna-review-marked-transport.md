# Independent audit — repaired quartic marked transport

VERDICT: REPAIR

REVIEWED SCOPE:

I checked the frozen C/21 source-to-root transport, its Hopfian/unmarked
isomorphism argument, the repaired radial certificate, the C/30 transverse
local subgroup words, and the C/52 retained-label composition.  I also checked
that the C/30 connectors use the common C/21 root frame.  The C/31 general
local-Euler theorem and its same-cusp retention repair are consumed as an
explicit premise; no universal cover or JC2 conclusion is claimed.

OWNERSHIP / FROZEN INPUTS:

The initial ownership check found no C/21/C/30 repair-review artifact, lease,
or active marked-transport reviewer.  The requested research source is
`main@b838f0cfc0fe169842814c832c9782a8448115f0`; the four relevant files are
unchanged at that pin and in the shared worktree.

| file | git blob | SHA-256 |
|---|---|---|
| C/21-quartic-peripheral-words.md | `2aa2753a98ce15c7916a244a18313318adfc01ec` | `74e0e005f1b2b93dbd0a99fa159dd6cc5eef4655d73bfe72e05d936e22eeb3de` |
| C/30-quartic-local-subgroups.md | `fc72ee530c189ef0f2434a232d8950d1113f3d33` | `ef634b830f326aeac56cb63643951dfbbe867dacb1223eb459b27f1621161b32` |
| check_quartic_peripheral_words.sage | `0119844fa608815d26ba6c11cd4c2cc4d0336dfd` | `db3b702c8b9d895885214eed4e13fdc8d80009ae44df559a87ea8b69011c3d2a` |
| check_quartic_local_subgroups.sage | `0e4122f5692e9c8cc0274fc7306c2f8c714a9b2b` | `0faf45eb89dcb475824189567143def6e4cf7beb97f1d057cec3dce47c823488` |

C/52/C/54 were read at their author commit `9aeb0734811ce917a11a63580cccbcadcdb52b84`:
C/52 SHA-256 `8179c2185330a94904848200458658797b4778948c49ecf2056d21dd28f718fd`,
C/54 SHA-256 `0532479ead510d7247638746a3f34171d162f37b0bff66f18b01d676e1070733`.
C/31 is unchanged at b838, SHA-256
`1c604866196e191fabf48e7a8360a365f4f876e95c100ad2f6e273a59a303ca4`.

EVIDENCE — SOURCE/ROOT AND REPLAYS:

* C/14/C20 establish the canonical affine complement abstractly as B4.  C/21
  independently continues three q-fibre meridians at the same p0 and anchor
  and obtains `(A,B,B*C*B^-1)`.  These generate `A,B,C`, so the root map is
  onto.  Composing with the C/14 abstract B4 isomorphism and using that a
  finitely generated residually finite group is Hopfian gives an unmarked
  source-to-root isomorphism.  The repaired distinction between the C/14
  protected lowercase tuple and the root-frame uppercase tuple is correct.
  C/21's parenthetical “Hopfian (equivalently, residual finiteness)” is not a
  literal equivalence; the needed implication is the standard one just stated.

* The C/21 replay command
  `timeout 180s sage .../check_quartic_peripheral_words.sage` exited 0.
  Stdout SHA-256 was
  `dd2abe1bf34c4d558a185da39f4482b1d6782780b02bb8cbfa155fbdae6d7da3`,
  stderr was empty (`e3b0c442...`).  It returned the stated five root-frame
  words, q-fibre triple, `Gamma = <A,C,B*A^2*B>`, and radial bounds on 31
  t-segments.  The interval identity genuinely covers every nonzero complex
  offset with `|r| <= |epsilon|`, so the old C/26 radial-homotopy objection is
  repaired at this computational scope.

* The C/30 replay command
  `timeout 180s sage .../check_quartic_local_subgroups.sage` exited 0.
  Stdout SHA-256 was
  `a151b76b304d024072c9bf0b46ba82e2620db7e5d80407bb87890b4e6eb13c54`,
  stderr was empty (`e3b0c442...`).  It returns the actual pairs
  `(A,B)`, `(e*A*e^-1,e)` with `e=C^-1*B*C`, and the two node pairs
  `(C,C^-1*A*C)` and `(A,A*C*A^-1)`, with the cusp braid and node commutator
  checks.  Hence the local B3/Z2 subgroup words are supported, not inferred
  from longitudinal centrality.

* The scripts remain exact external Sage computations, and their expected
  word assertions are not a kernel proof.  They establish the claimed finite
  root-frame/path output, not retained-source labels by themselves.

CENTRALIZER STATUS:

C/21 proves the finite word statement `Gamma=<A,C,U>`, `U=B*A^2*B`, but only
asserts that the standard half-twist centralizer lemma identifies this with
`C_B4(A)`.  It gives no citation or proof.  C/52 names Fenn--Rolfsen--Zhu
and Liberman--Teicher but explicitly says the exact specialization was not
checked and is consumed from C/21.  C/54 gives a plausible mapping-class
proof, conditional on its collapse map and the diagrammatic identification
`ba^2b -> s^2`; those are not part of the frozen C/21 evidence.  Thus the
retained-set composition below is valid conditional on

    Gamma = C_B4(A),

and that equality should remain an explicit reviewed/imported premise until
C/54's three mapping-class identifications (or an exact primary citation) are
independently discharged.  No centralizer equality is silently promoted here.

FIRST BAD BRIDGE:

In C/52 §3, the implication

    R_s subset Fix(s), R_t subset Fix(t)
      => local retained count for a cusp pair (s,t) = |R_s intersect R_t|

does not follow from those containments.  A cusp has one analytic branch at
the singular point, whereas its transverse generic fibre supplies two local
meridian generators.  C/31's local formula has one branch-retention set at a
cusp, not automatically two independent retained sets.  C/30's word output
alone does not attach either word to C/31's retained local system.

EXACT REPAIR — SAME-BRANCH LABEL COMPATIBILITY:

For a cusp let `H=<s,t>` be the local group, let `S_q` be C/31's retained set
for the unique analytic branch, and let `R_s,R_t` be the C/21-equivariant sets
transported along the two C/30 normal paths.  Add the source-path adapter
claim

    Fix(rho(H)) intersect S_q
      = Fix(rho(H)) intersect R_s
      = Fix(rho(H)) intersect R_t.                 (L)

Proof: C/31's repaired local argument gives a degree-one section over the
small ball for every label fixed by `rho(H)`.  The pullback of the missing
divisor to that section is divisorial; on the irreducible punctured cusp
branch it is therefore either retained everywhere or missing everywhere.
Thus the retained test is independent of which of the two smooth slice points
is used.  C/30's connector is exactly the path to the common anchor, followed
by the straight coefficient connector and the small positive q-square; its
bottom edge is a normal approach to each smooth slice point.  When C/31 uses
these specified paths, the two tests are precisely `R_s` and `R_t`, proving
(L).  This does not assert `R_s=R_t` outside `Fix(rho(H))`.

Conversely, `R_s intersect R_t` is contained in `Fix(rho(H))`, because the two
sets are pointwise fixed by `s` and `t`.  Therefore (L) gives the required
cusp count as `|R_s intersect R_t|`.  At a node there are two analytic
branches; with the same C/30 connector convention their two retained sets are
`R_s` and `R_t`, and the pair intersection is directly the local formula.

VALIDATED ALGEBRA AFTER (L) AND THE CENTRALIZER PREMISE:

For `s=gAg^-1`, define `R_s=rho(g)R`.  If also `s=g' A (g')^-1`, then
`(g')^-1 g` centralizes A and hence lies in Gamma; Gamma-invariance of R makes
the definition independent of g.  It follows immediately that
`R_s subset Fix(rho(s))`, `|R_s|=|R|`, and
`rho(h)R_s=R_(h s h^-1)`.  This is the needed conjugator-equivariant retained
family; it is valid for actual transported source labels, not arbitrary
abstract subsets, once the C/30/C31 path adapter is stated.

The C/30 pairs then give

    n_- = |R_A intersect R_B|,
    n_+ = |R_B intersect R_C|,
    n_0 = |R_A intersect R_C|.

For the second cusp, applying `rho(e^-1)` first gives
`|R_{e A e^-1} intersect R_e|=|R_A intersect R_e|`; since `C in Gamma` and
`e=C^-1 B C`, this has the same cardinality as `|R_A intersect R_B|`.
The braid rotation `delta=ABC` conjugates `(A,B)` to `(B,C)`, giving the
second equality.  If the action is transitive with degree `mu>1`, the triple
intersection of retained sets is empty.  Inclusion--exclusion and C/31's
exact Euler equation then yield

    |Omega \ (R_A union R_B union R_C)| = 1,

and hence the ordinary common-moved set is of size at most one because
`R_s subset Fix(rho(s))`.  This suffix is mathematically sound after (L) and
the explicitly reviewed source adapters.

CONDITIONAL SUFFIX THAT SURVIVES:

The root-frame finite transport, local subgroup words, equivariant-set
algebra, retained complement-one identity, and common-moved-at-most-one bound
survive with the stated conditions.  The zero/singleton permutation
obstructions and pure-braid consumer are separate results; no unrestricted
cover exclusion follows here.

UNNECESSARY DEPENDENCIES:

No C/14 protected-generator identity is needed for a root-frame theorem once
the unmarked source-to-root isomorphism and actual root marking are supplied.
No centralizer citation is needed if C/54 is independently completed, but the
equality itself is necessary for conjugator independence.  No cover
enumeration or C/29 character argument is used.

NON-CLAIMS / REOPENING CONDITION:

This is not a PASS for the source adapter or C/31's independent theorem.  Do
not promote C/52 until a reviewed field/lemma states that the C/30 connector
paths are the C/31 branch-label paths and proves (L) for both cusp pairs; and
until `Gamma=C_B4(A)` is either independently proved (including C/54's
collapse/lift step) or imported with an exact checked citation.  The report
does not identify arbitrary exported quartics with the canonical model and
does not prove C4 or JC2.
