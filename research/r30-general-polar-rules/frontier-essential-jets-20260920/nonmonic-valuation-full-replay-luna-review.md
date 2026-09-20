# Independent Luna review — all-h nonmonic valuation replay

Frozen input: `origin/main@f20bcf93e018d3bee74d3992ff4a1bf23d25e040`.
Reviewed note SHA-256:
`e2f6fe1283ccd063e293c398d35ecf9419ee368eae206b234852d96ddc90554`.

## Verdict

**PASS WITH SCOPE.**

Theorem 1 is correct: the two defining relations have coprime leading
monomials `y^2` and `xH`, so they form a Groebner basis. The standard
monomials are exactly `x^i y^j H^ell K^h` with `j in {0,1}` and `i*ell=0`.
For fixed valuation and K-exponent, parity fixes `j`, then `ell-i`, and the
standard-monomial condition fixes `i,ell`. Distinct K-exponents have leading
coefficients `(2w)^h`, so no cancellation occurs. The expansions were
reproduced independently.

Theorem 2 covers every nonnegative normal monomial by the six displayed
generators; direct bounded enumeration found no missing case. Theorem 3 is
also correct for every `h=e-3>=1`: even `h` distributes x-powers among
`x^a K`, odd `h` uses `x^h K^2`, and the `yK` factor has the stated bound.
Independent enumeration through `h=12` found no counterexample.

The exact replay checker reports `PASS_EXACT_NONMONIC_GENERATOR_REPLAY` for
3,226 bounded factorizations and the residue/degree-one generators for
`1<=h<=9`.

## Boundary

These theorems establish only the exact valuation algebra and its generators.
The first unsupported bridge remains:

```text
valuation class / finite generation
    -> exclusion of every actual Keller pair or every positive-essential class
```

The replay does not prove source-to-chart coverage, retained-prime ideal
membership, or the implication `J(P,Q)=1 => P|E and Q|E are constant`.
