# Endpoint sentence recheck

**Result: correction is sufficient; no other scope change.**

The updated `candidate.patch` SHA-256 is
`0d7aae9099e9428cfcf4f4bb291367ddea9126377fa62ab6f7fc12b888690366`, matching `freeze.json`. The patch applies cleanly to exact base `638e6689db33b17fec5a14e9947e5e32feec6b5d` (`git apply --check` exit 0). Applying it in a temporary archive of that base reproduces every frozen artifact hash:

- `result.md`: `f47b509231b539a09c66d9cd23a292994f94f351a6db8c36bb39ac8b89efeba9`
- `presentation.sing`: `08273d07ed7bf17b88d3eaa85be8b7590f108fceefe55fdffeac835c6dfec102`
- `control.sing`: `e86a47ecff4cb88cfb4bd40c73e9de1d886318320be1cdfcbd532326a93adadb`
- `inputs.json`: `8e56a6f89ac366ff23db638ad08cc1600a7ae8f81170a2022fd6f5ba309c8d38`
- `run-record.txt`: `bd12f8d3ded086d0d5e849f38a4ff94e57b892cd739750e505e5c33611652689`

With `kappa != 0`, `p=q=0` indeed forces `P,Q` to be constant in `t`, so their `s,t` Jacobian is zero, impossible. Thus every feasible pair has `p+q>=1`; the coefficient range `0<=m<=p+q-1` includes `m=0` and reaches the full possible degree of the Jacobian polynomial in `t`. The displayed rows are therefore complete for all feasible degrees. The correction changes no carrier, conditional membership, control, or no-go scope. No promotion.
