# H_B author handoff: residue correction and branch-count gate

Author: Codex Astra, 21 September 2026. **AUTHOR-PROOF; not independently
reviewed or promoted.** Files are confined to this assigned directory.
No commit or push was made by this worker.

Assignment base: `87a96fd95c2a6d3109ae80341e45f2f2d1cc4f1b`.
Last dependency refresh: `747cd6aeb3c4f46217f034389c14bf2288bcea81`.
Intervening changes concern authoritative state and a distinct union packet;
the mathematical inputs listed below are unchanged.

## Result and consumer

For an actual Keller map whose COMPLETE reduced nonproper divisor is
irreducible and normalized by `A1`, put
`e=sum alpha_j f_j`, `c=sum f_j`, `J=e-c`, let `k` count missing primes,
and let `I=sum_beta(mult(beta)-1)` over finite analytic branches.

- The exact new global correction is
  `mu-1=(I+1)J+k-B`, with the explicitly defined local index surplus `B>=0`.
  The actual polynomial missing-prime maps give total finite residue loss
  `sum_j(f_j-1)=c-k`; the single infinity ramification is kept separately.
- At an intrinsic point with `b>=2` branches, let `I_out` count the same
  multiplicity loss away from that VALUE. If `I_out<=b-1`, the source is
  excluded except for `b=2,I_out=1`.
- That boundary forces one missing prime of residue degree one, index
  `e>=2`, and no source point at the selected value. Its unique other
  multiplicity-two branch has full cusp exponent `q` with `2e-1 | q`.
  Thus `mu<=2e+I_y(e-1)` and `e<=(q+1)/2`, a finite original-source
  residual for that literal profile.

This gives H_B an all-parameter source gate, including arbitrary higher
germs, intrinsic contacts, protected-rigid infinity and arbitrary actual
projection degree `N=m'r`. It is not a universal H_B producer. The same
source restriction is applicable outside H_B, but no other lane was edited.

## Deduplication and first open implication

The predecessor `R1-TUBE/source-equality-04b870fa-astra/proof.md` already
contains the local meridional-index argument and
`mu-1=e+IJ-sum L`, as well as the one-cusp/ordinary-node equality case.
Those are credited, not renamed as new. This packet proves
`sum L=c-k+B` and the all-germ selected-point gate; its equality theorem
allows singular branches at the selected point and additional branches at
the other cusp value. The local predecessor argument is reconstructed from
reviewed source interfaces, so its AUTHOR status is not hidden in a premise.

The remaining universal implication is still actual source production:
outside this gate the index/prime/surplus data are unbounded; inside its
boundary the finite local possibilities still need global relations or
same-frame geometry. Sharp polynomial finite maps in proof section 5 have
`B_z=0` for ALL `m>=2,kappa>=1`, so no strict singular-branch capacity
can repair that gap. Their etale open source is `C* x C`, not `A2`.

The math-frontier skill directed this persistence: retain the new source
restriction, sharp control and explicit residual, with no special-family
enumeration or claim of closure. Novelty remains UNRESOLVED.

## Executed verification

From the repository root:

```text
python3 -B research/frontier-prompts-20260921/INFINITY-CORE/hb-universal-87a96fd9-astra/check_controls.py
PASS_EXACT_CONTROLS
checks=600, sharp_maps=30, Artin_pairs=400
Python=3.14.6, SymPy=1.14.0
No universal topology, actual-source realization, or H_B closure tested.
```

The controls use polynomial Jacobians and resultants, exact polynomial
residue fibres, and literal permutation relations. They include A2 equality,
the reviewed A4 half-bound falsifier, omitted finite ramification and
double-counted infinity mutations, missing unramified singleton behavior,
and a transitive local-action ledger just outside the branch-count threshold.
The finite map checks are regression evidence; the all-parameter proof is
the written derivation. The transitive control is not an actual target-group
representation. No second checker, independent review, full gate or Lean
execution is claimed.

## Frozen artifacts and reviewed inputs

SHA-256 values:

```text
proof.md                 d60c4a0d9c9b47735761b0a19fd2f2d4f03b0d0fd43b368cea367ec3d1fc7d5c
check_controls.py        510cba5a1b4544650c6e4068fbf19aabe960dc64a94498cd0c4c3b6005bb1415
C/126 review             6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065
C/201 source             1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
C/202 review             ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236
C/287 source             ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f
C/288 review             f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7
source-equality/proof    14e7c4bd0d3a7f244e71eb03786586ff81fe31119c5c58e9ad540e8ca67eaa52
complex-exceptions/proof cc4460c177712235ed389280be9c673f404b4845c3708674e8c435933016efe9
complex-exceptions review 894f2c0b034c3c20b9df099c670030a17c2bfdfa1ae4dc6c90026c6fc695ea42
```

The C/288 review's printed candidate digest omits the substring `a6c20`;
the actual C/287 source digest above is recorded verbatim. Its reviewed
mathematical scope is sections 2--4.1; no claim from its unreviewed later
sections is imported. The missing-prime `A1` fact used for residue counting
comes from the explicitly reviewed one-attachment argument in C/126.

Fresh review should independently reconstruct full-germ local generation,
the `alpha_j,f_z` cycle count including index one, the global finite/infinity
ramification split, and the multibranch equality-case adapter. Preserve the
general identity if the new pointwise application needs repair, and preserve
the local sharpness control if a source adapter fails. Universal H_B and JC2
remain OPEN.

The handoff also supplies a combined uncommitted patch digest: from the
repository root concatenate `git diff --no-index -- /dev/null FILE` for
`README.md`, `proof.md`, then `check_controls.py` under this directory and
hash that exact stream with SHA-256. The base plus this patch and the
individual artifact hashes freeze review inputs without requiring a commit.
