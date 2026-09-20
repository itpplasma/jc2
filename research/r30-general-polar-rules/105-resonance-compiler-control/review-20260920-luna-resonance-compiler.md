# Independent Luna Max review — resonant compiler control

## Verdict

`PASS WITH SCOPE`.

Frozen against `main@fa57104e89ad58c21442a4ee508a5bc07aa7eed5`.

Inputs:

- `resonance-compiler-control-note.md` (`sha256=1ae2d13e9e9335a63f43b77411305d1511a967baaed3a765e268747f58b918a3`)
- `check_resonance_compiler_control.py` (`sha256=6b1b148afa112292ee2f7ea137afb4eb190c4d6c32ba6d7ed9cd8268e266e617`)

Replay:

```text
status: PASS exact independent controls
lambda_normal_form_certificates = 1176
image_annihilation_controls = 324
kernel_weight_rows = 66
module_not_ideal_controls = 1
mixed_cancellation_controls = 2
original_source_moment_controls = 2
first_obstruction_recursion_controls = 2
b1_formal_surjectivity_controls = 1
```

The module witness distinguishes a module image from an ideal. The
nonunit-`lambda` normal forms, invariant gauge, finite recursion, mixed-term
cancellation, `k=1`, `b=1`, and canonical-source moment controls all replay.

The first unsupported bridge is source transport: an arbitrary minimal/RNS
source has not been shown to possess the complete canonical jet form, the
required chart, a finite-power pullback, or the no-pole hypotheses. The
`lambda=0` stratum and `mu=0` continuation remain outside scope. No global
mate or JC2 conclusion follows.
