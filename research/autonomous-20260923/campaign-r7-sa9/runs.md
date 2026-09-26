# Reproduction log

Commands were run from the repository root, each under `timeout 120`.

| Command | Exit | Saved output | Result |
|---|---:|---|---|
| `python3 research/autonomous-20260923/campaign-r7-sa9/check.py` | 0 | `check.log` | Four local 6a pairs form one centralizer orbit; the block-chain table and the formula for `q=0,...,7` pass. |
| `sage -python research/autonomous-20260923/campaign-r7-sa9/oracle.sage.py` | 1 | `oracle-first-attempt.log` | Initial expected-basis assertion exposed Sage's cycle-order convention (`b_4` preceded `b_3`); no mathematical computation was reached. |
| `sage -python research/autonomous-20260923/campaign-r7-sa9/oracle.sage.py` | 0 | `oracle.log` | After sorting the quotient basis by edge label, Sage's independent integer-chain oracle passes, including the 6b mutation control. |

The timeout limit is the repository's local computation cap. No cutoff is
used for the theorem: uniformity comes from the exact identity that the
relator chain is `q V_i + W_i` for every integer `q>=0`.
