# Final proof-audit: actual E8 disjoint-pair source exclusion

Date: 21 September 2026. Scratch review only; no repository or Git state was
changed.

## Frozen inputs and scope

* Connected actual ADE composition C250:
  `research/frontier-global-20260920/C/250-luna-final-disjoint-ade-template.md`,
  SHA-256 `e3c9c4622166043ee85d61347d4879dfcdd4d966c7c2ba29223f964b4f3e2f73`.
* Uniform actual based adapter:
  `astra-uniform-ade-marked-source-adapter.md`, SHA-256
  `1878a71585d28f500ce4ea0a8a6b783bdeb305ccae5ab4dc6e276b02779d6f3c`,
  with independent review SHA-256
  `418cf616615ea8c43b97e4dce84e59942e75f27b96a444e5a25ffe81288cf052`.
* Corrected E8 finite-action/ribbon consumer:
  `sol-e8-ribbon-producer-v2.md`, SHA-256
  `30f0fd62c28318c02f16fd45296c66707c7bf682372d2904647b97a45e0ec996`,
  with final scoped review SHA-256
  `8e3a895f25028ecd00a20e838e5d5db48187b2e5d3cccb3964a97458bc1c69ef`.
* Actual-source inputs: C31 SHA-256
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`,
  C126 review SHA-256
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`,
  C201 SHA-256
  `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`,
  and C202 review SHA-256
  `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.

The review concerns an actual Keller map of generic degree `mu>1` whose
COMPLETE reduced nonproper divisor is exactly two disjoint irreducible curves,
each normalized by `A1`, and whose actual connected vanishing-cycle graph is
E8.  It does not claim a universal exclusion for arbitrary disjoint curves or
an abstract E8 incidence diagram.

## Verdict

**VERDICT: PASS, for every actual E8 pair in that exact complete-divisor
scope.**  The C250 output has `N=4`: each selected fibre has four nodes, and
the two actual four-vertex colour systems form the connected E8 tree.  The
adapter supplies a literal common based frame; the corrected E8 theorem then
supplies the fixed-support bound needed by the original source Euler ledger.

## Composition audit

1. C250 is an actual-target producer, not a homology-to-graph promotion.  Its
   noncoordinate common-pencil theorem gives two actual nodal fibres, a
   genus-four one-puncture regular page, and a connected geometric E8 system
   with one transverse crossing per edge and no other crossings.  E8 is only
   the `N=4` case.  C250's coordinate alternative is not used; a coordinate
   fibre has `N=0`, so it cannot satisfy this E8 input.  A theorem for all
   disjoint pairs, without the E8/noncoordinate hypotheses, would still need
   the separate coordinate-case consumer and is not proved here.

2. The uniform adapter applies to this actual graph.  Since E8 has one
   trivalent circle and all other circles have degree at most two, the actual
   positive oriented ribbon is uniquely identified with the frozen E8 model,
   up to the allowed global orientation/colour convention.  C224's actual
   integral basis makes the ribbon neighbourhood genus four with one boundary;
   its complement is the outer annulus.  The adapter's affine section and
   relative node-collar squares identify the model face tails and positive
   node meridians in one common frame.  Thus the model words, not merely their
   conjugacy classes, hold in the actual complement group and generate it.

3. The v2 E8 theorem's hypotheses match that frame: ten actual generators
   `s,t,Z,A,D,F,P,B,C,E` act transitively on the `mu` source sheets; the eight
   pairs

       (s,Q^-1 s), Q=Z,A,D,F;
       (t,Q^-1 t), Q=P,B,C,E

   are literal same-frame positive branch-meridian pairs.  At each actual
   ordinary node, C126 supplies disjoint moved supports; the two branch
   meridians of the same irreducible component are conjugate.  The v2 packet
   changes only the previously invalid carrier proof, while preserving the
   word table and pair convention used by the adapter.  The final review's
   finite-action check was rerun here with `sol-e8-ribbon-check.py`, exit 0.

4. For completeness, the corrected carrier argument really yields the exact
   bound.  Put `u=|Supp(s)|=|Supp(t)|` and `E_Q=Supp(Q)`.  Each pair gives
   `|E_Q|=2u`; only leaf containment is needed.  The F-leaf contains both
   base supports.  From

       E=T(F)F^-1,  D=S(E)F E^-1,  C=T(D)E D^-1

   all of `E,D,C` lie in `E_F`.  The long-arm identity

       S(C)D C^-1 = D F Z F^-1 D^-1

   puts `Z` in `E_F`; equal carrier sizes give `E_Z=E_F`.  `S(P)=ZP`
   gives `E_P=E_F`.  Finally `B=T(A)A^-1` and the exact word identity

       A^-1 S(B) A B^-1 A = D F Z F^-1 D^-1

   give `E_A=E_F`.  Hence every generator is supported in the same invariant
   carrier.  If `u=0`, transitivity on `mu>1` sheets fails; otherwise
   transitivity forces `E_F=Omega`, so

       |Supp(s)|=|Supp(t)|=mu/2,
       |Fix(s)|=|Fix(t)|=mu/2.                         (1)

   No internal carrier was assumed to contain both base supports; this is the
   repaired F-leaf-first proof.

5. The source Euler arithmetic is literal and uses the actual source, not a
   transported or virtual action.  For `nu_0=nu_1=4`, C31/C126 give

       chi(D_i)=1-nu_i=-3,
       chi(D_i^sm)=1-2nu_i=-7,
       chi(A2\(D_0 union D_1))=nu_0+nu_1-1=7,

   and each node of `D_i` has exactly `2d_i-mu` source points.  Therefore

       1 = 7mu - 7d_0 - 7d_1
           + 4(2d_0-mu) + 4(2d_1-mu)
         = d_0+d_1-mu.                                 (2)

   Thus `d_0+d_1=mu+1`.  At a smooth point of `D_i`, its positive component
   meridian is `s` (respectively `t`) in the same adapter frame, so the
   retained smooth degree satisfies

       d_0 <= |Fix(s)|=mu/2,
       d_1 <= |Fix(t)|=mu/2.

   Hence `d_0+d_1<=mu`, contradicting (2).  The contradiction is valid for
   every `mu>1`; if `mu` is odd, (1) already cannot hold.

## Scope boundary

This closes the actual complete-divisor E8 sector under C250's hypotheses,
including all actual E8 ribbon wirings because the ADE ribbon rigidity and
collar adapter are supplied.  It does not exclude every arbitrary disjoint
pair, every abstract E8 group action, non-E8/noncoordinate pairs, reducible
divisors, or a universal theorem inferred from graph incidence alone.  The
coordinate branch is not a hidden gap for E8 (`N=4` versus coordinate `N=0`),
but it is outside this composition's general disjoint-pair claim.

**FIRST GAP:** none in the stated actual-E8 complete-divisor composition.
Reopen if the producer supplies only an abstract graph, if C126's disjoint
support conclusion is unavailable for the eight literal node pairs, if the
adapter's common section changes the positive word convention, or if `D_0`
and `D_1` are not the complete nonproper divisor.
