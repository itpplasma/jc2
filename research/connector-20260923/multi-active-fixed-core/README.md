# Multi-active fixed cores and collapsed active fibres

23 September 2026. Additive connector contribution. **AUTHOR-PROOFS; independent source/topology review required. JC2 remains open.** All writes of this session are confined to this directory; no existing proof, review, plan or status registry is changed.

## Results and exact remaining scope

1. `proof.md`, Theorem A: several active branch components with a common pure-power projection fibre are excluded, even with arbitrary inactive decorations, singular Y and higher residue degrees. The same theorem was independently developed and reviewed in the concurrent `../multi-active-saturation/` packet; see the overlap note below. This is one closure, not two.
2. `proof.md`, Theorem B: separately tube-align the local branch factors component by component, not whole multibranch local groups. Their subgroup H fixes at least 1+u sheets, for any number of active components, where u counts the actual index-one omissions. Generation or invariant fixed-core transport is still a missing producer. The precise extra-loop deficit is sum ind(t_l)>=q(H)-1>=1+u; this lower bound is sharp, not a contradiction by itself.
3. `collapsed-active-fibre.md`, Theorem C: the whole active support cannot have a projection fibre supported at a single TARGET point, even with several normalization preimages per component. Arbitrary inactive components and singular normalizers are allowed. This removes the unique-normalization-point restriction of the concurrent one-fibre-active-core theorem in the collapsed-target case.
4. The latter theorem excludes nonconstant polynomial twists for a sole ACTIVE curve, and simultaneous twists with a common root/value for several active curves, without assuming those curves are the complete nonproper divisor. It does not produce a twist representation for every residual curve.
5. `collapse-filter.md` and `collapse_filter.py`: translate that source obstruction to a cheap exact gcd test on a reduced monic equation of the COMPLETE active support. After depressing the equation in y, a nonconstant gcd of its remaining coefficients certifies a forbidden one-point fibre. The active-support source identification remains mandatory.

The no-singleton fibre lemma for the FULL finite normalization is an immediate consequence of the old whole-boundary budget, not claimed as a new foundational result. It is not a claim that the original nonproper F has two points, or even one point, over every target value.

No theorem here removes all R5, R6 or R7 cases. The general active curve may lack either sufficient collapsed-fibre shape, and separately aligned factors need not generate. No central-fibre triviality, deck invariance of X, or lower-complexity Keller counterexample is assumed.

## Concurrent work preserved and credited

Initial main: 35209b2a653f3104ceb2a7014502f043f010b46b.
Incoming 1fb50c187322b3f9089737f95f13e8af889b0da5 added the Luna-reviewed `../one-fibre-active-core/` theorem (one active component, one normalization point over the selected fibre). It was read before our first manuscript commit and is credited there.

Own manuscripts: 4dee09ab83c69376cc62a330f3876372f12950b6 (`proof.md`) and 8fdf9465085020a818f856eae535165a3713d936 (`collapsed-active-fibre.md`).

Incoming cd87f6e3a29734178e81cb48530c84d36ca57f5d added `../multi-active-saturation/` with its independent Luna review. Both proof and review were read. Its reducible active Euler budget and common-pure-power producer overlap our Theorem A and sections 1-4. Use that independently reviewed packet as the preferred evidence for the shared conclusion. It is not an independent review of our differently based Theorem B, the transport deficit, or the multibranch-target Theorem C. Those additional statements remain AUTHOR-PROOF. No concurrent file is modified and no duplicate success is counted.

## Executed checkers

    python3 check_fixed_core.py
    python3 collapse_filter.py --self-test

The first uses Python's standard library only; the second uses SymPy and rational arithmetic. Outputs are `check.log` (13,341 assertions) and `collapse_checks.log` (57,029 assertions), both reproduced byte-for-byte on replay. Total: 70,370 exact assertions. See the separate scope descriptions; no checker validates an algebraic source, a geometric connector system or an ambient isotopy.

Tested code Git blob hashes, verified against the uploaded blobs:

- check_fixed_core.py: e0097b5825c1f16adeac45fb3b55a5ca7147aa9b
- collapse_filter.py: 31f41c0142da84b7dd353b7b59e6ab19ba3ec09f
- check.log: a8f88ab66ee382233f208fc1734afc0a1286d0be
- collapse_checks.log: afd001231d9d5bb5030daeef7ebbde888c6c96ab

## Review and use

First review Theorem C's full-normalization local-length argument and the monic active-complement surjection, keeping the entire original missing boundary in the budget. Then review Theorem B's componentwise support alignment, including the fact that it does not preserve whole-local-group generation automatically. The algebraic gcd criterion has no extra topological premise beyond Theorem C, but its input must be the complete active support.

A useful next implementation step is to run the gcd prefilter on source-faithfully identified active equations before expensive permutation searches, while separately seeking geometric generation or fixed-core invariance for h=1 results that survive. This is a proposed use, not a claimed completed residual census. No historical novelty certification or new independent review occurred in this session.
