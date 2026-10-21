# Incidents and corrections

VERIFIED — No algebraic certificate failed. All failures below were located
before proceeding and none was treated as emptiness or a theorem.

VERIFIED — The web fetch of the pinned GitHub tree returned a restricted-URL
error. Exact URL: https://github.com/bilLkarkariy/jc2-72-108-exact-certificates/tree/c530fe44e5f53b17840110931803e7c7c5a24cde .
Git clone into the permitted scratch location acquired the exact commit.
Initial `ls` calls reported that the scratch and owned directories did not
yet exist; both were subsequently created.

VERIFIED — `runtime/dependencies.log:1`: the repository Python has no pip.
The direct import probe failed at `<string>:1` with no gmpy2. Installing
pinned gmpy2/python-flint under owned runtime/deps using uv resolved this;
the shared venv was not changed. The initial uv invocation used uv's default
cache (a package-manager side effect outside the owned tree); prepare.py
explicitly relocates that cache under owned runtime for reproduction.

VERIFIED — An attempted `sed` read requested `verify_exact_certificates.py`,
which does not exist in the archive. `verify_all.sh:34` names the actual
`verify_serialized_certificates.py`; that file was read instead.

VERIFIED — Initial `run_bounded.py:26` failed at subprocess creation with
“Exception occurred in preexec_fn.” The failing hook's memory setrlimit call
was isolated with individual AS,DATA,RSS probes, each raising `ValueError:
current limit exceeds maximum limit`; bash ulimit likewise returned Invalid
argument. No replay had started. The current guard uses a working aggregate
RSS watchdog, sampled every 0.1 s, with a 90%-of-16-GiB stop threshold, and
retains CPU and total wall limits. It does not claim kernel address-space
enforcement. The successful runs were far below the threshold.

VERIFIED — `controls-failed1.log:3–9` records `check.py:41` failing the second
3D collision point. I transposed3/2 to2/3 while copying extracted PDF text.
The primary LaTeX at `paper/jc2_72_108_exact_exclusion.tex:93–94` and
`docs/control-normalization.md:15–17` both give ±3/2. Exact substitution of
the wrong point(1,-2/3,13/2) gives(29/54,25/6,-5/2); the corrected points
all give(-1/4,0,0). This was a transcription error in my check, not a paper
or map failure. The erroneous expectation and failed output remain described
here; the corrected control passes. While inspecting this failure, an unrun
handwritten factor in the n=2 passport check at former check.py:48 was also
corrected by exact expansion before the next run; it is now checked as a
rational identity rather than an assumed printed factorization.

VERIFIED — The paper's Case1 display omission is substantive enough to flag:
LaTeX lines138–139 omit negative-band contributions to J1,J0. The actual
code `case1_descent_checkpoint.py:36–68` includes them and regenerated the
pinned checkpoint exactly. Anatomy.md gives the corrected formulas. Also,
`case1_cascade_machine.py:41` constructs the square-based elimination but
does not itself assert the full square identity, despite the external audit's
wording. Our check.py explicitly reconstructs and verifies it on both signs.
