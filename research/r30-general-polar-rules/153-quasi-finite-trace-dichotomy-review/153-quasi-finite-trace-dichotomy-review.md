# Luna Max review 153: quasi-finite trace dichotomy

19 September 2026. **PASS WITH SCOPE.** Independent review of the repaired
M1 note on `main@e99ac9cb`.

## Frozen input and repair

The original author note was reviewed first at SHA
`bf1b5d6687bbaac5d2b512765e89fcffa394a2828ea4bf92eab2ae90dc9f0d8d`.
The review found one proof omission in the retained-branch DVR adapter and
one scope issue at `N=1`. Luna then applied only those repairs to the author
note. The repaired note has SHA

```text
87a482a5e61d2bed4ae09610240ddb0e79578c1813234b5c43e788c832a6e23e
```

The theorem is now explicitly stated for `N>=2`; the empty trace range at
`N=1` is excluded and requires a separate birational argument.

## Reviewed argument

For a component `D` of `h(P,Q)=0`, quasi-finiteness makes `F(D)` dense in
`V(h)`, so the source DVR `B_D` dominates `R=A_(h)`. With

```text
q0 = S' intersect m_{B_D},
```

the inclusion `S'_{q0} subset B_D` is between DVR valuation rings of the same
field `L`. They are equal: a proper DVR overring would contain an element of
negative valuation, invert a uniformizer, and become the field. Thus `x,y`
are integral at a retained prime, supplying the retained branch used by the
valuation dichotomy.

At completed `h`-adic valuation, the conjugates of a coordinate are grouped
by primes with exactly `e_q f_q` embedding slots, including repeated or
nonprimitive roots. If some slots have negative valuation and a retained slot
has nonnegative valuation, the product of all negative slots is the unique
lowest term in the relevant elementary symmetric coefficient. Newton
identities therefore force a pole in one of the first `m<=N-1` power traces.
The same applies to the other coordinate.

If no branch is missing over any target height-one prime, all characteristic
coefficients lie in every `A_(h)`. Normality of
`A=C[P,Q] ~= C[U,V]` gives

```text
A = intersection_{height(h)=1} A_(h),
```

so `x,y` are integral over `A` and `B=A[x,y]` is finite. This is the
codimension-two step; no separate closed-point argument is being assumed.

## Exact controls and scope

The existing `F_m` trace controls pass with
`PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW`; the sharp cutoff controls pass for
`N=2,...,8`. The localized Jacobian-one control has the stated exact
quadratic relation and unit pullback at the exceptional target value.

The supporting replay wrapper
`check_quasi_finite_trace_dichotomy.py` returns
`PASS_EXACT_M1_SUPPORTING_CONTROLS_WITH_SCOPE` and records the repaired note
hash. It is intentionally a control replay, not a verifier of the valuation
proof itself.

The surviving conditional implication is:

```text
missing branch over h
  -> a pole in some Tr(x^j) or Tr(y^j), 1 <= j < N, for N >= 2.
```

For a Keller pair, the absence of missing branches would imply finiteness and
then degree one. The Keller-specific premise that all lower coordinate traces
are regular is still OPEN. The controls are non-Keller or localized controls;
they neither refute JC2 nor prove that premise.

No further repair is required. Promote the repaired M1 result as
`INDEPENDENT-PASS` at this scope, not as a JC2 theorem.
