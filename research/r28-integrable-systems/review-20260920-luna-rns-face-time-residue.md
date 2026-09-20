# Independent Luna Max review — RNS face-time residue filter

## Verdict

`PASS WITH SCOPE`.

Frozen against `main@8442c3711c0b8d1f256b118c5be1db0337abd368`.

Inputs:

- `04-rns-face-time-residue.md` (`sha256=a0cd806c7cd104b17dd9757df1e61c4ce3b160df94eb27b464d8604c0590be5c`)
- `check_rns_face_time_residue.py` (`sha256=17e393430fc6b81f39581d9f60140f8c8f3462a5a7f92b2697dc61cb911f936`)
- existing Sonnet review (`sha256=23e49b802f2e063bb7a47ff96e2762c5ff9781036572f3a90c5c350727b63f0d`)

Replay:

```text
status: PASS
assertions: 19
eta_order: delta - 2
live_minimum_delta: 2*d + 2
```

The toric chart has Jacobian `t^-2 z^-1`. With
`P=t^(-r delta) F` and `ord_t(F_z)=delta(r-1)`, the canonical time form has
order `delta-2` on each separated nonzero simple face-root branch. In the
stated even-`u`, `v>u` sector, `delta>=4`, so the residue vanishes. The
separability argument is valid over `C(p)` and the exact checker replays the
displayed specialization.

The result is conditional on the imported R24 maximal-span squarefree
common-prefix/Weierstrass setup. It does not address other infinity places,
the second-kind class, exactness of `eta_P`, or a rational time for arbitrary
RNS `P`; it therefore supplies no global rational-time or JC2 conclusion.
