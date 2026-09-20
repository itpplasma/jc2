# Independent Luna Max review — native polar torsion

## Verdict

`PASS WITH SCOPE`.

Frozen against `main@b0301d29548f79a67b6bd175eba2e915967dd3b4`.

Inputs:

- `02-native-polar-torsion.md` (`sha256=8bfb66679c6bb296b8e76cae4dfd6bf4048cf5da9755871dd457734be9a740ee`)
- `check_native_polar_torsion.py` (`sha256=4affc6550820f4f803c53d075991b180cfa34ed54db6574ae28577c3dff9cb9c`)
- existing Sonnet review (`sha256=b041b6d1f97cd92712f6d9da3356ecb80826a0fb84de69e13efff3d706b0832a`)

Replay:

```text
status: PASS
assertions: 196
```

The CRT construction and pole-clearing argument support the direct sum over
components of each smooth fibre. Quotienting principal parts by the diagonal
correctly captures polynomial and rational-in-`P` ambiguity. The exact
annihilator formula requires a supplied rational primitive `R` with
`delta R = G`; for Hamiltonian time, `G=1`. The fresh `(d,k)=(6,5)` control
also replays with `delta R=1` and nonzero component coefficient.

The scope does not construct a rational time for an arbitrary RNS `P`, prove
that the distinguished class `[1]` is nonzero for every noncoordinate source,
or infer an obstruction merely from nonzero torsion. Those source-uniform
bridges remain open.
