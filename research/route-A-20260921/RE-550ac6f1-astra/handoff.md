# Retained-extension handoff

21 September 2026. Author: Codex/Astra. Status: **AUTHOR-PROOF**, not reviewed.
Frozen base: `550ac6f129992f4705db18320180806a97db298e`.
Owned scope: only `research/route-A-20260921/RE-550ac6f1-astra/`.
No authoritative file, staged index, commit, or remote state was changed.

## Result and consumer

The bounded task was to force the reviewed SF centered-power class to vanish
by extending the WM logarithmic correction through retained divisors.

The extension claim holds: the nonzero `dlog(x)` correction cannot be closed
and regular on the whole original plane. The proposed consequence reverses
the exact connecting sequence. Nonzero logarithmic trace without a closed
polynomial lift produces a nonzero trace-kernel class; it does not force
`kappa*f*c_m=0`. The proof retains arbitrary residue degree `f` in the actual
one-missing-prime SF sector.

New calculation on the credited, reviewed whole-plane non-Keller control
`F=(y,x^(a+1)y+x)`, for **every** `a>=2`:

    Tr(-x^(a-1)y dx)=-dU/U,
    [x^(a-1)dx wedge dy] != 0 in the differential trace-kernel complex.

The top form is regular on the complete smooth finite normalization, but has
no global regular primitive. Its two-chart primitives differ by `-dt/t`.
All original polynomials and source forms extend across every retained
height-one prime. The control has exactly one missing prime of index `a`
and residue degree one, and the total trace includes the retained sheet.

This is not a Keller example. Its explicit retained interior critical `C*`
is exactly where the target-coframe coefficients of the polynomial source
form acquire poles. The coordinate-free control class must not be called
the actual SF scalar `K0` class. Target descent and trace regularity still
fail in this control, while the full Keller implication remains OPEN.

Consumer: replace the next Route-A extension assignment only after review.
The first remaining implication must use the global polynomial Keller
coframe in addition to extension; absence of a logarithmic correction alone
has the opposite connecting consequence. No new exclusion or equivalent
inversion criterion is supplied.

## Frozen review inputs

| File | SHA-256 |
|---|---|
| `01-retained-extension-and-connecting-class.md` | `a23a872d312d56be4da319dec54940519a74f3d5e23c0e16994efa8d46c80042` |
| `check_retained_extension.py` | `02c2be09fce16e399f08b38757414b1d16abed2d3e99c0e00ecd2347ed9e89c9` |

Concatenating, in that order, each file's `git diff --no-index -- /dev/null
<file>` output gives patch SHA-256
`4b71be4885e64172d38d942d0aa412dc8799d1ca291f99bc09078c0999cf7bc9`.
This handoff is a receipt, not an input to that two-file patch digest.

The source-pinned dependencies were read, including their actual reviews:

| Dependency | SHA-256 |
|---|---|
| `WM-75bb5782-astra/01-weighted-jacobian-collar-boundary.md` | `902a80f2235d3c30f1cbef7e34417956dae8efbc364e1b6b05bb3a610b85907f` |
| WM `review-independent-20260921-75bb5782/review.md` | `4e59e6e6a6254dd268787955316b45c88e9ef7de78bbcca9913f5087515fa202` |
| `SF-958d25f2-astra/01-collar-coefficients-and-trace-kernel.md` | `de295277dc661b42185236f77c902ef35809895ac7a98b6ceececf80740319ff` |
| `A0/13-algebraic-trace-image-and-kernel-cohomology.md` | `797910eb4cf2399c55b8409ebbac1eceb58c4a4db26438f0b6db93c0eda8c839` |
| `A0/14-luna-review-algebraic-trace-image-and-kernel.md` | `8b2d3d328fa902d4cc337d1e8c56a403ca2d1031057b756bd99a0826f831f297` |
| `trace-regularity-51b82ecf-astra/proof.md` | `55dac5397903aa155699e4ec17f4a9e1eb1c36174e87faced1f22865a9f2d540` |
| `review-trace-control-79b4c117/review.md` | `54a511cf1b2782a413c215a866a6bd2e2d02d621c05802fbb314470c3a2aed35` |

The A0 paths are in `research/frontier-parallel-20260920/`; the other paths
are in `research/route-A-20260921/`. The family is credited to the reviewed
trace control and its earlier source-cross-direction construction. No
priority or novelty claim is made.

## Executed checks and limits

Executed from the repository root:

    python3 -B research/route-A-20260921/RE-550ac6f1-astra/check_retained_extension.py

Output: `PASS_FINITE_RETAINED_EXTENSION_CONTROL`; **827 exact checks**,
including **43 rejected mutations**, for `2<=a<=8` over `Q(U,V)`.
Environment: Python 3.14.6, SymPy 1.14.0. The principal trace oracle uses
complete multiplication matrices, independently of the proof's root
interpolation method. Both were authored in this packet; this is not an
independent mathematical audit. The all-index assertion rests on the proof.

The local writing heading check passed for the proof. No Lean build, full
repository gate, or independent mathematical review was run. The
math-frontier skill directed the falsification at the exact connecting-map
implication; the writing skill kept the retained-extension and Keller
premises distinct in the referee-facing note.

## Independent review request

Check the connecting-map direction in the actual SF complex, the residue
obstruction across `x=0`, the coordinate-free trace complex, and the full
degree-`a+1` trace calculation. Reconstruct the complete-normalization
two-chart obstruction to a global regular primitive. In the control, inspect
the retained critical divisor and the failure of the polynomial Keller
coframe; reject any transfer of its differential class into SF's scalar
quotient without that coframe. The first open full-Keller implication must
remain open even if every statement in this packet passes.
