# Execution receipt

Status: author exact-control receipt; no independent mathematical review.

Frozen source base: `main@75bb57826125a4f2f0a4ff333660d36b38668f21`.

Command:

```text
python research/frontier-prompts-20260921/R1-TUBE/I2-embedding-control-75bb5782-astra/check_i2_embedding.py
```

The checker is independently written against the displayed equations. It
checks the carrier transition, strict closure, Eisenstein data, irreducibility
supplement, exact (M)-intersection divisor, four distinct order-three
branches at one boundary point, the two order-one ramified missing ends, the
retained points, the singular-locus control, literal coordinate orders, and
the affine critical point of the unrelated finite map. It also rejects four
deliberate mutations: wrong transition, wrong contact exponent, erased simple
end, and wrong Eisenstein prime.

The checker is an algebraic oracle only. It does not certify existence of a
target curve with the required global action, a finite normalization map, a
constant-Jacobian pair, an infinity compactification, or unrestricted R1.

Observed output on this checkout (Python 3.14.6, SymPy 1.14.0):

```text
{"checks": 37, "mutation_rejections": 4, "python": "3.14.6", "status": "PASS-EXACT-CONTROL", "sympy": "1.14.0"}
```

Post-edit SHA-256: `proof.md`
`f2737b328a7c31ec01b6305a268e5f9fcbec91e212fca7a7a77c7557ba893ff0`;
`check_i2_embedding.py`
`811acc9aaf982805dbebf2aa47f3c3fa01ebec4d5d5883ef2ba740480e8265f1`.
