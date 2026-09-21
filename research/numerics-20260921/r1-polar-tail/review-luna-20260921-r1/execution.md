# Independent execution receipt

Date: 2026-09-21.  The shared checkout advanced during this audit.  The
author packet was first replayed at `main@991ceef1` (the requested starting
revision) and again at `main@8d6556b92bca8ab010b893453d22106abfbe9347`; both
replays produced the same JSON and
`PASS: 25 recurrence rows, 15 full eliminations, and 3 controls verified`.
The rewritten oracle below ran at `main@c137b7a47582ccc15baf29de94ac66818ca41b36`.
Later changes through the final observed `main@2a021bf8` touched PLAN/proof
graph or unrelated Route-A files, not the source packet or its R1 dependency
files.  No reset, checkout, stash, or authoritative edit was performed.

## Environment

```text
macOS-26.6.2-arm64-arm-64bit
Python 3.14.6
SymPy 1.14.0
uv 0.11.25 (Homebrew 2026-06-26, aarch64)
```

The rewritten oracle was run in an isolated uv environment:

```text
uv run --no-project --with 'sympy==1.14.0' python \
  research/numerics-20260921/r1-polar-tail/review-luna-20260921-r1/independent_oracle.py
```

Observed output:

```text
HEAD c137b7a47582ccc15baf29de94ac66818ca41b36
python Python 3.14.6
sympy 1.14.0
sha256 83670dee62c1b41d1f2e182c6dfc75226760231fcad84c1bdb0c75a0f41f7b2c enumerate.py
sha256 dbf6d692513f626314d2428f237f8fa824e7e639fb7f3407a0c17c2ae12950d0 verify.py
sha256 9ef353cbe80b78d31cf535b09a7df42f167873d40751a66584e886b34db966b4 certificates.json
PASS: 25 certificate rows with full elimination; 14 unrelated-polynomial rows; 4 mutation assertions; 1 frame assertion
```

As a final post-write recheck, the same command was rerun at
`main@2a021bf817abf41036e303c0efb344e1668590f5` and returned the identical
`PASS` line.  The packet files and the independent oracle were unchanged.

The rewritten oracle is `independent_oracle.py` in this directory.  It does
not import either author script.  It constructs the antiderivative by a
coefficient sum, factors each resultant independently, checks the exact
reduced image and pullback order for every `e=2,...,6` and
`a=-2,-1,0,1,2`, and then tests unrelated polynomial `f` examples.

## Packet hashes at review

```text
9b5447af9e72fcaa82fdc7aa3062d0fd39852685a609de0c67e0debbac09701a README.md
83670dee62c1b41d1f2e182c6dfc75226760231fcad84c1bdb0c75a0f41f7b2c enumerate.py
dbf6d692513f626314d2428f237f8fa824e7e639fb7f3407a0c17c2ae12950d0 verify.py
9ef353cbe80b78d31cf535b09a7df42f167873d40751a66584e886b34db966b4 certificates.json
527ae2335db3e0ae06222fe4af1b97e4949dbd3c4cf2c89c69307bc1b011d91f execution.md
```

The packet itself declares source base
`293d91bc84f6cf8a10592d9e493cdcf877dadc5e`.  That is retained as provenance;
the review does not silently relabel the uncommitted packet as being authored
at the newer HEAD.

The reviewed input node was also frozen by these observed SHA-256 values:

```text
2d5d4b466652796c8c3b8851c377779c3bf4324016fc1b24725c6be49c9a5591  R1-TUBE/I2-boundary-conductor-550ac6f1-astra/proof.md
f974360520d24530623b4e8ffddffb0aa10bcc27f389139dd04c83f67a5b86d7  R1-TUBE/I2-boundary-conductor-550ac6f1-astra/review-i2-boundary-20260921-2cfa527e/review.md
b851134428af590e355c6c539e6ff5c78e08fa0c982c9f080c85cfde23f49949  R1-TUBE/I2-boundary-conductor-550ac6f1-astra/check_boundary_conductor.py
f8e8d6b1178e551c95ec3846869c9bedda60d7db0587b3b8b5c8e42997d8204b  R1-TUBE/I2-boundary-conductor-550ac6f1-astra/execution.md
2b96cf66c8ac792e9958aba0234422495473abc28c4a838ba3ca7fa0bf6c4d8c  R1-TUBE/I2-boundary-conductor-550ac6f1-astra/review-i2-boundary-20260921-2cfa527e/independent_oracle.py
```
