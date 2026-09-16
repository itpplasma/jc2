# Checker result for the local Kummer logarithmic connection

2026-09-16. Finite regression evidence only; no evidence promotion.

Executed the exact SymPy logic in `check_kummer_log_connection.py` after the predictions in `01-kummer-log-connection.md` were committed.

Tested ramification indices `e=2,3,4,5,6` with an independent nontrivial fixture `phi(p)=p^3+2p+1` for the two-variable derivation identities.

All predictions P1--P7 passed.

In particular the independently computed discriminants were:

- `e=2`: `4*h`, residue trace `1/2`;
- `e=3`: `-27*h^2`, residue trace `1`;
- `e=4`: `-256*h^3`, residue trace `3/2`;
- `e=5`: `3125*h^4`, residue trace `2`;
- `e=6`: `46656*h^5`, residue trace `5/2`.

Thus `ord_h Disc(T^e-h)=e-1` and `Tr Res(h D_q)=(e-1)/2` in every tested case, matching half the local different length.

No result differed from its frozen prediction.

The universal written proof remains the algebra in `01-kummer-log-connection.md`; the finite tests are only sign/formula regression.
