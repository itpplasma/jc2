# Actual author executions and limits

21 September 2026. Python 3.13.5, SymPy 1.14.0; current container.
Commands executed from /mnt/data/r1-slack-one:

    python check_slack_one.py --output checks.json > run.txt
    python check_marking.py --output marking-checks.json > marking-run.txt
    python -m py_compile check_slack_one.py check_marking.py check_boundary_retained_replay.py
    python check_boundary_retained_replay.py --output boundary-replay.json > boundary-replay.txt

The first checker passed 72,658 assertions and rejected all nine subprocess
mutations. Coverage: 7,769 scalar records, 34 equality records, 35,585 finite
cone-origin packages, 3,481 cone integer pairs, 84 Kummer contact pairs and
three positive scalar fillings. One positive filling also has the literal
transitive ten-sheet torus-exterior permutation certificate. The I=2 scalar
control is NOT excluded and is NOT claimed to be a Keller source.

The second checker passed 128,691 assertions and rejected all three
subprocess mutations: hidden eta twist, wrong u orientation and wrong
normal-bundle transition. It covers 288 local symbolic fibre instances and
18,300 integer corner lattices, including negative corner exponents and
blowup covariance. The mathematical proof of moving-disk separation,
relative collar and cap surgery is paper 03, not these finite identities.

The third command byte-compiled all three scripts. The separate archived
boundary checker, copied byte-for-byte under the temporary replay filename,
passed 7,767 assertions and twelve mutation claims. Its exact archive Git
blob is 16a39d4656a391b9155b1c953f904b3f2c9dca36. The formerly published
6dfae14c blob had a newline replaced by + and did not replay. The two other
corrupted archive files were also identified as single-byte LF-to-plus
mutations. They are restored separately, not hidden by a new manifest.

No fresh independent reviewer was invoked by this session. No complete
repository checkout, scripts/gate.py, Lean build, mathematical topology
verifier or unrestricted JC2 inverse construction was run. These controls
are finite evidence; universal scope rests on the paper arguments. Receipts
include the actual executed source hashes, versions and mutation failures.
