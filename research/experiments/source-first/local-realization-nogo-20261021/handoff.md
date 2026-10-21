Read base revision: d26d5ec4cb0b194738af9b0b58b77c49ef8e3187.

VERIFIED verdict: NO-GO PROVED for finite observations of polynomially realizable missing-prime data; unrestricted abstract realization remains OPEN.

Owned directory: research/experiments/source-first/local-realization-nogo-20261021/.

VERIFIED findings:

- Every finite source-marked jet at a hypothetical Keller missing prime has a non-Keller polynomial realization. Use P_N=P+P*f(P,Q)^N, Q_N=Q, where f defines the boundary image.
- The NEW full normalization has the same completed DVR, residue map and ramification index, including e=1. No global equality of normalizers is assumed.
- Explicit polynomial families achieve arbitrarily high Keller order at actual mixed-sign missing primes. One monic family preserves the entire normalizer and its open source plane.
- Exact completed germs, or J=kappa on a nonempty boundary neighborhood, cannot be matched by a non-Keller polynomial map: injectivity forces the global identity.
- Formal compatibility does not produce source polynomial membership: g=s+s^2*y has rational local mate 1/s but no polynomial mate, proved by top-y-degree descent.
- Genuine automorphisms have no missing primes: that kill test is vacuous. The supplied three-variable determinant, collisions and missing-boundary chart were checked exactly.

VERIFIED BEFORE/AFTER surviving hypothetical Keller counterexample class: unchanged.
No new actual-Keller local obstruction or blanket no-go for local proof methods is claimed.

Files and SHA256:

- check.py: 8d5f2bdfd7bb4141912a0479bbe35b82a66e2bfa94f6dc925d63b16e38ff00fa
- checks.json: c7423dee293b734c93f2943368dd6e16198862ea725d5c70198ac88c8ebf92b0
- result.md: 7e0ed0cde87fde32fd7889ffde6ba197506a5ad289c553ffa9bd992fe758210a
- freeze.json: 77e9235596d663f6f2d9d5f76fe05e5aa3e6a83319fac39b90d43be388a23a8c
- handoff.md: this summary; excluded from the manifest to avoid circular hashing.

Re-run from /Users/ert/proj/jc2:

```sh
MPLBACKEND=Agg /Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/local-realization-nogo-20261021/check.py
shasum -a 256 research/experiments/source-first/local-realization-nogo-20261021/{check.py,checks.json,result.md,freeze.json}
```

VERIFIED checks: 26 exact-arithmetic records; positive, negative and deliberately mutated controls; no unexpected failures. Universal conclusions use the written proofs, not finite extrapolation.

HYPOTHESIS / first unproved implication left: arbitrary abstract finite local Keller-compatible data, without an existing polynomial realization, admit a simultaneous polynomial source and the prescribed full-normalization prime.

Recommended next step: controller-arranged independent reconstruction of the center/DVR argument and finite-versus-exact quantifiers. Reopen general realization only for a concrete datum with a polynomialization mechanism or source-membership obstruction.

VERIFIED limits: author proof/self-check only; no independent reviewer, promotion, delegation, cluster work, shared-file writes, commits or pushes.
