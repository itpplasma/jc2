# R30 q=3 source/H1--H3 bridge: independent audit

**VERDICT: PASS WITH SCOPE.** The four advertised controls are valid at their
stated exact, non-Keller scope. The checker passes all four cases: source
translations preserve the top bidegree coefficient and cannot create an
attained corner; in the toric chart the translated prefix coefficients are
`a2+c+1` and `a3+1`, so a nonconstant prefix is not removed; `P_leak=H^2+2x`
has direct scalar `lambda=2` but gradient Groebner basis
`(9x-4y^4, 8y^9-27)`, hence is not a submersion; and
`Q -> Q-beta P^r` preserves both `J(P,Q)` and `C[P,Q]` while possibly
cancelling the Q corner, changing its actual scale, or leaving the declared
box. The note correctly labels every control non-Keller. As a proof-text
repair, the full `P_prefix=K^2+K+x` branch can be justified by writing
`A=t^4K`, `A^2+t^4A+t^9Z=0`; its `t^4` and `t^6` coefficients force the same
first two prefix cancellations as the checked `K=0` recurrence. The diagonal
normalization should also state that `gamma^2` is the old `x^4y^6` face
coefficient (thus `gamma^2=1` under H1's normalized corner).

**REVIEWED SCOPE:** translation/prefix law, attained-corner boundary,
residual-versus-submersion separation, target-shear/J preservation and support
loss, and the conditional diagonal law. No q=3 partition proof was extended.

**FIRST UNSUPPORTED BRIDGE:** the literal `q=3, ell=0, r=2` RNS Keller
passport/source implying H1's attained corner and H2's actual Q scale/corner,
then H3's maximal face, `lambda != 0`, removable constant prefix,
submersion/fibers, finite contacts, and 24-unit budget. The controls refute
shortcuts only; they neither prove this bridge nor construct a Keller witness.

**FROZEN INPUTS:** reviewed `main` is
`5899deff3d241e9283805c8e02b3541d7b1360e9`.

| file | SHA-256 |
|---|---|
| `107-q3-source-h13-bridge/q3-source-h13-bridge-control.md` | `587ac77f4a961dd67c74677d9b61e246e462220961c9e97a1b3caa8fbb107ed0` |
| `107-q3-source-h13-bridge/check_q3_source_h13_bridge.py` | `ce700d4e58f25affcb3a0c93ed3600477430cba5271f79ab2a9fdbfcd1341746` |

**CONDITIONAL SUFFIX / NON-CLAIMS:** If H1--H3 are independently supplied,
the fixed-cell consumers remain usable at their recorded scope. This review
does not supply a passport-to-packet theorem, prefix-removal theorem, q=3
closure, inverse, or JC2 result. No PLAN or graph edit was made.
