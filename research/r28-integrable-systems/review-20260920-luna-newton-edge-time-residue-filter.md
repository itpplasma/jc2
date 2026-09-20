# Independent Luna Max review — Newton-edge time-residue filter

## Verdict

`PASS WITH SCOPE`.

Frozen against `main@540acc02c9fba7dc689a3ed8c65890ce83b9fea3`.

Inputs:

- `05-newton-edge-time-residue-filter.md` (`sha256=7110a8515428d12a69231b84ac0eae45bff1625f266f84154efbecfad302c7a3`)
- `check_newton_edge_time_residue.py` (`sha256=79336f32d1dc737bea25ecddf62768100866edac7f0970e4fe67ae1fd251d3ab`)
- existing Sonnet review (`sha256=acb5c536c89f842e9cb6e796a32764791f6cd77a602231fda45a539d2dd8ebc7`)
- independent replay script (`sha256=4c2873732018504740ba90fc42bdad96e3f646123744108302384b8339b617a9`)

Replay:

```text
PASS R28 Newton-edge time-residue filter
symbolic edge-order identity PASS
P=x+x^2 y^2: x-infinity order 0; y-infinity resonant order -1 with nonzero residue
```

Fresh edge controls also pass: `P=x*y^3+x^2` has `R_E=2` and order `1`, while
`P=x*y^3+x*y` has `R_E=0`, order `-1`, and nonzero residue. The chart identity
`eta_P=s^(D-3) ds/Phi_Y` and the edge-order formula

```text
ord_tau(eta_P) = R_E/h - 1
```

are correct for simple nonzero edge roots. Thus `R_E=0` forces a nonzero
residue, `R_E>0` is residue-free, and `R_E<0` requires higher Hermite analysis;
the collinearity criterion through `(D-2,1)` is equivalent.

The first source-uniform bridge is showing that every relevant RNS/q=3
survivor has a resonant simple edge. Higher-pole and second-kind classes,
vertical descent and JC2 remain open.
