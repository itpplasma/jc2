# Execution receipt

Source base: `main@550ac6f129992f4705db18320180806a97db298e1`.

Command:

```text
python3 research/frontier-prompts-20260921/R1-TUBE/I2-boundary-conductor-550ac6f1-astra/check_boundary_conductor.py
python3 -m py_compile research/frontier-prompts-20260921/R1-TUBE/I2-boundary-conductor-550ac6f1-astra/check_boundary_conductor.py
```

Environment observed:

```text
Python 3.14.6
SymPy 1.14.0
```

Output:

```text
PASS: 105 exact local/source assertions
```

The checks cover the source-count rows, smooth/node/contact polar
coefficients, multiplicity-two and multiplicity-three monomial branches,
the all-checked finite triple normalizer for `e=2,...,7`, the displayed
polar-tail coefficient identity in the finite local model, and two deliberate
mutations. They do not verify the global source adapter, the polar-tail
identity as a theorem, the compactified infinity order, or JC2.

Packet hashes after the run:

| file | SHA-256 |
|---|---|
| `proof.md` | `2d5d4b466652796c8c3b8851c377779c3bf4324016fc1b24725c6be49c9a5591` |
| `check_boundary_conductor.py` | `b851134428af590e355c6c539e6ff5c78e08fa0c982c9f080c85cfde23f49949` |

No repository-wide gate, Lean check, independent mathematical review or
authoritative promotion was performed.
