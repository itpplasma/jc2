# Focused repair follow-up

Date: 2026-09-21. This is a review of the current live, uncommitted packet
bytes, not a re-review of unrelated R1 claims.

## Frozen inputs

* Repository `HEAD`: `373150500162856733f217bf215f7583f6412998`.
* Packet source pin: `2d525063323e0bcad4d0732659e823b4345528fa`.
* Current `proof.md`: 20,483 bytes, SHA-256
  `b7d5afb897f6578af9c52973e693699134bbb3f44709ff8b759ed04cf091a135`.
* Current `manifest.json`: SHA-256
  `695206d7f99d7c93ad2b5eb5d020e53948580b6952158bfcae5ef85a155105a5`.
* Current `checkpoint.md`: SHA-256
  `a26cc985041b9b84ad74ec041237856c01c7b14b8670a3bb5126e906aad5d746`.

The candidate proof and manifest are modified in the shared worktree; these
hashes freeze the exact bytes audited here.

## Repair checks and verdicts

| Claim | Live-byte check | Verdict |
|---|---|---|
| Outer-exterior surjection | `proof.md:81--86` now states the actual outer/link exterior `E`, the map `pi_1(E) -> G=pi_1(A^2-C)`, and its surjectivity. It no longer calls the inclusion of the fibre loop itself surjective. Centrality is transferred from the regular fibre in `pi_1(E)` to `z=rho(h_t)`. | **PASS-WITH-SCOPE** |
| Fixed-set/orbit argument | `proof.md:92--107` defines `R=Fix(rho(sigma))`, transported `R_beta=Fix(rho(sigma_beta))`, and `F_y=intersection_beta R_beta`. Centrality preserves these sets in the same connector frame; transitivity makes every `z`-orbit have length `o`, so `o` divides `mu,d,e,n_y,Delta_y`, and (1.2) forces `o=1`. This is not the invalid assertion that an arbitrary central permutation preserves a selected subset. | **PASS-WITH-SCOPE** |
| Rank-one local adapter | `proof.md:174--181` first obtains `ell=length C[[u,z]]/(u,Q-B)=m(e-1)+1`, then explicitly invokes the C/126 actual local-cover adapter to identify the missing-point orbit with the connected punctured-ball cover, giving `|O_z|=ell`. The unique global missing `e`-cycle lies in that orbit and no other cycle is moved there, hence `j_z=e-1` and `b_z=0`. | **PASS-WITH-SCOPE** |
| End-factorization/cap scope | `proof.md:230--243` explicitly carries the actual-source boundary/one-attachment and branch-separation adapters of C/201--202 and C/126, together with Section 1's trivial fibre action, into the marked collar/disk-cap construction. It states that SP4 is replaced only at the fibre-action entry and retains the other compactification hypotheses. | **PASS-WITH-SCOPE** |
| Downstream genus and filling arithmetic | The repaired bridges feed the already scoped formulas; `check_rank_one.py --no-mutations` returns `PASS` (16,875 exact checks), and the independently written oracle returns `PASS` (4,616 checks). The prior oracle run's ten deliberate local-exponent, delta, contact, boundary, cap-sign, exception, integrality, rank-zero, normal-index, and central-subset mutations all rejected. | **PASS-WITH-SCOPE** |

There is no first bad bridge in the repaired chain. The mathematical theorem
is therefore **PASS-WITH-SCOPE**, not REPAIR, under (H1)--(H3) and the named
actual-source C/201--202, C/126, C/31, and marked-cap interfaces. It remains
only the stated smooth one-prime rank-one sector; it is not an unrestricted
R1 theorem or a JC2 completion. The surviving suffix is conditional on those
source adapters and on the separately reviewed marked-cap construction.

## Receipt status (separate from proof validity)

`manifest.json` now parses as valid JSON. Its stored file receipts are not
current: the stored `proof.md` entry records the former 19,770-byte proof,
and the stored `checkpoint.md` entry does not match the current bytes. The
other listed file entries match the live files. Thus the packet has a
**STALE/INVALID INTEGRITY RECEIPT**, while the mathematical verdict above is
unchanged. Before integration, refresh the two stored entries (and any
derived manifest receipt) against the final bytes; no proof repair is needed.

Only this review subdirectory was written by this follow-up.
