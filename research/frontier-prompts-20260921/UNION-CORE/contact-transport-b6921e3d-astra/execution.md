# Actual execution and synchronization record

21 September 2026. AUTHOR checks, not independent review.

## Commands actually executed

```sh
python /mnt/data/union_contact_current/check_contact_transport.py \
  --output /mnt/data/union_contact_current/checks.json \
  > /mnt/data/union_contact_current/checks.log
python -m py_compile /mnt/data/union_contact_current/check_contact_transport.py
```

Both exited 0. Environment: Python 3.13.5, SymPy 1.14.0.
Final result: PASS_AUTHOR_EXACT_CHECKS, 875 exact assertions, including
12 explicitly named mutation/boundary controls. The nineteen (r,k) pairs
and assertion groups are recorded in the complete, untruncated checks.json.

An earlier version passed 812 assertions with ten controls. The final
version adds the intrinsic r-fold tangent chart, the actual cubic-root
local finite-map identities, the nonbirational normalization boundary,
and a stronger leading-coefficient mutation. No mathematical failure was
suppressed. The final checker and results, not the earlier run, are frozen.

## Byte and revision integrity

The executed checker is 14,122 bytes.
Its SHA-256 is
1b7e978658bc62fbfa1bc851918c0254e177aa532c2f77cd12b58aa7e7a0d203.
The Git blob digest computed locally from those bytes is
376e4fb31d85cc451d0455e3bf88ad0a2f1b790a,
identical to the SHA returned by the actual GitHub create_blob call.

The complete result is 2,185 bytes, SHA-256
9270191612aab3e10dae7898a36e33437698f554973d070f7164871a0667b8c0,
Git blob e6c3258110f819eba1c15d01b232402dc09e8b62, also matched to the
actual GitHub blob result. The proof revisions are frozen by their Git
blob IDs in review-freeze.json. A separate local proof-byte replay is NOT
claimed: a direct raw-file transfer was unavailable, while GitHub connector
reads and Git-data writes succeeded. No file-library semantic text extraction
was used to upload the executed checker or the complete result.

Replay from the repository directory:

```sh
python check_contact_transport.py --output replay.json
python -m py_compile check_contact_transport.py
```

## Actual proof commits and concurrent work

01-negative-contact-radial-pair.md was integrated on main as
9b6a7afad7a1565c41ef05b4c51c575176ecb6ab.
02-marked-contact-transport.md was integrated on main as
dd81a8009cff6797c69e9f2206336eeb485b56d3.
Both used Git-data trees based on fresh main and non-force ref updates.
The stale attempts 6bc3fe15be2229afeaccb1b0d9a2acf84f143946 and
5fe14c953b7914edfcd7a240fdeb7043b6e93ca7 were rejected as non-fast-forward;
they are NOT reported as successful integrations. Fresh trees preserved
incoming T123, RED-cycle and shared coordinator changes.

Before the execution packet, main was refreshed to
aacfe482930f6eed9ccd50fc5ebf7b4ecf9e7181. The new R1-nofold and conditional-
assembly paths did not change the frozen C/126, C/288 or C/305 dependencies.
The coordinator's AB4 endpoint-attachment retraction was read and respected:
neither paper uses that endpoint claim. Paper 01 has an explicit two-polygon
radial trivialization; paper 02 constructs a full marked covering and uses
C/305 only at its literally separated endpoint.

## Limits

No repository-wide gate, Lean build, independently written verifier, or
fresh independent mathematical reviewer was executed in this session.
No topology, universal coverage, or publication status follows from the
checker. The proof and source-applicability reviews remain pending.
