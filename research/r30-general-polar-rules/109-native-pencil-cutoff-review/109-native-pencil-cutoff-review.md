# 109 — native pencil/cutoff proof audit

19 September 2026. Frozen base: 8331a86d7ed6af9b39317d9ddd8b572b90f3a769.
No checker, PLAN, proof graph, route ledger, or source implementation was
edited.

## VERDICT

**PASS WITH SCOPE / SCOPED REPAIR; RED TARGET OPEN.**

The native finite mate pencil, the B=2d^2-d generic-fibre cutoff, the
trace-dual coefficient conversion, the affine-in-z matrix, polynomial
descent, and the target-annihilator PID algebra are valid under their stated
polynomial-submersion and geometrically-integral generic-fibre hypotheses.

The resonance compiler passes at its stated field-level scope for
lambda != 0, literal canonical complete-jet sources, and finite-power
charts. The b=1, mu=0, rational-descent, and arbitrary-source boundaries
remain open.

## Scoped repair

The constant-field proof needs one explicit justification. If A=C[P] and
B is the finite integral closure of A in the relative algebraic closure,
restriction to a line on which P is nonconstant has kernel q with
q intersect A = 0. Localizing at S=A minus {0} gives the finite-dimensional
domain S^(-1)B over C(P), hence a field. Thus S^(-1)q=0; domain cancellation
gives q=0. Therefore restriction is injective, after which the stated
Luroth/unit argument yields B=C[P]. This is a proof completion, not a new
hypothesis.

## First unsupported bridge

The first bad bridge to the red theorem is

    minimal/RNS original source
      -> canonical finite-power source chart and actual native coefficients
      -> nonzero target class [e0]
         (or a legal descent from every I_P=(1) case).

The target-annihilator equality is only a cyclic target equality conditional
on the cutoff. It does not identify the full finite cokernel with the native
module or force [e0] != 0. The resonance compiler gives a conditional local
obstruction, not arbitrary RNS source coverage.

## Evidence and hashes

Completed finite controls passed: native pencil, independent native-pencil
reference replay, target certificates, resonance compiler, and global cutoff
controls. These are arithmetic support only; no uniform JC2 conclusion follows
and no full repository gate is claimed.

    8331a86d7ed6af9b39317d9ddd8b572b90f3a769  frozen main
    7f3150c983f21ff9d4144281afd4a7fc21e34a79b1b891c5da4c6c78620a72c4  native-mate-pencil-and-source-bridge-20260919.md
    68f062d7190c07ba2c562905bdb5eb7dc5f22fb437830b84d53f94e999ec5d8a  native_mate_pencil.py
    63fa8f2ac4c9dedac14da23718090b920efbe531b9ba580ae0365253b084c514  resonant-separable-and-global-cutoff-20260919.md
    57f5c6b560a4ecddd0d54d2a03c8c75dc4b9ba5f0ec1047a52d9953008e2ca4d  resonant-terminal-compiler-20260919.md

No Astra escalation is recommended: no yellow-interface falsifier or repeated
strategic failure was found.
