# Independent audit execution

Frozen packet:

* base declared by the packet: `main@550ac6f129992f4705db18320180806a97db298e1`;
* current audit checkout: `main@2cfa527ea5a43c26be36e6f446013eb5218bd8a2`;
* packet proof SHA-256: `2d5d4b466652796c8c3b8851c377779c3bf4324016fc1b24725c6be49c9a5591`;
* packet checker SHA-256: `b851134428af590e355c6c539e6ff5c78e08fa0c982c9f080c85cfde23f49949`.

Commands:

```text
python3 research/frontier-prompts-20260921/R1-TUBE/I2-boundary-conductor-550ac6f1-astra/check_boundary_conductor.py
python3 research/frontier-prompts-20260921/R1-TUBE/I2-boundary-conductor-550ac6f1-astra/review-i2-boundary-20260921-2cfa527e/independent_oracle.py
python3 -m py_compile research/frontier-prompts-20260921/R1-TUBE/I2-boundary-conductor-550ac6f1-astra/review-i2-boundary-20260921-2cfa527e/independent_oracle.py
```

Observed environment: Python 3.14.6, SymPy 1.14.0.

Observed output:

```text
PASS: 105 exact local/source assertions
PASS: 159 independent exact assertions
```

The independent oracle checks all source-count rows for `e=2,...,15`, the
triple normalizer and residual for `e=2,...,10`, the signed boundary identity,
the order coefficient under a normal/tangential frame change, scaling by a
target equation unit, and three deliberate mutations. It does not verify the
actual Keller source, divisor multiplicities beyond the local model, a global
line-bundle descent, or compactified infinity order.
