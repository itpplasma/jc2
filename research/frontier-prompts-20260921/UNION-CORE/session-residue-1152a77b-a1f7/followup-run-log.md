# Follow-up execution and transport record

21 September 2026. Author execution only; independent review NOT PERFORMED.

Commands actually run against the frozen proof and checker versions:

```sh
D=/mnt/data/union_core_work/research/frontier-prompts-20260921/UNION-CORE/session-residue-1152a77b-a1f7
python "$D/check_followup.py" --output "$D/followup-check-results.json"
python -m py_compile "$D/check_followup.py"
```

Both exited zero. Python 3.13.5, SymPy 1.14.0. The final run has 261 exact
assertions, including 17 detected mutation controls. It followed an earlier
successful run, a clarification of the square-free gcd implementation to
nested two-argument calls, and a prose-only cleanup. No failed mathematical
assertion was suppressed. The checker separately compares coefficient and
Laurent residues, but is still an AUTHOR checker, not independent review.

The full JSON has 33,070 bytes and all 261 named records. Its deterministic
gzip (mtime=0), decompressed byte-for-byte locally, is committed as
followup-check-results.json.gz; the readable summary gives hashes and counts.
The papers provide all-parameter/all-moment coverage; the finite samples do
not establish it. Field degree 3mq uses the paper's irreducibility proof,
not a numerical or bounded calculation.

All three text blobs were accepted only after their returned Git SHA matched
the locally executed bytes. Two attempted compressed uploads had wrong Git
hashes and were rejected BEFORE tree creation; those unreferenced objects
are not part of the packet. Only the verified compressed blob
0e6c4b86e5e0dd53b8b44d33dac5c3195e1167c7 is referenced in the commit.

Replay from the repository directory:

```sh
python check_followup.py --output replay-followup.json
python -c 'import gzip,json; r=json.load(gzip.open("followup-check-results.json.gz","rt")); assert len(r["checks"]) == 261; print(r["status"])'
```

No repository-wide gate, Lean build, independent verifier or independent
review was run. The separate repaired original checker has 278 assertions
and six mutations; see upload-repair.md. Neither successful execution nor
presence on main promotes the universal union frontier.
