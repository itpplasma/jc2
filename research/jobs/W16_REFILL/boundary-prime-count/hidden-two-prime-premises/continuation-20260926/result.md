# Conditional branch split and actual-image bookkeeping

26 September 2026. Scope continuation for `W16_SCOPE_ASSEMBLY`. The two-prime
coefficient task is a conditional exclusion task under `Source AND r>=2`; it
does not need a theorem that sources satisfy `r>=2`, or an abstract tuple
realization. The singleton branch remains a separate obligation.

## Branch logic

Let `Source(P,Q)` include one unchanged polynomial pair in `C[x,y]`, its
literal target ring and actual finite normalization, all actual missing
primes, and `J(P,Q)=kappa in C*`. Let `B` mean `r>=2`, and let `C(P,Q)` be
the simultaneous same-source chart system supplied by the reviewed actual
per-prime and common-frame adapters. Their relevant implication is

```text
Source(P,Q) AND B  ==>  C(P,Q).
```

An inconsistency proof for `C(P,Q)` would establish the conditional
multi-prime exclusion `Source ==> not B`. It needs neither `Source ==> B`
nor a source realization of a free-standing tuple. A compatible algebraic
array would not conversely produce a Keller source. For universal assembly,
nonempty boundary splits as `r=1 OR r>=2`; the singleton case still needs its
own source-valid exclusion.

## Actual-prime and image accounting

On the `r>=2` branch, retain all distinct actual primes `M_i`, their own
`q_i,e_i,n_i,beta_i`, and the same complete `P,Q` coefficient arrays in the
reviewed common source frame. For `m=lcm_i(q_i)`, `z^m=x`, and
`w_i=z^(m/q_i)`, a q_i>1 chart remains in an auxiliary cover over
`L=Frac(C[x,y])`; no source/cover field identification is licensed. Keep all
membership endpoints, polynomial termination, and exact nonzero source J.
The conditional beta-bearing next-row result is recorded at
`research/jobs/W16/uniform-chart-exact-j/two-prime-coefficient-coupling/continuation-20260926/result.md`.

Distinct actual primes need not have distinct target image curves. For a fixed
target curve `Gamma`, define `I_Gamma={i: M_i maps to Gamma}` and aggregate
every missing term in its finite-DVR degree formula:

```text
mu = sum_(i in I_Gamma) e_i*f_i + sum_(C retained over Gamma) f_C.
```

The reviewed retained-curve argument supplies at least one retained prime
over each target curve. Thus this fibre has a retained contribution, and the
missing contribution is at most `mu-1`. This is a fibrewise statement; when
images coincide their missing terms belong in the same sum, rather than being
counted as separate target fibres. It does not prove `r>=2`.

The reviewed q=2,e=1 adapter remains valid only when that chart is actually
admitted at an actual prime: it forces a distinct ramified missing prime in
the actual normalization. It does not establish admission. Singleton
constraints must use `Aut_K(L)` where that is the relevant group, not an
auxiliary Kummer group.

## Disposition

The controller correction releases only the prime-count prerequisite for
working on the conditional multi-prime branch. The beta-bearing coupling
has an exact same-array formulation but no proved inconsistency beyond the
known bounds; the conditional exclusion remains open. Universal chart
admission, the actual singleton profiles, and W16 remain open. No shared
state or scheduling record is changed here.

**Falsifier:** an adapter step for the conditional chart system that requires
more than `Source AND r>=2`, or a target-fibre degree calculation that fails
to aggregate all missing primes over the same `Gamma`.
