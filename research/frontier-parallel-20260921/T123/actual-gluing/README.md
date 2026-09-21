# T123 actual gluing: proof packets, exact tests, and the unclosed source step

21 September 2026. Independent T123 author work, not independent review.

**Unrestricted JC2 and universal T1/T2/T3 incompatibility remain OPEN.**
This directory supplies five precise author proofs and finite arithmetic
controls. It does not claim that all higher singularities, special infinity,
or reducible nongraph cases have been excluded. No result is self-promoted.

## What changed

1. **Actual, not reembedded complements.** Packet 01 proves that an actual
   embedded torus-boundary piece M in S3 has a solid-torus complement at T_j
   whenever its quotient by all OTHER boundary-torus groups is noncyclic.
   For a planar Seifert piece with two exceptional fibres this holds at
   every boundary. Its actual cap slopes must then be regular and obey the
   displayed signed determinant. A gluing of two trefoil exteriors is an
   explicit control: individual embeddability and zero first homology do
   not certify the glued manifold as S3.
2. **Minimal-source caps and their meridians.** Packet 02 uses the precise
   relatively minimal plane-source resolution scope of Borisov's finite-arm
   theorem. The new relative source application identifies the finite
   linear-plumbing caps and computes their primitive meridians:

       lambda = alpha*d - (b0*alpha-beta)*h0.

   Actual collar matrices and residue/framing data must still be exported;
   they are not inferred from an abstract passport. The relative cap
   exhaustivity argument is a load-bearing independent-review target.
3. **Complete Seifert solid-filling test.** Packet 03 handles every genus,
   every number of existing cones, and fibre and non-fibre slopes. In the
   non-fibre case, S3 requires genus zero, at most two total genuine cones,
   and absolute filling determinant one. In the fibre case it requires
   exactly one fibre filling, no existing cones, and regular remaining
   fillings. The input is an actual whole-Seifert piece with solid caps.
4. **A source/canonical coupling.** Packet 04 derives, from its literal
   marked ramified corner and full-tail adjunction,

       e*a = alpha*(p+q)-1,
       lambda = a*h0-alpha*h.

   Thus a regular missing filling (a=1) forces e=alpha*(p+q)-1 and a
   finite tail of length at most one. An exterior already carrying two
   exceptional fibres forces this at every missing cap, under the stated
   whole-exterior and corner hypotheses. The marked corner is a separate
   geometric input in that packet, not a universally constructed normal form.
5. **Coprime-infinity source producer.** Packet 05 constructs that corner
   and its actual fibre marking for a COMPLETE irreducible divisor of
   coprime degrees 2<=p<q, with arbitrary finite singularities. It uses an
   explicit target tube, actual exterior surjectivity, retained-deck Euler,
   and the divisor of the pulled-back Keller volume form. This closes the
   extra corner premise within that class at author scope; special m'>1
   and reducible divisors are not included.

## Exact scope boundary

For the complete irreducible coprime class, packet 05 supplies the marked
corner in the following chain. Outside that class it remains an input.

The logical chain is

    actual plane-source/minimal-resolution data
        -> actual cap topology and meridians (02, review pending)
        -> exact Seifert T3 test when the WHOLE exterior is Seifert (03)
        + literal compatible corner and N=1
        -> ramification/tail restrictions (04).

Packet 01 provides an alternative actual-cap rigidity test without the
minimal-source theorem, but only under its noncyclic partial-boundary
condition. Neither route replaces arbitrary complementary pieces by
solid tori without a proof. No target zero-framing is guessed.

The remaining source-forcing task has two distinct parts:

* For special-infinity graph manifolds and higher singularities, obtain
  the complete actual marked gluing or a source theorem bypassing it.
  A single Seifert subpiece does not inherit whole-exterior centrality.
* Prove that every genuine degree-mu>1 record satisfying T1 and source
  Euler fails those actual filling tests, or derive a contradictory
  global Euler inequality. The local positive corner example in packet
  04 shows that the new equations alone are not contradictory.

The ordinary/first-E6 graph-dual, nodal-contact, Chebyshev, and rigid
configuration work of other controllers has not been duplicated or
replaced. Source pins were refreshed and changed dependencies inspected.

## Verification

Run from this directory, with the Python standard library only:

    python check_actual_gluing.py > validation-replay.json
    cmp validation.json validation-replay.json
    python -m py_compile gluing_core.py check_actual_gluing.py

The test was run twice with byte-identical output; both files compiled.
Remote Git blob IDs for the five proof packets and two code files match
the local delivery files; the executed code is the committed code. The
receipt records their full hashes. This does not test the topology proofs.

The 106722 collar/section checks, 3505 canonical-corner records, 3969
regular two-cone determinant cases, 4000 general filling presentations,
1089 integral plumbing presentations, 250 Laurent Jacobians, section
changes and ten invalid-input controls are finite scoped checks. In
particular a (2,3,5) quotient with determinant of absolute value one is
correctly rejected. Unknown cap markings give UNKNOWN, not a positive
sphere result. No code result certifies a Keller source.

There is no fresh independent mathematical review, separate checker
agent, Sage/GAP computation, Lean run, or repository-wide gate here.
Classical provenance is recorded in packets 01 and 02. Novelty remains
unresolved; the Seifert and minimal-resolution ingredients have prior art.

## Coordinator integration handoff

This is not another strategy queue or a replacement canonical graph.
The proposed evidence entries are listed in 06-verification-and-integration.json.
All five remain AUTHOR-PROOF; effective source applicability stays conditional.
Do not close the universal source-forcing parent or any unrestricted
higher-singularity, special-infinity, or reducible-nongraph parent from them.

Fresh review should prioritize the packet-02 relative actual-cap identification
and packet-05 actual tube and volume-form construction, including the
packet-04 common corner/fibre/plumbing marking, then independently check
packet-01 partial-boundary quotients and packet-03 fibre-slope cases. Arithmetic
replay alone is not that review. Authoritative PLAN/graph promotion remains
with the coordinator; existing concurrent records were not overwritten.

## Remote main proof/code checkpoints

| Commit | Output |
| --- | --- |
| `55c5b72e` | Actual-complement rigidity and exact two-cone gluing |
| `4c4a229e` | Minimal-source cap construction and meridian formula |
| `40483be3` | Complete orientable-base Seifert filling test |
| `2c021290` | Canonical ramification / slope / tail coupling |
| `34322435` | Exact marked gluing arithmetic |
| `0153e24e` | Independent arithmetic routes and negative controls |
| `66d4ac9d` | Coprime-infinity actual corner producer |
| `a5b500d9` | Explicit tube bounds and exterior exhaustion convention |

These are GitHub contents-API commits directly on remote main, not a local
checkout push. Subsequent metadata commits contain the validation output,
verification/integration receipt, and this README.
