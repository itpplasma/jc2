# Independent Luna Low proof audit: T02 elliptic tail

24 September 2026. Fresh audit of the frozen candidate; non-authoritative.

## VERDICT

**PASS**, for the structural reduction and the expressly limited componentwise
single-fibre model stated in the candidate. No unsupported load-bearing
inference found in that scope.

## REVIEWED SCOPE

The exact `mu=11, r=5` S12 carrier: the unchanged original-plane Keller pair
of field degree 11, complete missing support `E(3,2), E'(2,1)`, actual maps
`(w^4,w^6)` and `(U(z),V(z))` with `deg U=5`, generic elliptic fibre, and two
polar sections. I reviewed the new classification of reduced two-component
arithmetic-genus-one fibres; the Hodge-section divisor argument; the
all-integral/no-tail contradiction; and the componentwise marked cover with
pole vector `(10,1)`. S12 is used only at its reviewed source-coverage scope.
The elliptic one-polar result is used only for the all-integral duality/base
change suffix, not as a two-polar exclusion.

## FREEZE AND RELIED-ON SOURCE HASHES

Candidate SHA-256:
`bf8493395a693627db5a00831d1f3ea87a3b1a14c4955b0757b53af430336c8a`.
Candidate freeze SHA-256:
`13da2fab59fefa4784b4b9a705f85358b6e24a2a824488f2378f5f5a1c57a5fc`.
Candidate base commit:
`de4c2a107186eeec260021c83740fa3a409a2290`.
Candidate worktree patch digest:
`8144a98da07e07303cbbe658a7edb724ca3fff392a10e418680639f62c7dcb5e`.

S12 freeze SHA-256:
`392735e1032c04787a55f13c771cead8316bfbd89b5c9851e1b51d21c74decd9`;
its base is `22ab5f66124dcb48d133a94acf256a33e9284522`, and its frozen patch
SHA-256 is `b91e398f23abc011000d531303990a4d3074acd28a7af3f2516765cdec25fbe6`.
The S12 proof, dependency map, prior scoped review, five packet-file hashes,
and all 18 dependency hashes match their freeze (23 listed file hashes
checked). Relied-on exact source hashes:

- `r4-r5-coverage/proof.md`:
  `d7e14fd700f3387cf66d9796106a050fecde51fa06594f78e0b1c062d33a698f`
- `r4-r5-coverage/dependencies.md`:
  `0c0af46bcac96608865c6d105512f4fc976a09a35228c89c4aad202fc6b3d28f`
- `r4-r5-coverage/review-luna-low.md`:
  `35aefc72084b94dfa827e06d5e22fc6b029595fc2744f65764c589d5ac406d51`
- Elliptic all-integral suffix `elliptic-one-polar/proof.md`:
  `9e4ce65f44d436baf7d8299f1e28efdaf9628e3b79144e90b2d89a713e2bbfe7`
- Its scoped review:
  `5bb92a78ce57ab969db1ab493f1b99b9ca5a9123fd95a7d40ea04fad805e7da9`

## FIRST BAD BRIDGE

None found in the reviewed scope.

## EVIDENCE

1. **Fibre types and singularity budget.** For two reduced components,
   `p_a(F)=p_a(C_1)+p_a(C_2)+C_1.C_2-1=1` gives exactly
   `(1,0,1)` or `(0,0,2)`. Adjunction yields relative dualizing degrees
   `(1,-1)` and `(0,0)`. The local S12 fold gives `s^2+q^(r+1)` at an
   `E'` critical root of multiplicity `r`; its delta is
   `floor((r+1)/2)`. Thus an attaching singularity is the `E` node or a
   simple `E'` fold for a rational tail; an `A_3` can supply the two rational
   components' tangency of intersection multiplicity two. Higher delta does
   not fit the stated genus budgets. The distinction between internal
   singularities of the genus-one component and the attaching point is
   respected.

