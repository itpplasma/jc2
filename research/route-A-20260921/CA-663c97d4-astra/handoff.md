# C-to-A checkpoint: execution, review request and integration proposal

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF / independent review PENDING.
Initial mathematical pin: 663c97d4ea4dd23cf8ffb4f0befede356b5a90ad.
Dependencies refreshed through 6e6ff82e037b511c354bd27e6b34b42a19a0db81.
Unrestricted JC2 remains OPEN. No new complete source class is excluded here.

## 1. Results to reconstruct, not merely labels to accept

**CA-D: different/index dictionary.** Packet 01, Proposition D identifies
C's actual component index with the pushforward divisorial different:

    Ram_pi = sum_j (a_j-1) M_j,
    pi_* Ram_pi = sum_i J_i C_i,
    J_i = sum_(M_j/C_i) (a_j-1) f_j.

Retained primes have index one. Missing unramified one-cycles contribute to
missing degree but not to this different. At singular normalizer points the
statement is divisorial/reflexive, not a global principal-codifferent claim.
The dictionary is classical in its ingredients; no novelty claim is made.

**CA-S: all-k saturation under branch separation.** Packet 01, Theorem S
proves the stronger containment, for the ACTUAL retained ideals,

    I_k S_hat subset (f^k,g^k) S_hat subset (f^k,g^k) S_hat^vee.

At each normal local factor one of f,g has only retained pullback divisors,
so that same factor divides the retained ideal to every power. C/126 supplies
the required branch separation. This handles all k and all complete analytic
branch partitions, not just cyclic examples. Hence the proposed use of the
existing finite multibranch trace-ideal containment to impose a NEW bound on
J_i is redundant after that C input. Summing already automatic containments
does not create the missing inequality. Other A trace or infinity mechanisms
are not refuted by this result.

**CA-P: exact detecting trace.** Packet 02, Theorem P proves that a UNIQUE
strictly dominant pole factor of residue degree one, with w(u)=a and
w(z)=-m, satisfies

    ord_u Tr(z^(a/gcd(a,m))) = -m/gcd(a,m).

The total trace includes all other local factors. The proof uses the actual
Artin-fibre trace, not positivity or an assumed absence of cancellation.
This need not be the earliest pole moment. Residue degree greater than one
or tied dominant factors are explicit failure controls.

**CA-T: two-trace consumer.** For a polynomial Keller map with exactly ONE
missing prime, residue degree one and normal index a, regularity at its image
of Tr(x^a) and Tr(y^a) forces x,y into the finite normalization, hence a finite
etale plane map and all four inverse identities. This is a new conditional
consumer, NOT a proof of the required trace regularity. The earlier
2(mu-1)-trace/Newton detector is explicitly credited in packet 02.

**CA-W: pole-order control.** Legal polynomial source shears can enlarge
coordinate pole orders without changing the ramification data. Thus these
data alone provide no coordinate-independent numerical bound that excludes
the pole. This is a conditional transformation argument, not an actual
polynomial Keller counterexample. The exact-volume rational control has a
source denominator and remains excluded from the target contract.

## 2. Exact next implication and stop/reopen criterion

The attractive initial route

    C ramification -> all-k trace inequality -> new J_i inequality -> JC2

does NOT close: its middle constraint is already forced by branch separation.
Do not keep escalating k or recomputing the same local codifferent ideals.

After review of CA-T, the sharp source-sector target is:

    original WHOLE-PLANE polynomial Keller source,
    one actual missing prime of residue degree one and index a
       -> Tr(x^a) and Tr(y^a) regular at its target image.

A proof would close that whole source sector, and conditionally the later
one-cusp R1 equality application when its own dependencies are reviewed.
A general route-A proof still needs arbitrary missing-prime coverage. A
new argument must use global polynomiality beyond the all-k containments;
localized exact volume, trace-additive-module closure, and unproved
multiplicative closure of Tr(B) are not substitutes.

The actual C0 closed-trace-zero-lift / multiplicative-trace-image frontier
also remains OPEN with its named Torrelli analytic-to-algebraic input.
No progress on that source-forcing step is claimed here. No claim that A is
now faster than C follows from this packet.

## 3. Fresh independent review request

Review packet 01 and packet 02 separately, preserving their different scope.

1. Reconstruct the complete-DVR different calculation, all residue-degree
   copies, and the reflexive trace-dual identification at normal singularities.
2. Audit extension of the ACTUAL retained divisorial ideal to normal analytic
   or completed local factors. Check that the finite flat base change and
   height-one argument do not substitute a missing divisor or ordinary powers.
3. Check Theorem S for every analytic branch partition, including tangencies,
   several points of the normal fibre and factor-dependent choices of f or g.
   Decide whether any historical trace test has premises not covered by S.
