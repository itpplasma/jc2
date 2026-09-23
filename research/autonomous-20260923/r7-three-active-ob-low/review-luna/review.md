# Fresh independent review: VLN (three-active C1, C2, L support)

| Item | Finding |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE.** I found no invalid bridge in Theorem VLN. |
| Exact scope | Plane Keller map of any finite degree with ramified support exactly the stated union, up to affine change; inactive extra target components only at the reviewed S6 purity scope. The conclusion is that this exact active support cannot occur. This is not JC2. |
| Frozen input | Base `3b450b37f4eb5cf7e227326eb9d2e531506301ee`; candidate patch SHA256 `52491949b283d59736cff78cdb72a99a8be408c259073cbe97127eb698e0e089`; reviewed proof SHA256 `d0a7040985fa47e02d747bad04f6f448f0fc0d1c1e1af0ce0e248dbbdde4e66c`. |
| Decisive argument | The retained vertical-fibre mapping-torus presentation becomes the pair-complement presentation times a free central `Z_L` exactly after imposing the local C1 branch commutator. OB gives disjoint supports for the two C1 branches, while reviewed Theorem M makes their images equal; each must therefore be trivial, contradicting C1 being ramified. |
| Independent checks | Re-ran the exact geometry Sage check and the corrected marked generic-projection Sage check; both exited 0. The earlier unrestricted marked equality attempt exited 124 and is correctly disclosed as incomplete, not evidence. |

## Reconstruction of the vertical-fibre presentation

For the monic quartic `f=f1 f2`, a generic vertical fibre has four punctures and group `F4`. The finite exceptional x-values are the node of C1 (`-1`), its vertical tangency (`0`), the C2 cusp (`-2/3`), and the three roots of the displayed mutual-intersection resultant. Since f is monic, roots do not escape at finite x. The section can be chosen outside a disc containing the roots, or by the stated root bound, so the split free base group and based braid actions have a common connector convention.

Filling every exceptional fibre yields `G0=<F4 | beta_j(v)=v for all j and fibre generators v>`. For the complement with `L:x=-1` retained, only its base lasso survives; call its lift `t`. Thus `G+` has the relations for all other fibres and `t^-1 v t=beta_-1(v)`. This retains the C2 cusp, C1 tangency, all mutual nodes, and both L-C2 nodes. No extra relation at infinity belongs to this affine complement.

Near `x=-1`, only the two C1 roots collide. The C2 roots are single-valued and move in disjoint discs, so the lasso is a full twist on the two C1 punctures and is trivial on the other two. In an adapted fibre basis `(a,b,c,d)`, the action is conjugation of `a,b` by `h=ab`, fixing `c,d`. Its action-relators are equivalent to `[a,b]=1`: if a is fixed by conjugation by `ab`, then `a` commutes with `b`; conversely commutation makes the full twist the identity. Consequently adjoining `[a,b]` to `G+` both restores exactly the missing `beta_-1(v)=v` relators of `G0` and makes t commute with every fibre generator. There is no relation killing t, so the quotient, with meridian markings, is `G0 x Z_L`.

## Actual Keller-source application

At the ordinary triple point `n=(-1,0)`, the three branches are C1+, C1-, and L with distinct tangent directions; the C2 branches there are distinct smooth points away from n. On each local orbit over n, a point of the original source is an etale singleton. A point in the missing divisor lies on one analytically unibranch missing curve by Theorem A, and its image germ lies over a single target branch. The local cover therefore extends across the other branches, whose meridians fix that orbit. This is precisely OB, including when the third active branch L is retained; it gives disjoint supports for `rho(a)` and `rho(b)`, hence `rho([a,b])=1`.

Theorem M at `e0=1` applies to the pair `(C1,C2)` and states that its C1 meridian is central in `G0`. The isomorphism above sends the fibre loops a and b to this same meridian in the pair factor and to zero in the L factor. Therefore `rho(a)=rho(b)`. Equal permutations with disjoint supports are both the identity. All C1 meridians are conjugate, so C1 is unramified, contrary to the stipulated active support. The source budget is unnecessary and is not misused.

The closest graph-peeling control is correctly distinguished: it requires transverse intersections and an infinity condition, both absent here. The argument instead proves a marked quotient only after the specific OB commutator, and it does not assert an unquotiented product split.

## Oracle and scope notes

`timeout 120 sage check_marked.sage` exited 0. Its simplification gives the marked quotient `Z^2 x B3`; the explicit collection checks both geometric triple-point C1 words and all C1 strand meridians against the central C1 coordinate, verifies that adding the retained L meridian changes the value, and includes the noncommuting three-line local control when OB is omitted. The earlier timed-out unrestricted word-equality attempt is explicitly superseded by this central-letter collection. `timeout 120 sage check_geometry.sage` exited 0 and confirmed the resultant, discriminant, and two parametrizations. These are corroborating checks; the universal implication is the analytic vertical-fibre argument above, and the check is scoped to the computed generic projection.

The dimension-two inputs are explicit: Theorem A/OB for the actual plane source and the affine plane-curve complement presentation. The 3D normalization control has neither this missing-curve conclusion nor a plane-curve complement group. No dimension-free implication is used.

## Frozen provenance

The packet's `freeze.json` records the input hashes. I checked the base and candidate-patch digest against the assignment. The reviewed source digests agree with that manifest:

- Theorem A proof/review: `6f59a9ac5f01bfb142130fbb7e36b3631a40b13a0b5e07672c8397b9a9cf7b79` / `f9f74db9a04fa10a0b497263d9d0d2831889ad983094cd1ed23a7b0e59153e35`.
- Theorem M* proof/review (special-point source for local OB): `8e8492522a4f6737b3bcc62664181e93f50a4fc54d73024b3cc37c3f09d081bb` / `339244f394682d490494dbd2bb2ac4f02b05d166e87f53931bf107b9b728e8b2`.
- Theorem M pair proof/review: `aa943e779f5370ca82b6b55e138414f345234c504468b0f9c6c0e6d6a6774cc1` / `c9a11b2954558becc634defa607732e6935b57612bcfcd52b01dd3414bfb890c`.
- Graph-peeling control proof: `090baf31e3b14c5a37b151341ff699d6a880497bce216fe0e1911505b20a9f29`.

No authoritative plan, graph, registry, or route-ledger edit was made.
