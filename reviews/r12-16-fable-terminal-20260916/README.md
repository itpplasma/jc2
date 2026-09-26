# R12-16: Fable terminal review and repaired theorem capsules

Pinned paper repository: `itpplasma/jc2@4e547206fa4cb54efb3dbe521851959da1bd8575`.
Branch: `worker/r12-16-review-fable-terminal-20260916`.
Reviewer: GPT-6 Astra Pro, independent of the Fable author.

Read **review-ledger.md** for proofs, counterexamples, scope, and sources.
**review-ledger.yaml** gives machine-readable verdicts/dependencies.
**integration-impact.md** specifies proposed graph changes; it does not modify
or promote the controller's main graph. **source-manifest.json** pins all 36
Fable files and the required controller anchors. The original packet is unchanged.

## Small frozen-use menu

Use these statements only with the hypotheses and quoted foundations of their
named capsules; “use” here means reviewed paper-level input, not kernel checking.

| Input | Capsule | Exact restriction |
|---|---|---|
| Keller frame, zero scheme, tangent spectrum | F01 | Fixed complex Keller pair; no global completeness conclusion. |
| Polynomial constant-cofactor eigenspaces; locally-finite equivalence | F02–F03 | Positive weights and one point in the fixed zero fibre. |
| Extremal angular polynomial identity/passport | F05 | Literal nondegenerate polynomial degree and nonzero-source hypotheses. |
| Complete source-row identity | F07 | Every row and the prescribed index; no row truncation. |
| Intrinsic sheet loss and surviving sheets | F12–F14 | Normalized valuations and residue degrees over generic curve points. |
| Deep-escape existence and mu>=3 | F15–F18 | Generic irreducible P-fibre; replace the false higher-jet formula. |
| Avoiding-line implies degree one | F19 | An entire avoiding line must actually exist; quoted AMS. |

F08 supplies numerical contact order only; it does not supply the full
polynomial constant-bracket data. F09 and F11 contain identity-map counterexamples
to two overstrong purported global consequences. F22 and F23 replace invalid
Euler and Newton steps. None of these results proves the missing literal marked
H9/H10 incidence obstruction or the existence of an avoiding line.

## Verification

```sh
python3 reviews/r12-16-fable-terminal-20260916/check_review.py
python3 reviews/r12-16-fable-terminal-20260916/validate_packet.py
```

The independent exact checker passed 161 assertions. It uses only exact
arithmetic and fails hard. The deliberately corrupted `--mutant` invocation
must fail, which the validator tests. Source checkers were read but not rerun;
four further named checkers are absent from the pinned source tree. These
finite controls are not universal theorem proofs. The proofs are in the ledger.

Unrestricted JC2, H9, H10, the source-class saturation bridge, and B16 are not
promoted. No full repository gate, complete checkout, or Lean build is claimed.
The remote publication result is given in the accompanying delivery record,
not inferred from the existence of a local commit.
