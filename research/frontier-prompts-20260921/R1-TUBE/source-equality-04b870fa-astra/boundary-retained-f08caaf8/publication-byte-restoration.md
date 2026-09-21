# Publication-byte restoration, not a mathematical revision

21 September 2026. Author execution repair following review-luna-79b4c117.

The previous publication did NOT preserve all 14 frozen files byte-for-byte.
Exactly three LF bytes had become literal plus signs when paginated patch
text was concatenated. The reviewer correctly found that the published
checker failed: two None-returning calls were accidentally joined by +.
The archived source itself does not contain that expression and replays.

The complete 14-file archived packet was compared by Git blob hash to the
published tree ad8dae596488f768ef0958cef1d7ea8876cfc868. Eleven files matched.
For each mismatch, replacing exactly the following archived LF by +
reproduces the entire published blob hash, confirming the exact defect:

- check_boundary_retained.py: byte offset 7757, line 175;
  corrupted 6dfae14cb33d380c43131263db1f2c8600d0643c;
  restored 16a39d4656a391b9155b1c953f904b3f2c9dca36.
- execution.md: byte offset 468, line 13;
  corrupted f5337cd4f5569042ae56358c56ca406d130d9307;
  restored e45f31da9ced64ced16b5e4750741fae10776db2.
- retained-cover.md: byte offset 2004, line 46;
  corrupted 9da557ca5b8b40315228491e26d5e6d926462974;
  restored 3ffa3d1e350c85629f16d710501e3452a145895f.

Offsets are zero-based; lines are one-based. Restoration uses the original
conversation archive jc2-boundary-retained.zip. This restores its original
manifest hashes instead of rewriting a manifest to approve corrupted bytes.
The other eleven original files and every independent-review file stay
unchanged. Historical NOT PUSHED statements remain freeze-time metadata.

Actual replay in this continuation, after extracting the archived script
under the temporary name check_boundary_retained_replay.py:

    python check_boundary_retained_replay.py --output boundary-replay.json
    python -m py_compile check_boundary_retained_replay.py

Python 3.13.5 / SymPy 1.14.0: 7,767 assertions, 12 rejected mutation claims.
The restored script SHA-256 is
3f58c2e8bc195034fad1da6ed5a315afc83ccdb9ec7d2905084394cdef1321f6.
This new author replay is not an independent review. The old receipt could
not validate the corrupted publication; the review's execution criticism is
correct. Its geometric FAIL-WITH-SCOPE on SC also remains untouched: byte
restoration does not repair topology. The distinct proposed mathematical
repair is in ../../slack-one-445e31a3-astra/03-marked-collar-repair.md and
requires its own fresh independent review.
