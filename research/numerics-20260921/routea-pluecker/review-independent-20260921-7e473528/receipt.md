# Independent Route-A Pluecker audit receipt

Date: 21 September 2026.  This is a review of the uncommitted packet
`research/numerics-20260921/routea-pluecker/`; no candidate, PLAN, proof graph,
route ledger, or authoritative status file was edited.

## Frozen input

The review started at `HEAD`
`373150500162856733f217bf215f7583f6412998`.  The pre-review whole-worktree
binary patch digest was
`e82073bf44758dc5a523d1c9b974353999e9edb0d3fd14d8556189a93ee36eba`.
The routea-pluecker packet was untracked, so its input is frozen by these
SHA-256 values:

```text
README.md                    7e4735284bb521c11068319b77f238359479e6985f622a617cd7119d49a7f591
independent_oracle.sage      b1a154bc10d865b0c8336627ed13923c9ab6bd1e9f187fc7a0dc0873ab68cdc6
pluecker_groebner.py         b16738c866caccfbc0325fad41d794ce007b52ab5f96ae99a9910b39ce229f03
results/author-D1.json       bd15655fbfa38dd9066c285956d7ed4ae71a82ed18ea0cf437bd5ef317b12828
results/author-D2.json       a94b39abd9da300c83cac7ce492d7fe9ae6496d003e601db7149dee74db3811e
results/author-D3.json       2c4ab97ba71b4e1ffc1e4e819bb8d9f9bf7eadb5d923cda852f36d8f8ff466cb
results/author-main.json     9d58d8eb0a5236522a31d424e53150f0e7992e350474f45f2a33685b77a580dd
results/independent-main.json 6454f8553656ee56272293047aee5e6f4602dc73f6a3553d954660202864defc
run-receipt.md               8a4e88d875c57e76c36e09c6bea83e6ae173b892e0cc4df28479825369afa71b
```

The adjacent coframe review inputs used for dependency context were also
unchanged at review start: `routea-coframe/README.md`
`a9eb3a01b2cae19e5b89a2ed75cc04521e0ca72cd2fae284f4cbf75fa6cc3250`, its
review `21e565638859af0f3663d5a2bc42cb011764d79ae841b551a3503b41782fe9af`,
and clean-room oracle `b1fe8c1760f154310f935401e3061419efcf9681851bc92dee54c7399dc0aae0`.

## Commands

The independent reviewer oracle was run for degrees 1 through 4:

```text
uv run --no-project --with 'sympy==1.14.0' python review-independent-20260921-7e473528/independent_audit.py --a 2 --m 2 --degree D --output review-independent-20260921-7e473528/independent-D${D}.json
```

It uses a separately written `Fraction` RREF for the Laurent kernel, direct
exponent-pair Poisson arithmetic, and SymPy's exact QQ Groebner backend.  It
does not import either packet implementation or the Sage oracle.  The source
SHA-256 is `0b023d7f6dc83d425a3ec66ed951a28c52a3a6f24086c56fca25cfb5e67875de`.

The frozen packet implementations were replayed to temporary paths:

```text
uv run --no-project --with 'sympy==1.14.0' python routea-pluecker/pluecker_groebner.py --a 2 --m 2 --degree 4 --output /tmp/routea-review-author.json
/usr/local/bin/sage routea-pluecker/independent_oracle.sage --a 2 --m 2 --degree 4 --output /tmp/routea-review-sage.json
```

Both exited 0 and reproduced the packet payload hashes
`4bcf0ba5772ec264542db7802ee8e8cb7ad44043dd6ad410cb06df92a54c7cf8` and
`8789a3c528f43fb71ec2d6019445d0d1c329e48787cc227c7d48c8e9c6a9f761`.
The custom oracle and both packet sources passed syntax checks.  Sage created
its standard transient preparse file; it was removed before handoff and is
not part of the frozen candidate packet.

## Review-output hashes

```text
independent_audit.py       0b023d7f6dc83d425a3ec66ed951a28c52a3a6f24086c56fca25cfb5e67875de
independent-results.json   20607df140cd9fe162d3795fab224c550bdc1a6ae23932e2db1661bbd6c8cbf3
independent-D1.json       cbd83d8a530d2a8ea30cd00146dab376856532ef9594e2632bd7bec5bc6bb5a6
independent-D2.json       d15a42675548af9df3d1e9b5b5bfda590985b105fc5790f9c77a3a2d9ac8152c
independent-D3.json       512814b1bfe3ce5d00505a38116227593f922e8b5aef789789e4704674a2a161
independent-D4.json       20607df140cd9fe162d3795fab224c550bdc1a6ae23932e2db1661bbd6c8cbf3
```
