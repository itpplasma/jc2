# SC-3 exact quadratic-net replay

This bounded replay is an independent exact check of the explicit quadratic
net used in packet 07.  It freezes packet
`07-strong-global-control-and-second-cohomology.md` at
`7ac16acacb2a98831010cf538235114917b8ce691ceb99368d1e7ce7d8946415` and was
run from base `1da8f5b17a4dd81c3031acb327cca77dda90c5c3`.

Run:

```text
python3 check_sc3_quadratic_net.py
```

The run emitted `sc3-quadratic-net-replay.json` with status
`PASS_EXACT_SC3_REPLAY`.  The checker derives the cubic from the affine
Jacobian for `q=Q1+2Q2+3Q3`, verifies the ordinary node and conic
transversality, certifies the four residual intersections by exact
resultants/GCDs (including the line-at-infinity check), checks the homogeneous
Jacobian identity in all three standard charts, and records both blow-up
order/regularity tables for `beta_i` and `b_i`.  Its code SHA-256 is
`e2749a4b4a5cb1c748921d3987a0d55f8e2d798a957563affa20abb39def37d7`.

## Scope and caveat

This is a PASS for this one rational conic and the selected basis
`(q,Q1,Q2)`.  It is not a source-uniform generic-conic proof, does not compute
field traces or trace nonvanishing, and does not assert that the source is
`A2` or polynomially parametrized.  It also does not independently reconstruct
the historical Kulikov geometry or certify the packet's broader de Rham
claims.
