# R9-02 H9 terminal contact passport

Status: **PROVED HERE under the exact terminal contact ODE hypotheses; this is a reduction, not yet the global H9 exclusion.**

Base H9 worker input: the terminal positive-contact reduction supplies coprime integers `1 < m < n`, an integer `E >= 1`, nonzero constants `C,Lambda in C*`, and polynomials `h,k in C[z]` with

- `deg h = m E`,
- `deg k = n E`,
- `n h' k - m h k' = C`,
- `B := k^m - Lambda h^n` of degree `I := (mn-m-n)E + 1`.

The last degree is the positive-defect/whole-upper-face cancellation datum. No assertion below promotes an unregistered R8 note: the theorem is proved directly from these displayed hypotheses.

## Theorem: exact terminal passport

Put `N := mnE`, `I := (mn-m-n)E + 1`, `r := N-I = (m+n)E - 1`, and

`f(z) := k(z)^m / (Lambda h(z)^n)`.

Then:

1. `gcd(h,k)=1`.
2. Every zero of `h` and every zero of `k` is simple.
3. `B` is squarefree and `gcd(B,hk)=1`.
4. `f : P^1 -> P^1` has degree `N` and the complete ramification passport
   - over `0`: `m^(nE)`;
   - over `infinity`: `n^(mE)`;
   - over `1`: `r, 1^I`.
   In particular the only branch values are `0,1,infinity`.
5. The Riemann-Hurwitz budget is saturated exactly:
   `nE(m-1) + mE(n-1) + (r-1) = 2N-2`.

Thus every terminal positive-contact state satisfying the exact source ODE and whole-face cancellation is a genus-zero three-value cover of this rigid passport. Repeated-root terminal strata are impossible.

## Proof

### Coprimality and squarefreeness of h,k

If `alpha` were a common zero of `h` and `k`, then evaluating `n h' k - m h k' = C` at `alpha` would give `0=C`, impossible. Hence `gcd(h,k)=1`.

If `alpha` were a multiple zero of `h`, then `h(alpha)=h'(alpha)=0`, again making the left-hand side vanish. Hence all roots of `h` are simple. The same argument with a multiple zero of `k` gives `k(alpha)=k'(alpha)=0` and is equally impossible. Since the stated degrees are `mE,nE`, there are exactly `mE` roots of `h` and `nE` roots of `k` on the affine line.

### Differential identity for the contact quotient

Away from the zero/pole set,

`f'/f = m k'/k - n h'/h = -C/(hk)`.

Since `C != 0`, this has no finite zero at any point with `hk != 0`. Consequently there is no finite ramification away from the zero and pole fibres.

### The 0 and infinity fibres

At each simple root of `k`, `f` has a zero of order exactly `m`; because `h` and `k` are coprime there is no cancellation. Thus the fibre over `0` is `m^(nE)`.

At each simple root of `h`, `f` has a pole of order exactly `n`. Thus the fibre over `infinity` is `n^(mE)`.

Both numerator and denominator have degree `N=mnE`, so the rational-map degree is `N`.

### The 1 fibre and the defect

We have `f-1 = B/(Lambda h^n)`.

At a finite root `beta` of `B`, neither `h(beta)` nor `k(beta)` can vanish: if `h(beta)=0`, then `B(beta)=k(beta)^m != 0`, and similarly if `k(beta)=0`. Therefore `h(beta)k(beta) != 0`, and the differential identity gives `f'(beta) != 0`. Hence every finite root of `B` is simple. Since `deg B=I`, the finite part of the fibre over `1` consists of exactly `I` unramified points.

At `z=infinity`, write `w=1/z`. The denominator `Lambda h^n` has degree `N` while `B` has degree `I`, so

`f-1 = w^(N-I) u(w)`

with `u(0) != 0`. Hence infinity lies over `1` with ramification index exactly `r=N-I=(m+n)E-1`.

This proves the claimed fibre `r,1^I` and also proves `B` squarefree and coprime to `hk`.

### Completeness of the ramification list

The total ramification contribution is

`nE(m-1) + mE(n-1) + (r-1)`

`= (mnE-nE) + (mnE-mE) + ((m+n)E-2)`

`= 2mnE-2 = 2N-2`.

This is the full Riemann-Hurwitz budget for a degree-`N` map `P^1 -> P^1`; hence no further ramification exists. This also agrees with `f'/f=-C/(hk)` away from the zero and pole fibres.

## Consequences for H9

Every actual surviving state must realize the passport

`(m^(nE), n^(mE), ((m+n)E-1,1^((mn-m-n)E+1)))`

and must simultaneously come from the globally marked H6 descent/source system. Every terminal catalogue entry with a repeated root is excluded outright. Deck/primitive-index claims can now be checked against an exact cover rather than a loose local contact germ.

This theorem does **not** by itself prove that the cover descends from the allowed H6 marked polynomial support, and it does not replace the full Keller source rows. The already-committed descended hostile control shows why that extra step is necessary.

## FALSIFIER / boundary of the lemma

A counterexample must violate at least one displayed terminal hypothesis above. This packet does not infer the degree of `B`; it consumes the exact whole-face degree cancellation. Nor does it infer the source ODE from a local germ; it consumes the full terminal source-contact reduction.

## NEXT ACTION

**PIVOT TO FALLBACK C, while retaining fallback B.** Intersect this exact passport with the reviewed primitive-index/deck/contact catalogue of the actual H6 continuation. Derive every congruence forced by deck semi-invariance directly from the literal action. If a primitive/deck sector survives, impose the complete Jacobian/source rows on that surviving cover rather than attempting another support-only exclusion.