4. Rebuild the Artin-fibre trace formula and Theorem P on the whole product.
   Check strict dominance, f=1, valuation normalization, and the example
   disproving an earliest-moment interpretation.
5. Audit the two-trace consumer against the original polynomial rings and all
   height-one primes. Its finite-etale terminal suffix does not produce its
   trace-regularity premise.
6. Review the checker against the mathematics, not only its exit code. The
   Laurent/companion comparisons are two computations inside one author
   checker, not a separate author's independent proof review.

The author has not launched a reviewer. The coordinator must assign a fresh
reviewer and preserve this frozen candidate rather than edit it during review.

## 4. Actual execution receipt

Executed in /mnt/data/routeA-CA:

    python check_bridge.py > run.log 2>&1
    python -m py_compile check_bridge.py

Both commands exited 0. A later replay to replay.log exited 0 and reproduced
both checks.json and the summary log byte-for-byte. Environment: Python
3.13.5, SymPy 1.14.0. Total 538/538 finite regression assertions:

| Category | Assertions |
| --- | ---: |
| Different / discriminant | 12 |
| Trace-dual basis | 91 |
| Dominant pole orders and coefficients | 216 |
| Companion-matrix crosschecks | 12 |
| All-k retained-factor saturation | 135 |
| Deliberate mutation controls | 22 |
| Singular symbolic-power control | 1 |
| Missing unramified cycle | 1 |
| Rational exact-volume controls | 12 |
| Polynomial source-shear controls | 36 |

These tests do not prove source applicability, the all-parameter theorems,
novelty, independent review, or JC2. No full checkout, scripts/gate.py or Lean
build was available or run. No remote job/worker completion is claimed.

## 5. Frozen files and hashes

The checker actually executed is byte-identical to the published Git blob.

| File | Git blob | SHA-256 when locally computed |
| --- | --- | --- |
| 01-different-and-trace-saturation.md | 763165e3e886fc2342e3bcffe70d02716eaee669 | not computed locally |
| 02-two-traces-and-pole-order.md | aaf17185651227e94df1f8b9e243fb4db92508ff | not computed locally |
| check_bridge.py | 1737e69647dc776860386e6c3895165256865d7e | 6502664be55f219a5f93eec2830f91b665942e42cd84c814106812002d21a385 |

Reproducible local outputs, not committed as oversized assertion dumps:

- checks.json: 53,282 bytes; SHA-256 24573c1fc4271823454554d25a671aab9a092fe69dd5aa8ec186557da65aa957.
- run.log and replay.log: 562 bytes each; SHA-256 373ee56a0af8e73bc326d396b8683d16d9a866a946e5233c7f8fcbd6410ac82e.

Regular remote-main publications: 7f70b599 (task checkpoint), d390ee5a
(different and saturation), 6f97fff0 (two-trace theorem), 3cff7594 (checker).
The Contents API preserved concurrent source-index, H_B and UNION-CORE commits.
Remote main was reread and compared after those publications; no force update,
reset, local-shell git push or shared-checkout inspection is claimed.

Incoming review 1a0123b6 independently passes the earlier R1 source-index
packet's Sections 1--4; review blob 72afc79a8156e14bacf812cb9314b1f71faa94a1.
Its later one-cusp equality, local-normalizer and global-control sections were
NOT reviewed. That narrower distinction is retained in CA-T's application.

## 6. Coordinator integration proposal

PLAN should record CA-S as the decisive limitation of the proposed all-k
C-to-A shortcut and CA-T as the new conditional source-sector target. Keep
the existing C, T123 and B authors' assignments; no resource percentages are
inferred from this result. First allocate a fresh review of the two proofs.

Proposed canonical-graph entries, all AUTHOR-PROOF with review pending:

- A_20260921_DIFFERENT_INDEX_DICTIONARY: CA-D; consumes the actual finite
  normalization and generic ramification/residue passport, not a new source
  obstruction.
- A_20260921_SEPARATED_ALL_K_SATURATION: CA-S; consumes exact C/126 and actual
  retained-ideal localization. Record the existing all-k trace test as
  redundant on this class, not false and not a closure of A0.
- A_20260921_DOMINANT_RESIDUE_ONE_TRACE: CA-P; finite-DVR field-trace theorem
  with strict dominance and f=1 explicit.
- A_20260921_SINGLE_MISSING_TWO_TRACE_CONSUMER: CA-T; trace regularity remains
  OPEN and later R1 equality applicability remains author-conditional.

These are proposed entries, not a second authoritative graph. This packet
changes no reviewed node or terminal verdict. The exact source-forcing gap
must remain visible after integration; a short consumer is not a solved
producer. Literature statements and novelty labels are recorded in the
proofs, with classical imports separated from this author application.
