# Luna review: E-GENERIC integration handoff

20 September 2026. **PASS WITH SCOPE (handoff only).** The integration note
accurately records the hypotheses, evidence classes, review boundaries, and
open source-global bridge for packets 01--03. It merits retention as a
scoped integration handoff, but not promotion of packet 02 or any E/JC2
parent. No PLAN, proof-graph, or route-ledger file was edited.

## Frozen inputs

```text
HEAD = d5297d6ee2ae82065222326d823b1ce2ec15280f
```

| input | SHA-256 |
|---|---|
| `04-integration-and-review.md` | `f7a0ad18a0562982128678a7086b39f67b324ba2a33d829249b1caf245039553` |
| `01-integral-polarized-equation.md` | `a228845fe6de951bed948a0943a9e1d11808b59a9776c069ac034ab43d1b1b1f` |
| `01-integral-polarized-equation-luna-review.md` | `0d8cc8fa9ea49113b357139f95d5541acd629408ae617adf0c89650fec760086` |
| `02-all-strata-logarithmic-source-lifting.md` | `05a70d643a1faf23dd2262807c064064fbf3f7d3f0616de4f2a756d5bcff6627` |
| `02-finite-multiplication-escape-luna-review.md` | `6122d1b415f358b0b8c6e29e5d909c189313c1214f64633d95956dcf8a1fa277` |
| `03-sharp-infinity-defect-and-bounded-kernel.md` | `46846723aeaad07ed3a89840283cd908f9162225f59b30103f138c9690d6e304` |
| `03-sharp-infinity-defect-and-bounded-kernel-luna-review.md` | `15f45007b940e3c73abf3660adaebaaf0fc2832440eb9d350b135e7c1b0becda` |

The historical creation commits and Git-blob IDs listed in Section 2 of the
integration note were independently reproduced: commits `a178a084`,
`4d6682e6`, and `b406ae84` have the listed parents and their file blobs match
the listed values. The 01 and 03 review statuses are also present at the
listed historical commits. The 02 finite-multiplication review is a review
of a different packet; it is not a review of `02-all-strata-logarithmic-
source-lifting.md`.

## Source hypotheses and integration audit

Packet 01 is a generic smooth projective curve of genus at least two with
the complete finite ramification divisor in the normalization. Its criterion

```text
r in L(E), a in L(T), r-q*a-c(t,q) in Jram
```

is independently reviewed PASS-WITH-SCOPE, including its conditional
source-localization adapter. That criterion does not show that a polynomial
Keller source supplies `r,a`.

Packet 02 is the actual-source statement: `R=C[P,Q]` inside the original
`B=C[x,y]`, the finite normalizer `A`, the complete missing divisor and all
its primes (including unramified ones), and the ordinary fractional product
`I_M^(-1)(A^vee)^2` inside the original source ring. Its tame-DVR and normal
surface argument constructs the finite-boundary lift

```text
V_c=D0+c*Dq,    nabla_c=D0+Dq(c*(-))
```

after clearing only base denominators. It explicitly does not extend across
q-infinity and has no independent Luna review at this base.

Packet 03 is a complete generic-curve raw-infinity criterion and localized
control. Its reviewed result is that raw `nabla_c` preserves the complete
space exactly when `deg_q(c)<=1`; its beta-versus-Lambda separation and
odd-degree localized controls do not produce a polynomial Keller source or
force a distinguished source class to vanish.

The integration note preserves these distinctions. In particular, its
proposed replacement of the old finite adapter is explicitly conditional on
a fresh review of packet 02, and its Section 4 still lists the source-global
bounded polarized equation as open.

## Controls and replay

The packaging controls available in this checkout were read rather than
treated as mathematical proof. The exact local context replay returned:

```text
PYTHONDONTWRITEBYTECODE=1 python3 scripts/proof_context.py --frontier --deps 1
repository_status: OPEN
unknown_dependencies: []
dependency_certificate: false
warning: Recorded statuses are not effective proof closure.
```

No mathematical CAS, repository gate, Lean run, or new independent packet-02
replay is claimed. The integration note's byte/parent verification is a
packaging control, not mathematical certification.

## First unsupported implication

The first load-bearing mathematical bridge remains

```text
actual polynomial Keller source
  => a solution (r,a) of packet 01's complete ramification-ideal equation
  => a regular bounded polarized generic lift.
```

Packet 02 supplies only the finite-normalizer/logarithmic connection and its
source-polynomial membership; it does not supply the packet-01 solution or
the q-infinity bounds. Packet 03 supplies a negative raw-transport criterion
and a trace-zero control, not the missing source forcing. This is exactly the
open boundary retained by the integration note, not a hidden consequence of
the three packets.

The first integration-status gap is narrower and procedural: packet 02 is
described accurately but remains AUTHOR-PROOF. The existing packet-02 review
filename must not be counted as its review, since it audits the separate
finite-multiplication escape control.

## Verdict

```text
VERDICT: PASS WITH SCOPE (handoff/documentation only)
REVIEWED SCOPE: packet 01/02/03 source hypotheses; historical commit/blob
  synchronization; existing independent scopes; conditional replacement of
  the finite adapter; raw-infinity and localized-control boundaries.
FIRST BAD BRIDGE: actual polynomial Keller source => packet-01 bounded
  polarized solution; packet 02 remains unreviewed before theorem promotion.
CONDITIONAL SUFFIX THAT SURVIVES: if a fresh review passes packet 02, its
  finite all-strata adapter may replace the old coordinate-sector adapter;
  packet 03 remains a raw-infinity restriction/control. No q-infinity,
  Keller, E, or JC2 closure follows.
NON-CLAIMS: no review of packet 02; no source-global bounded solution; no
  extension over special values or q-infinity; no JC2 conclusion.
REPAIR: perform the listed L1--L7 fresh Luna obligations for packet 02,
  then integrate only the exact reviewed scope and retain the open source
  bridge. Do not promote this handoff or edit canonical dashboards now.
```
