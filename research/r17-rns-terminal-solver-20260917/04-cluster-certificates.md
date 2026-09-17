# Exact symbolic parameter certificates returned from sCluster

Slurm array 2816923, all six tasks COMPLETED with exit 0:0. Source checkpoint
`25352b8c4e374a3841f090d7ff5f434ee30c9885`; route, immutable paths, scheduler
command and limits are in `results/cluster-launch.json`. Source stage and
accepted outputs remain on the cluster. Every task carries its actual
software version, timestamps, hostname, `/usr/bin/time -v` resource report,
input digests, exact Singular transcript and SHA256SUMS. No floating point or
modular inference is used.

The CAS was Singular 4.4.1 (44100) on sCluster. Tasks 0-2 took three scheduler
seconds each; tasks 3-5 took one second each. The actual CAS elapsed time and
peak RSS are recorded separately in each `resource.txt`, since scheduler RSS
sampling can miss short processes. The computation used syzygies and ideal
lifts over Q[c], with no randomized discovery step.

For `H=x^2*y^3`, `r=2,s=3`, and `P=H^2+x+y+c*M`, Q ranges over the COMPLETE
rectangle 0<=deg_x<=6, 0<=deg_y<=9, with its irrelevant constant removed.
Each family returned a polynomial vector w(c) with

    w(c)^t M(c)=0, w(c)^t e=1.

| Extra monomial M | Jacobian rows | Q columns | Nonzero dual rows | Maximum c-degree |
|---|---:|---:|---:|---:|
| xy | 118 | 69 | 7 | 1 |
| x^2 y^3 | 125 | 69 | 10 | 2 |
| x^3 y^2 | 127 | 69 | 14 | 2 |
| x y^4 | 126 | 69 | 16 | 2 |
| x^4 y^5 | 122 | 69 | 26 | 3 |
| x^3 y^6 | 124 | 69 | 10 | 1 |

These are characteristic-zero exclusions for every complex c in the six
displayed families, including zero and all rank-drop values. The top Q
coefficient was allowed to vanish, so the excluded relaxation contains the
corresponding actual RNS sector. No restriction to a numerical parameter or
a guessed Q support was introduced.

All six transcripts and input manifests were retrieved explicitly. The local
checker verified their hashes, reconstructed 414 Q columns by independent
native differentiation, checked that each dual belongs to Q[c], and verified
every matrix product and normalized source value. Exact dual rows and stdout
digests are recorded in `results/mate-certificates.json`.

Publication repair after checkpoint 3757d701: the repository-wide `*.out`
ignore rule had omitted the raw CAS and scheduler transcripts from Git, even
though the retrieved files were present and verified locally. The packet now
explicitly admits these evidence files. The frozen gate hashes every task
artifact, the submission script and the launch manifest, so a clean checkout
can reproduce the same verification. No mathematical output was changed.

Reproduce the independent verification with:

    python3 research/r17-rns-terminal-solver-20260917/scripts/check_mate_modules.py \
      --runs research/r17-rns-terminal-solver-20260917/results/cluster

## Pattern extraction and pivot

All six duals contain the native leading-gradient coefficients -1/4 and -1/6
at rows (3,6) and (4,5). Their remaining rows depend on the perturbing exponent;
no common universal dual for arbitrary U has been established. This suggests
solving the two native critical equations symbolically, including their
exceptional determinant values, instead of adding more support blindly.

The next all-parameter test is `P=x+x^a*y^b+y^d+c*x^i*y^j`, with the literal
rectangle bounds and a,b>=2. The planned eliminant uses t=y^d/x. The predicted
critical-point mechanism has a repeated-factor exception
`P=x+y^b*(x^(a/2)+/-1)^2`; this case must be handled by its actual constant
vertical fibre and the recorded U2 source-line lemma. No universal claim is
made from the table, and arbitrary mixed U,V remain OPEN.
