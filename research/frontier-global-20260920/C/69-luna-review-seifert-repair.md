# Fresh Luna review — Seifert source repair

VERDICT: REPAIR

REVIEWED SCOPE: the new relative embedding of the actual covered exterior in
the C/03 canonical boundary, the arbitrary-complement gluing quotient, the
incidence graph, and the resulting one-place/genus claims for missing primes.
The orbit arithmetic and the exported infinity-word applicability are left
conditional, as in the candidate.  The original source-filling failure in
C/58 was checked independently and is not treated as a premise repaired by
the candidate merely by citation.

FIRST BAD BRIDGE: Section 4 says that applying Section 3 to “this normal
circle-bundle piece” automatically forces the compact normalization of every
missing prime to have genus zero.  The conclusion is correct, but the
candidate does not explicitly identify a codimension-zero Seifert submanifold
of the canonical boundary, with all finite crossing points removed, nor apply
the arbitrary-gluing quotient to that submanifold.  Without that step,
attaching finite exceptional/plumbing pieces could not simply be ignored.

EVIDENCE: independent SNC collar reconstruction of the relative exterior
piece; a van Kampen graph quotient valid with arbitrary (possibly
non-injective) boundary maps and disconnected complements; an incidence
graph calculation; and the normal-circle-bundle quotient supplied below.

REPLACEMENT ARGUMENT: for a missing prime, remove small discs from its smooth
strict transform at every finite crossing/resolution point and at infinity.
Its unit normal circle bundle is a connected codimension-zero Seifert piece
P_j in the canonical boundary, with boundary tori at all removed points.
The same gluing quotient gives
pi_1(Z_can) ->> Q(P_j)=pi_1 of the capped compact normalization.
If Z_can is S^3, that surface group is trivial, so the normalization has
genus zero.  The incidence graph then gives one infinity place under the
connected-exterior hypothesis, hence its affine normalization is A^1.

## Frozen inputs and independent provenance

- Candidate packet: `/tmp/astra-seifert-source-repair.md`, SHA-256
  `960dc9ca4dba8615f63064d3522333360739e1a04b578e918798799651a3bab6`.
- Research checkout: `/home/ert/proj/jc2`, inspected at local `HEAD`
  `c4783730f8ef6a3e07ed18ee5111c037ea3fbeeb`; its worktree has unrelated
  edits/untracked files.  The candidate's original source pin is
  `51f49ac49749a38d2970f967e2e3f881af68dee1` (later note pin
  `6800ffe228797510956503e802c8c0810414fa58`).
- C/03 current SHA-256:
  `0ad3c6510bf154b5c16f73513047477d8f5ed40586f0f339eb814abce6cfe302`.
  C/04b current SHA-256:
  `07a61ab6f3a40e764e4c847dcf7afe3bac6c00f3ce14d9930f11ec5e5beb5f03`.
- Original C/58 source-filling audit current SHA-256:
  `fc0eedcaff416354f5e34c23ba2c1faafc5bf65ed5a3fb37060c8b991436dc99`.
  Original torsion/17 source SHA-256:
  `4e215cde0bafdfa82a31f66ad2eedd3a59b0947f9448b3528c0f9c34e1c04211`.
- C/14, used only for the candidate's optional quartic connectedness
  paragraph, SHA-256 `2a0b7821343248863723f1566e5c49b1ca0e1487954a00aaceb4b380be8bf233`.

## Relative exterior embedding: passes, but independently

Let X be the smooth SNC surface in C/03, with E_miss the full inverse image
of the closed missing set, including all exceptional curves over finite
points and all components over target infinity.  Pick a large regular value
R for the target radius and a tube N(K) around K=D intersect S_R.  The
compact knot exterior E_K=S_R minus the interior of N(K) is contained in V.
Over it, X is unchanged by the resolutions, so its inverse image is the
genuine unbranched finite cover M-tilde.

Independently of C/03's global boundary assertion, pull back the FS norm of
the infinity section.  Near E_infty its local expression is a positive smooth
unit times a monomial in the squared moduli of the SNC coordinates.  A common
sufficiently small positive level is therefore a collar of E_infty.  Taking
the level corresponding to R makes its part over E_K exactly M-tilde.  Every
other missing component maps into D; its tube can be chosen so that its
intersection with this level lies over N(K).  Compatible local plumbing tubes
at crossings then give a regular neighborhood of all E_miss while leaving the
M-tilde part untouched.  Thus

    Z_can = M-tilde union_(boundary tori) C.

This is a valid relative refinement of the C/03 construction, not something
certified merely by the earlier C/03/C04b review.  It requires the actual
finite normalization and full missing-set marking; it is not a statement
about an arbitrary Dehn filling with the same passport.

