# Execution receipt

Date: 21 September 2026. Working-tree `HEAD` at test start:
`373150500162856733f217bf215f7583f6412998`.

The repository already had unrelated dirty files. This task created only the
new `research/numerics-20260921/routea-pluecker/` directory and did not stage,
commit, or edit any existing packet, PLAN, graph, or ledger.

## Environments

```text
uv 0.11.25 (Homebrew 2026-06-26 aarch64-apple-darwin)
Python 3.14.6
SymPy 1.14.0
SageMath 10.9 (2026-05-04), libSingular backend
```

The Python dependency is pinned directly in every command with
`uv run --no-project --with 'sympy==1.14.0'`; there is no project dependency
lock to import. Sage is the installed exact independent backend. No network,
remote job, or package installation was used.

## Commands and outcomes

Author implementation, degree-four main case:

```sh
uv run --no-project --with 'sympy==1.14.0' python \
  research/numerics-20260921/routea-pluecker/pluecker_groebner.py \
  --a 2 --m 2 --degree 4 \
  --output research/numerics-20260921/routea-pluecker/results/author-main.json
```

Exit 0. The exact `QQ` Groebner basis is `[1]`; the full bracket matrix has
rank 21 and augmented rank 21; `dim V=11`; the nonlinear system has 22
variables and 23 equations.

Bounded negative controls:

```sh
for d in 1 2 3; do
  uv run --no-project --with 'sympy==1.14.0' python \
    research/numerics-20260921/routea-pluecker/pluecker_groebner.py \
    --a 2 --m 2 --degree "$d" \
    --output "research/numerics-20260921/routea-pluecker/results/author-D${d}.json"
done
```

All exited 0. Their `(dim V, linear rank, augmented rank)` rows are
`(2,0,1)`, `(4,2,3)`, and `(7,9,10)`; each nonlinear Groebner basis is
`[1]`.

Clean-room independent oracle:

```sh
/usr/local/bin/sage \
  research/numerics-20260921/routea-pluecker/independent_oracle.sage \
  --a 2 --m 2 --degree 4 \
  --output research/numerics-20260921/routea-pluecker/results/independent-main.json
```

Exit 0. It reconstructs the Laurent kernel independently, verifies all 11
basis elements are integral, gives the same linear rank `21=21`, and returns a
unit transported Groebner basis. Its transported equation count is 58 because
the `(t,z)` coefficient expansion is a different presentation of the same
finite fibre.

Syntax checks:

```sh
uv run --no-project --with 'sympy==1.14.0' python -m py_compile \
  research/numerics-20260921/routea-pluecker/pluecker_groebner.py
/usr/local/bin/sage -python -m py_compile \
  research/numerics-20260921/routea-pluecker/independent_oracle.sage
```

Both exited 0. Running Sage may create its standard transient
`independent_oracle.sage.py` preparse file; it is not part of the mathematical
source packet.

## Result payload hashes

The JSON files record their own canonical payload SHA-256 values:

```text
author-D1.json       12e38e30e0ca206eb1b5f989275333f0bf779111d373fb646d353e092d19f309
author-D2.json       499f3132b389ed3fb07f57b84b7fa28b5443ae4467ac2105b0edf5bc8bbe5aa3
author-D3.json       32f248e3c0648ae6a2aceb44ed940db42baff3d89b7ad970ceacdf358f7bebd5
author-main.json     4bcf0ba5772ec264542db7802ee8e8cb7ad44043dd6ad410cb06df92a54c7cf8
independent-main.json 8789a3c528f43fb71ec2d6019445d0d1c329e48787cc227c7d48c8e9c6a9f761
```

File SHA-256 values at handoff:

```text
pluecker_groebner.py   b16738c866caccfbc0325fad41d794ce007b52ab5f96ae99a9910b39ce229f03
independent_oracle.sage b1a154bc10d865b0c8336627ed13923c9ab6bd1e9f187fc7a0dc0873ab68cdc6
author-D1.json         bd15655fbfa38dd9066c285956d7ed4ae71a82ed18ea0cf437bd5ef317b12828
author-D2.json         a94b39abd9da300c83cac7ce492d7fe9ae6496d003e601db7149dee74db3811e
author-D3.json         2c4ab97ba71b4e1ffc1e4e819bb8d9f9bf7eadb5d923cda852f36d8f8ff466cb
author-main.json       9d58d8eb0a5236522a31d424e53150f0e7992e350474f45f2a33685b77a580dd
independent-main.json  6454f8553656ee56272293047aee5e6f4602dc73f6a3553d954660202864defc
```

No independent mathematical review, repository gate, Lean run, theorem
promotion, commit, or push is claimed.
