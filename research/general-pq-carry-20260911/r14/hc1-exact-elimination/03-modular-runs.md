# HC1 modular and cluster runs

## Submission record

The staged source was the clean tree at commit `3c416975` on branch
`worker/r14-hc1-exact-elimination-20260916`. It was copied to the immutable
sCluster stage root
`/home/ert/r14-hc1-stage-3c416975-clean` through the relay
`192.168.178.28` (`mailuefterl`) and the WireGuard transit host `faepmac1`.
The final sCluster hop used the accepted RSA key explicitly:

    ssh 192.168.178.28 \
      'ssh faepmac1 ssh -o BatchMode=yes -o IdentitiesOnly=yes \
       -i /Users/ert/.ssh/id_rsa scluster <command>'

No computation was run on `faepmac1`; it was used only as transit. sCluster
was selected because the infrastructure note identifies it as preferred and
the aCluster preflight showed an unrelated existing JC2 job owned by `ert`.
No aCluster job was submitted or cancelled.

The exact-control job was submitted as:

    sbatch --parsable \
      --export=ALL,JC2_HC1_STAGE=/home/ert/r14-hc1-stage-3c416975-clean,\
      JC2_HC1_RUN_ROOT=/home/ert/r14-hc1-runs-3c416975/exact-scluster \
      /home/ert/r14-hc1-stage-3c416975-clean/scripts/run_exact_controls.sbatch

The modular replay was submitted with the same stage and a distinct run
root, using `run_modular_rank.sbatch`:

    sbatch --parsable \
      --export=ALL,JC2_HC1_STAGE=/home/ert/r14-hc1-stage-3c416975-clean,\
      JC2_HC1_RUN_ROOT=/home/ert/r14-hc1-runs-3c416975/modrank-scluster \
      /home/ert/r14-hc1-stage-3c416975-clean/scripts/run_modular_rank.sbatch

Slurm returned job IDs `2791476` and `2791477`. Both jobs reached
`COMPLETED` with exit code `0:0`; the scheduler records were respectively
elapsed `00:00:07`, maximum RSS `1792K`, and elapsed `00:00:01`, maximum RSS
`1792K`. The batch stderr files are empty. The captured stdout and stderr
files are in `results/remote-scluster/`.

## Exact-control job

The batch input requests one CPU, 16 GiB and two hours. Its exact commands
are in `scripts/run_exact_controls.sbatch`; the generator/verifiers are
hashed in `results/remote-scluster/exact-scluster/RUN_MANIFEST.final.json`.
The sCluster software reported by the result payload is Python `3.11.2` and
SymPy `1.11.1`. The commands completed with exit status zero:

    python3 x1/verifier/test_pipeline.py
    python3 x1/verifier/test_mate.py
    python3 x1/verifier/dual_independent.py x1/certificates/degree72-duals.json
    python3 x2/check_seed_fibres.py
    python3 x2/check_construction.py
    python3 x2/validate_candidate.py x2/candidates.json
    python3 scripts/fixed_a_mate_check.py --output <run-root>/results/x2-fixed-A.json

The result files and final manifest have these SHA-256 values:

| output | SHA-256 |
|---|---|
| `x1-dual-independent.json` | `224ba9f3c874f84595b4cfaedeccb59137b8e1fa6b9ab0084fb1119f3b354385` |
| `x1-mate.json` | `768833526cf8d95bcff60770f40069d972bc655c94f792f4b7ca645fd54e8f27` |
| `x1-pipeline.json` | `7a6feeb70327cca3d909746e1244a4db692c950ffcd1d741f4a984dbd8ff83dc` |
| `x2-candidates.json` | `aaa9baf95dde3bd516d287a53f516ecd611748fddb0b31ccc03a0b33f42e8b3b` |
| `x2-construction.json` | `ffc5de076b2b316fc57b62b97bf8dbc946628b0a8002ca8b8793f15d9d2d482a` |
| `x2-fixed-A.json` | `1ed30a764290376d438f8ace865b3323cf1f6a06af4eff5a4a279e089d83d0b9` |
| `x2-seed.json` | `65856bd041f4a0a6214a774e83d851d1bc584be744649184158e738884a7d642` |
| `RUN_MANIFEST.final.json` | `aaff210678c69905fc005f20bf3566366fce532371613928b7877b3ba6dd6c22` |

The complete checksum file is
`results/remote-scluster/exact-scluster/SHA256SUMS`.

## Modular discovery job

The batch input requests one CPU, 8 GiB and one hour. The command was:

    python3 scripts/modular_rank.py --output <run-root>/results/modular-rank.json

It used the exact integer source matrix and sparse Gaussian elimination over
`F_p`, for `p = 101, 1009, 32003`. The ranks were identical at all three
primes:

| `(lambda,mu)` | rows | rank |
|---|---:|---:|
| `(0,0)` | 2100 | 2100 |
| `(1,0)` | 3927 | 2123 |
| `(0,1)` | 3051 | 2121 |
| `(1,1)` | 4341 | 2123 |

The modular result is explicitly tagged `DISCOVERY_ONLY`. It is not used as
a characteristic-zero emptiness or lifting certificate. Its SHA-256 is
`fe31fc73b063a994158348b14ef232ca44b3fba2bf5777b08504e1052ed8671d` and
the final manifest SHA-256 is
`78476df85eae717404fb583d98f9b1cd19f72a86b6db788456b68d042e47f61c`.

## Local retrieval check

`scripts/check_hc1_results.py` independently recomputes every checksum in
both retrieved `SHA256SUMS` files and checks the result-status boundaries.
The check is standard-library Python only and is intended to be run from the
repository root as:

    python3 research/general-pq-carry-20260911/r14/hc1-exact-elimination/scripts/check_hc1_results.py
