# R16-P3 handoff: finite-image contracted attachments

2026-09-16. Assigned worker branch:
worker/r16-p3-finite-image-attachment-20260916

## Terminal verdict: OPEN

No proof excluding all such attachments for an actual polynomial Keller map
has been obtained. No polynomial Keller counterexample is constructed. No
unrestricted inverse polynomials are claimed. The explicit local model has
field degree four but is only regular on the cylinder D(x); it fails the
original polynomial-plane contract at two explicitly computed affine poles.

This is a worker handoff, not a replacement for the controller's PLAN.md.
No main/sibling branch, terminal graph node, gate registry or formal producer
was modified. All new mathematical arguments remain AUTHOR-PROOF until an
independent reviewer checks them. The finite regressions certify their stated
computations, not the unrestricted theorem or every geometric argument.

## Delivered results

1. EXACT FINITE-IMAGE LOCAL MODEL, note 01.
   P=u+w^3-3w-1, Q=uw+3w^4/4-3w^2/2, x=u, y=u^-1+uw.
   The selected E really maps onto a finite nonproper curve. On the actual
   selected blowup cluster a_E=m_E=2, E^2=-8, c_E=2 and valency 4. Its
   neighboring (a,m) values are (5,0),(5,6),(5,6),(3,2). The positive exits
   are respectively infinity-contracted and finite-contracted. The finite
   exit is forced by simultaneous coordinate-zero SNC; it is not gratuitous.
   The full displayed 13-component source intersection matrix is included.

2. TANGENT-EXIT LEMMA ON AN ACTUAL KELLER SOURCE, note 02 section 1.
   Conditional only on the existence of a suitable nonlinear finite-image
   E, an affine target-coordinate choice tangent to its smooth image forces
   a positive finite-contracted exit in the required adapted resolution.
   Its excess a-m=1 persists under the necessary node blowups along E.
   This explains why local etaleness alone cannot rule out these exits.
   The lemma does not produce the initial finite-image E for a Keller map.

3. FINITE-CLUSTER NECESSARY CONDITION, note 02 section 2.
   For a connected finite-contracted cluster with external a=m neighbors,
   the exact matrix identity is
       M(b-1)=(-2-B_i^2+o_i+c_i)_i.
   If every self-intersection is <=-2, negative definiteness and integral
   labels imply every b_i<=0. A positive finite exit therefore requires a
   (-1)-curve in its contracted cluster. The model's forced (-1) leaf proves
   why this is not a blanket minimality argument or the desired exclusion.

4. ORIGINAL-SOURCE REALIZATION OBSTRUCTION, note 02 sections 3-5.
   For the finite normalization Y in the ORIGINAL field of a full Keller
   source U=A2, the missing prime-divisor classes form a free basis of Cl(Y).
   A nonzero principal relation would give a nonconstant unit on A2.
   The model violates this exactly: its missing E=div_Y(u) is principal,
   and its actual source D(u) has the nonconstant unit u. It cannot be made
   an affine plane by merely renaming coordinates. In the specified original
   x,y coordinates P,Q have affine x=0 pole orders 6 and 8.

5. COMPLETE PUNCTURE/RESIDUE MATCHING, note 03.
   The model's generic P-fibre is K[w,A(w)^-1], A=p+1-w^3+3w, with
   q=(p+1)w-w^4/4+3w^2/2 and dq=A dw. It has three separate e=2 finite
   punctures and one order-four pole. Componentwise principal parts,
   polynomial boundary values, the full transverse residue lattice and
   even a localized native polynomial-primitive homotopy are compatible.
   U2's graph premise fails exactly: q_E is not in C(p_E), and the
   nonproper curve is nodal, not isomorphic to A1. No trace cancellation,
   finite jet cap, or auxiliary original-field identification is used.

## Required readings and scope

Main was fetched at 9da00616268507be84b6c548bdf1ef222c43dde5 and rechecked
unchanged before the evidence push. The target branch was absent and was
created from that main. Live P1/P2/U2/C0 heads were fetched; pins are in 00.

Mathematical source notes read in full:
- R15-P2: 01-05 and STATUS; its boundary checker was also inspected.
- R15-P1: 00-05 and STATUS.
- U2 continuation: 00-06 at 041f533d5d13027f2395a35e04ce250125de9e8d.
- Controller's pertinent reviews: 02, 07 and 08 at the recorded C0 head.
- Current main PLAN.md, AGENTS.md, and the relevant proof-graph nodes.

The source packets' reported large test counts are not represented as rerun
here. No whole-repository gate, Lean build, independent review or freeze was
performed. Shell GitHub access failed DNS; all repository reads/writes and
actual pushed commits used the authorized GitHub connector.

## Executed exact evidence

Command:

    python check_attachment.py > attachment-results.json

Result: 251 exact assertions PASS, Python 3.13.5, SymPy 1.14.0.
The committed JSON contains the same result data with compact matrix layout.

Executed script SHA256:
    a3bc87afc25ab05d488ca6ec068086995d6db6a139c9ab8fe59a93742986b984
Executed script Git blob SHA:
    8d9e17c87a4e05142eada90b1dc74993a1cb15a8

The pushed checker was fetched again and its Git blob SHA matched the
executed file byte-for-byte. The script includes independently computed
quartic discriminant and native Jacobian oracles, blowup congruences rather
than just a hard-coded lattice, neighboring fibre and index equations,
principal parts, finite-pole rejection, and four separate inverse checks on
an automorphism control. Those four inverse checks do not concern the
noninvertible localized model.

## Pushed checkpoints before this handoff

- 5c13233a5a41872b2c26c9018941f43ed109e6d8: provenance and first exact model.
- 788876dc5385f3ee3c1d090cebf0c080134c450b: full finite-image attachment model.
- de4a0f96610e72b0e78cb5e26fbb706c598b1a1f: actual-source geometric constraints.
- 9a376fe6cde908d541842d03f040d650986ab74c: P1/U2 puncture and realization audit.
- 56c05e7d79f86d36db5fede15c6042534b6a9d1a: exact checker.
- ecaa90f1ab57dd27677ed9b33f494de028a14740: complete executed evidence data.

## Exact remaining obligations; no hidden terminal promotion

(A) Derive a forbidden finite affine pole, a nonzero relation among the missing
    divisor classes, or another actual-source contradiction for EVERY relevant
    contracted attachment. The exact local model and tangent-exit lemma show
    why replacing this with local incompatibility is invalid.

(B) Even after (A), supply coverage of all hypothetical nonautomorphisms.
    Controller review 08 explicitly says it has not proved that every such
    map supplies an E with c_E>=2. Do not infer elimination of ALL finite-image
    configurations merely from the scoped positive-exit theorem.

(C) Only after obtaining original field degree one may the reviewed
    degree-one/four-inverse consumer be activated.

A possible class-group consumer is also written out: torsion of K_Y would,
using the actual missing-divisor basis and ramification divisor, force finite
unramifiedness and degree one. No torsion proof is supplied by this packet.
The canonical class must not be declared principal merely because it is
represented by the divisor of a rational top form.
