# Fresh verification of the published checker

21 September 2026. Publication checked at dbb9d09e8923d54178c0cddbeae0d2f476dff5f0.

The original connector upload omitted eight comment lines from check_envelope.py. The published blob is 85a17be7780b80ded3b9e9f74a2c0d2d9dfe0930 (13,175 bytes), not the archive's 5734eb9ececd83579b2f833b62830f5086429504 (13,772 bytes). This continuation reconstructed the published bytes, matched their Git blob hash, and compared the two parsed Python ASTs: equal. The historical checks.json remains unchanged and refers to the archive checker.

Actual fresh commands:

    python /mnt/data/live_check_envelope.py --output /mnt/data/live-envelope-checks.json > /mnt/data/live-envelope-run.log
    python -m py_compile /mnt/data/live_check_envelope.py

Both exit zero. Python 3.13.5, standard library only. Fresh published-checker SHA256 b124e4fcc9508f8f17ba7e6e71953c84bf4b86a3c9a0d4dca48aa31e12a0747c. Fresh full receipt SHA256 e28496ceeb1815471452d4a4615eb25fde95b304268410305862262ab46a5d59.

The run has 14,197 checks, n=5,6,7,8 group fixtures, 1,393 Euclidean resolution instances, 2,458 low-r arithmetic instances, and seven detected producer mutations. This is execution evidence only, not a new independent review of Nori applicability, the based subgroup identification, polynomial realization, or the all-degree mathematics.

literature.md and dependencies.json now restore the previously omitted provenance. freeze.json distinguishes archive and published artifacts instead of falsely assigning one checksum to both. The mathematical proof and controls remain byte-identical to their delivered archive copies. Their historical NOT PUSHED headers describe the initial archive state; push-record.md and Git history record subsequent publication. No authoritative proof status is changed.
