# Handoff: Helali (72,108) intake

VERIFIED — Verdict: all certificates replayed here; finite exclusion only.
VERIFIED — Read base: e6bbf5c92eb199f07f03d2bde1db24b6f5be99de.
VERIFIED — [Source](https://github.com/bilLkarkariy/jc2-72-108-exact-certificates/tree/c530fe44e5f53b17840110931803e7c7c5a24cde): c530fe44e5f53b17840110931803e7c7c5a24cde.
VERIFIED — BEFORE/AFTER surviving Keller class: unchanged. No promotion.

VERIFIED — Replay: PASS in 71.657 s; peak observed aggregate RSS 293,961,728 bytes.
VERIFIED — Memory: RSS watchdog at 90% of 16 GiB; native setrlimit was rejected.
VERIFIED — Total recorded checks/replays: 137.513 s; no resource/deadline stop.
VERIFIED — Fresh checkpoint hash matched; exact first block DIM=0, VDIM=35.
VERIFIED — 72 exact controls passed, including deliberately mutated certificates.

VERIFIED — Learned: the first-block Wronskian gives a three-branch-value
rational map for degrees (2k,3k), hence finitely many normalized first-block
points at each k. This does not force incompatible lower bands.
VERIFIED — Case 2 core: residuals (0,1,7,9). Case 1 hard core: original
residuals [4,5,8,9], plus pre-division h=0 unit certificates on both signs.
VERIFIED — Mixed-prime identification remains OPEN: the transformed bracket
is x², and coefficient h/signs are not source top/valuation data.
VERIFIED — [GGHV tables, pp.27–28](https://arxiv.org/pdf/1708.07936v1) provide degree-125/126 candidates; their
reduced polygon systems were not derived or searched.

VERIFIED — Files and SHA-256 (remaining inputs/logs are hashed in freeze.json):

```text
result.md: 1e2241464dbad34389fd5a5d06b23e0363a38c0e69ed06bea4549d39c4152c63
anatomy.md: 46f732bfc7edbe21cca00c9972d1e54e5be3e8e347a304f942d54c3a17cba0ac
transfer.md: d1d014b03d6a3e1d80b5ee989dae76e7291cfb971a23aca45d0b9a965d6ff611
check.py: 4dfeae86a20364fbd6e6694d37fc68f2d6f1f34106040c409fdb7ec2dbe5dca6
run_bounded.py: 073843bb55b4a2f7709b4f88837d1e6ee406fecb6f3bf6b03eb37c354bd56d1c
prepare.py: 7f434f591792bc2670e678ed6a2d3c81d06cb1d25b55feea89a9252aad7bd9b7
rederive.py: dd3663779db234dcd27f40d7cb6fc21931654c6b97b87da3b327142a41ade202
firstblock-recheck.sing: 2a11b048565ffc8290b6b8c4af74dfd4554a67e649f6ab91938504e1a1b8842b
freeze.json: 2b650dc180856fc501416776a2303d2b3e4c20ef9832c09b718c05ceb2c4360e
```

VERIFIED — Re-run sequentially from /Users/ert/proj/jc2:

```sh
D=research/experiments/cross-library/helali-72-108-intake-20261021
P=/Users/ert/proj/jc2/.venv/bin/python
"$P" "$D/prepare.py"
"$P" "$D/run_bounded.py"
REPLAY_STEP_SECONDS=300 "$P" "$D/run_bounded.py" firstblock Singular -q "$PWD/$D/firstblock-recheck.sing"
REPLAY_STEP_SECONDS=300 "$P" "$D/run_bounded.py" rederive "$P" "$PWD/$D/rederive.py"
REPLAY_STEP_SECONDS=300 "$P" "$D/run_bounded.py" controls "$P" "$PWD/$D/check.py"
```

HYPOTHESIS — First remaining source implication: the complete GGHV reduction
sends every original (72,108) Keller source to one of these empty systems.
That imported theorem was not independently reproved. Beyond finite degree,
the first gap is a source-forced family-wide lower-band incompatibility.

VERIFIED — Next step: controller review and its own “replayed here” update;
bank the scoped rigidity lemma. Do not launch a degree campaign or infer a
missing-prime theorem from the certificates. See incidents.md for limitations.