## Arbitrary gluing quotient: passes

Let M be any connected compact 3-manifold with nonempty torus boundary,
embedded in a connected closed Z, and put

    Q(M)=pi_1(M)/normal_closure(images of all boundary-torus groups).

Use the van Kampen graph of spaces for M and the connected components of its
complement.  Map pi_1(M) to Q(M), every complementary vertex group to 1,
and every stable letter to 1.  Each edge group maps to 1 because its image
in M is killed in Q(M), so all gluing relations hold.  The map is onto.
No boundary inclusion needs to be injective, and disconnected complements
are handled by the graph rather than by an invalid one-piece collapse.

For a finite Seifert cover M_i of the torus-knot exterior, kill the regular
fibre and all boundary curves.  A section over the punctured base gives

    Q(M_i) = <a_l,b_l,q_r | q_r^alpha_r=1,
                 product_l [a_l,b_l] product_r q_r=1>
            = pi_1^orb(Bhat_i).

Therefore Z_can=S^3 forces this orbifold group to be trivial for every
connected M_i: the capped base has genus zero and at most two existing cone
points, with coprime orders if there are two.  The triangle-group matrix
witness in the candidate is correct (its displayed matrices have traces
2 cos(pi/q) and 2 cos(pi/r), determinant one, and exact projective orders),
but the quotient argument already suffices for the stated obstruction.

## Incidence graph: passes under its stated connectedness hypothesis

Suppose M-tilde is connected and has b boundary tori.  If C has c connected
components, every C_j meets M-tilde because Z_can is connected.  The graph
with one M vertex, one C_j vertex, and one edge per gluing torus has first
Betti number b-c.  Killing all vertex groups in van Kampen gives

    pi_1(Z_can) ->> F_(b-c).

Thus a simply connected Z_can forces b=c, and every C_j meets M-tilde in
exactly one torus.  This does not use incompressibility, irreducibility,
solid-torus hypotheses, or any particular filling slope.

For a missing prime E_j, its smooth strict transform in X is connected.
After deleting small discs at its finite crossings/resolution points and at
all infinity points, its normal circle bundle is connected and lies in C.
Every infinity place supplies a distinct boundary torus of M-tilde, while
the connected circle bundle places all such tori in one C_j.  Hence the
graph conclusion forces one place at infinity per missing prime whenever
M-tilde is connected and Z_can is simply connected.  A singular prime is
not thereby identified with its normalization, and no smooth embedded disc
has been proved.

## Exact repair of the genus step

For each E_j, retain the normal circle bundle P_j over the strict transform
with all the above finite and infinity discs removed.  P_j is a compact
Seifert piece with torus boundary.  Apply the arbitrary-gluing quotient to
P_j itself inside Z_can, sending every complementary component to 1.  Its
quotient kills the fibre and every puncture loop, so

    Q(P_j) = pi_1(compact normalization of E_j).

If Z_can=S^3, this group is trivial, which forces compact normalization
genus zero.  This argument remains valid if finite plumbing pieces are
attached elsewhere: they are in the complement of P_j and are killed by the
same quotient.  Combined with the one-place result, the affine normalization
is A^1.  The source prime itself may still be nodal/cuspidal; smoothness or
normality is required before asserting E_j=A^1.

## Conditional suffix and non-claims

The corrected genus/orbifold test survives arbitrary gluing once the actual
relative decomposition and labels above are supplied.  The old missing-disc
longitude formula and the `q_O` table do not follow: singular primes need
not be solid-torus caps and source framings need not be target zero framing.
The optional claim that the canonical quartic's exterior cover is connected
uses an additional radial/Zariski--van Kampen adapter and C/14; I did not
promote it here.  Thus the one-place conclusion is conditional on connected
M-tilde (or needs a separate multi-component incidence argument).

No universal T2+T3 contradiction, source-independent sphere obstruction,
smoothness of missing primes, longitude/framing identity, or unrestricted
JC2 conclusion is certified.

UNNECESSARY DEPENDENCIES: the old Dehn-filling slopes, retained maximal-set
assumption, and C/58's failed disc/framing bridge are not used by the
abstract quotient.  C/03/C04b are used only as geometric context; the
relative level/tube argument above is the independent check requested here.

REOPENING CONDITION: supply a proof for connectedness of the actual
restricted exterior (or a multi-component graph variant), and source-labelled
normal/framing data before using any numerical missing-filling orders.  If a
purported application lacks the full SNC missing-set construction, discard
the relative decomposition rather than infer it from monodromy cycle sizes.
