# Erratum to the reviewed v3 content-fibre candidate

The v3 result and its frozen inputs are retained verbatim in `superseded-v3-frozen/`, with the independent review under `review-independent-luna-final-20260926/`. The review identified a fatal variable-direction error in the proposed valuation contradiction: the canonical identity is `W=t^w G(s,z)` with `z=1/t`, and `G` is a polynomial in `z`. Therefore specializing does not make `t^w G(s,1/t)` divisible by `t^w` as a polynomial in `t`.

The valid specialized rows are `G(a,z)=z^(w-h)(c+ez)^h` when `P(a,t)=0`, and `G(a,z)=-lambda*z^(w-k)(c+ez)^k` when `Q(a,t)=0`. They are compatible with polynomiality for `w>h,k` and do not exclude either fibre. The current `result.md` withdraws the v3 full-fibre exclusion and records the exact remaining block. No promotion or queue/graph update follows from v3.