2. **Relative duality and the Hodge divisor.** Connected Gorenstein genus-one
   fibres have `h^0(omega)=h^1(omega)=1`; cohomology/base change gives a
   line bundle `f_*omega` and a nonzero relative section `eta`. On an integral
   fibre its degree-zero dualizing line has no zeros. On the rational-rational
   cycle or tacnode, residue matching (or the local dualizing generator on
   the two branches) makes the section nonzero on each component. In the
   tail case the degree `-1` forces zero restriction to `T`; the degree-one
   restriction on the other component has exactly its one zero at the
   attaching point. Intersecting the divisor with the components, whose
   self-intersections are `-1` for the tail, gives coefficient one. Thus
   `div_Z(eta)` is precisely the sum of rational tails.

   Every such tail meets the retained plane by the complete-missing-prime
   hypothesis. Since `(u,v)` is etale there, `dv` frames
   `Omega^1_(X/A1)`, so `eta|X=a dv` for `a in C[x,y]` and its zero divisor
   is the retained tail locus. A tail makes `a` nonconstant. If there is no
   tail, `a` has no zero and is a nonzero constant. The Keller equation then
   identifies `dv` with a nonzero constant multiple of `eta` on the
   complete generic fibre, which is impossible because `dv` has poles of
   orders `m_i+1` at both polar sections while `eta` is regular. This
   correctly leaves only the rational-tail case open.

3. **Componentwise marked cover.** The arithmetic is internally consistent.
   For `C: y^2=x^3-x`, `x` has degree two; generic `P` of degree five gives
   `v=P(x)` degree ten. The four points over `a,b` have index three and the
   three points over `x=-1,0,1` have index two, contributing `8+3=11` finite
   ramification units. The order-ten pole contributes nine, giving
   `20=2*10` for genus one. `T -> P^1_v` has degree one and no ramification.
   The degree-five graph `U(z)` has, over `u=c`, one double root `v_0` and
   three simple roots `z_i`; assigning the latter to the three `y=0` points
   matches the local fold chart. At the double root the nodal branches are
   each unramified in `v`; the relative dualizing generator is `dq/q`, so
   `dv=dq` has one zero on each branch. These two zeros plus the eleven
   ordinary finite zeros give the required thirteen generic zero units.
   The pole vector `(10,1)` gives pole orders `(11,2)` for `dv`, and
   `8+5-11-2=0` for the generic divisor degree. The four `E` marks occur in
   two equal-value pairs as required by `w^4=c, v=w^6`; the three ordinary
   `E'` marks are distinct generically. The fold point is chosen away from
   all five ordinary values, so the proposed gluing does not collide with
   those marks.

   This checks the displayed one-fibre cover and its ramification/pole/Hodge
   bookkeeping. It does not furnish a family or an actual source.

## CONDITIONAL SUFFIX THAT SURVIVES

If every finite fibre is integral or is of rational-rational cycle/tacnode
kind, the Hodge section has no zero on the retained plane, the polynomial
factor `a` is a unit, and the same mate's two poles contradict regularity of
`eta`. Therefore an actual elliptic-branch source must have a rational-tail
fibre with `div_Z(eta)` containing that tail with coefficient one.

## UNNECESSARY DEPENDENCIES

No generic Picard/Mordell--Weil rank inference, Kodaira table, source
contraction, rational-branch result, or broader JC2 conclusion is used.
The old elliptic theorem's one-polar integrality producer is not applied to
the two-polar carrier.

## NON-CLAIMS

The componentwise model is not a proper surface family, a lift over a base
neighbourhood, an S12 realization, or an original `A2` source; it does not
assert that the degree-zero divisor is principal. No tail is constructed or
excluded, no elliptic branch is excluded, and no JC2 conclusion follows.

## REOPENING CONDITION

Reopen for a concrete family/source lift of the displayed tail while retaining
the same degree-eleven mate, both actual complete horizontal maps, and the
original-plane open; or for a specific defect in the checked local/Hodge
argument. An exclusion must account for the nonzero retained tail locus in
`div_Z(eta)` and cannot discard it by contraction.
