# Multiple missing primes over one image component

**Disposition: conditional structural narrowing; no source realization.**
Let `D` be one target image curve on an actual finite normalizer, and let
`Z_i` range over its missing normal primes, with divisorial indices `e_i`
and residue degrees `f_i`. At a generic point of `D`, each `Z_i` contributes
`f_i` cycles of length `e_i` to the actual monodromy. Thus

```text
c(D) = sum_{i:e_i>1} f_i
cycle type = product_i (e_i repeated f_i times),
```

with every retained prime and every index-one missing prime contributing
fixed sheets. The fixed sheets remain in the full degree formula; they are
not silently deleted. Across all image curves, the whole-boundary budget
also charges every missing prime additively:

```text
mu = 1 + sum_all_missing_i e_i f_i + sum_i sum_{t in Z_i} b_i(t).
```

For the index-three subset over this same `D`, the independently reviewed
transfer in `e3-f2-source` (conditional on C3 and its stated inputs) gives
the shared-image cost
`sum_{i:e_i=3}(3*f_i+sum_t b_i(t)) =
d3(D)*(2*m0+sum_{q!=q0} beta(q)) >= 4*d3(D)`, where
`d3(D)=sum_{i:e_i=3} f_i`. All these components share the intrinsic critical
value `q0`; their corrections cannot be reassigned independently. Components
of other indices remain separate summands. C3 therefore caps each `e=3`
residue degree at two and charges repeated `e=3` primes in the aggregate;
it does not prove one prime per image curve.

This split matters for the R7 one-cycle source predicate: an `e=3,f=2`
prime already gives `c(D)=2`, and adding any other ramified prime increases
`c(D)` further. It also fails the one-missing-prime SP1/SP3 entrance. These
are scope mismatches, not exclusions of a general multiple-prime source.
The reviewed degree-eleven R4 carrier with `(3,2)` and `(2,1)` has its two
primes over different curves `D,D'`; it is only a hostile control for
whole-carrier bookkeeping, not an example of two primes over one `D`.

**Next source test:** record every prime over one actual `D`, including
retained fixed sheets, all finite and infinity marks, and its based meridian
in the same action. Then test a consumer that explicitly admits this
multi-prime cycle type. No such complete R4 adapter is established here.
`COVERING_R4_RESIDUAL` remains open; this packet has no fresh independent
review of the combined deductions.
