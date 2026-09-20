# Luna Max review: low-index source-adapter falsifier

20 September 2026. **PASS WITH SCOPE.** Frozen against
`main@1fc339b54d10f1a7ce52aada1822187093f06e27`.

## Frozen inputs

Corrected source-note SHA256:
`68ee742dc4e92be5272910a7f9c649d5b9a994bb750452490025483c96abc245`

Checker SHA256:
`b1c2bfee54f74fca11ec077c991109a7c8a6b408c3a9da2fc015b98945ad708e`

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-monodromy-global-20260920/\
  check_07_low_index_source_adapter_falsifier.py
```

returns `PASS_CONTROL` under Python 3.14.6 / SymPy 1.14.0.

## Passed scope

The literal relation (w^2-w-r y^2=0), smoothness of the finite normalizer,
the open-immersion complement (E_1=(y,w-1)), the finite basis of rank
(2e), and the source Jacobian of (pi_e=(r,y^e)) replay exactly. Both
branches over (y=0) are retained in the calculation. After the legal shear
((X,Y)=(x,x+y)), the missing branch has pole orders ((m,n)=(2,2)), so
(gcd(m,n)=2); for (e=3), (e>min(m,n)). The corrected retained
expansion is (w_0=-rz^2+r^2z^4+O(z^6)), consistent with
(x_0=-r+r^2z^2+O(z^4)).

## Scope and first gap

The control is deliberately non-Keller:
[
J(r,y^e)=e(2xy^2-1)y^{e-1},
]
so it is not a counterexample and supplies no JC2 conclusion. It refutes only
the source-only adapter claim that a literal polynomial source, smooth full
finite normalizer, retained/missing labels, finite target map and exact volume
record force coprime positive pole orders and (elemin(m,n)). The first
unsupported bridge is a genuinely Keller-specific argument supplying those
chart hypotheses (or a replacement obstruction) for every actual missing
valuation.
