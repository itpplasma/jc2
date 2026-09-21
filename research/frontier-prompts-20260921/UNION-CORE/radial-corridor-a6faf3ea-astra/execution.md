# Execution and scope record

Actual sandbox commands (all paths below are in this session, not a claimed
shared repository checkout):

```sh
python /mnt/data/uc-radial/radial-corridor-a6faf3ea-astra/check_odd_endpoint.py --output /mnt/data/uc-radial/radial-corridor-a6faf3ea-astra/odd-checks.json
python -m py_compile /mnt/data/uc-radial/radial-corridor-a6faf3ea-astra/check_odd_endpoint.py
python /mnt/data/uc-radial/radial-corridor-a6faf3ea-astra/check_rational_ray.py --output /mnt/data/uc-radial/radial-corridor-a6faf3ea-astra/ray-checks.json
python -m py_compile /mnt/data/uc-radial/radial-corridor-a6faf3ea-astra/check_rational_ray.py
```

Final runs: exit 0. Python 3.13.5, SymPy 1.14.0. The odd-endpoint checker
passed 136 assertions, 3003 exact budget regressions, six mutations. The
rational-ray checker passed 135 assertions, 576 angular configurations,
8569 endpoint-subset cases, 5184 integer-criterion cases, 27 tied-infinity
calibrations and eight mutations. These counts are reported separately;
none is an exhaustive test of possible Keller sources.

One earlier rational-ray checker run failed at the unwanted-core tangent
cone test because Poly.homogeneous_order() was incorrectly used as a
lowest-total-degree query. The repair computes the minimum monomial degree
and checks the actual tangent cone u^2-t^2 explicitly. The corrected checker
then passed 79 assertions; adding the tied-infinity coefficient tests and
the matching paper application produced the final 135-assertion run. No
mathematical counterexample was removed or suppressed.

The exact specification-to-code map is visible in the named assertions:
polynomial substitutions certify the normalizations, polynomial gcds give
reduced rational degrees, Fraction arithmetic checks root-ray disjointness,
bit masks test the endpoint-count inequality, and exact series give the
new negative-exponent contact. Samples failing the criterion are recorded
as ineligible, NOT called Keller examples or excluded by the theorem.

SHA-256 and Git blob hashes of the exact proof/checker bytes were computed
locally and compared with the GitHub create_blob results. They match.
The first endpoint checkpoint was pushed by a non-force main ref update
and main was read back as 5334dce8cf8f1d76ac4e2db5548b244c01a148a4.
Subsequent main refresh ea118a912e1cfb950374ce3def51fba4cc0391b9 changed
other lane reviews and shared summaries, not these logical dependencies.

No independent proof review, independent specification-to-code review,
repository-wide gate or Lean build is claimed. The paper proofs, not these
finite calculations, supply the stated all-parameter quantifiers.
