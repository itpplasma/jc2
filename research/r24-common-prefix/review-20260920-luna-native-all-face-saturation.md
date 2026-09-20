# Independent Luna Max review — native all-face saturation

## Verdict

`PASS WITH SCOPE`.

Frozen against `main@b0301d29548f79a67b6bd175eba2e915967dd3b4`.

Inputs:

- `08-native-all-face-saturation.md` (`sha256=f973047b3b561db9d3d24291c32c2a950ddf2b9793989b9885e5db7fa0df78d6`)
- referenced replay script `review_20260919_sonnet_native_arbitrary_depth_saturation.py` (`sha256=0e3f2e55ff919ab1bd25026514340c5ca8c60e49d91b9409bbe4e88c8f48b062`)

Replay:

```text
ALL CHECKS PASS
```

For every simple nonzero face root, the local inverse primitives exist and
CRT/Hermite gluing preserves the required finite contact orders. The common-
power truncation is polynomial for sufficiently large `s`, restores the
common leading face, and leaves nonzero leakage. The critical-algebra identity

```text
C[x,y]/(P_x,P_y) ~= C[z,X]/(G(z), lambda*X^(2*k*r+1)-2*k*r*F(z)^r)
```

is supported by the displayed derivative identities; `gcd(G,z*f)=1` gives
dimension `d*(2*k*r+1)`. Representative exact controls have dimensions 26 and
9.

The scope is the explicit squarefree family with `f(0)!=0`, `k>d`, `r>=2` and
`lambda!=0`. It is an explicitly non-Keller family and supplies no exclusion
of arbitrary leaking native RNS sources or unrestricted JC2.
