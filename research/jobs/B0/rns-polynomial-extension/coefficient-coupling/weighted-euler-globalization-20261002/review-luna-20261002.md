# Independent Luna proof review

VERDICT: REPAIR

REVIEWED SCOPE: The candidate `result.md` at base
`70ba71815804c3649a44be6be37e56e8fcd9eea0`, frozen patch SHA256
`a8f3fff00678ef440e8cb72d26c2b6a6f7b49a26494943df03ce78ef04b21f34`,
result SHA256
`d1ca0d48bcdecb6a32aa738e7e8c6227237b3378c98768f38e0dc228c57adbed`,
and verifier SHA256
`5a677ba732100b7820d7a37beaf5833a7e68decafade7a66f9fe8dd4426dfd03`.
The matching `review-input-freeze.json` is SHA256
`fc2851f95fc88ac76f85dcd1ffc5730a9d57bd0fb322a18498aa4372f21547d4`.

FIRST BAD BRIDGE: The source cusp's normalization is inferred from adjoining
the integral element `z` and showing finiteness, but the text does not establish
that the pullback is reduced and irreducible or that adjoining `z` is
birational. Finiteness alone does not identify a normalization. This is a
repairable proof omission; the claimed normalization and ramification values
are correct.

EVIDENCE:

1. The actual-source conditional consumer is sound. In the completed local
ring at a retained point, the derivation is diagonal on monomials with weights
`ri+sj`; every generalized eigenvector is an eigenvector, and weight zero
contains only constants. Local finiteness gives a finite eigenvector
decomposition for each polynomial. Positive-weight eigenvectors vanish at
every zero of `E`, so `x` and `y` take one common value across the selected
finite-etale fiber. Hence that fiber has at most one point and `mu=1`; the
stated terminal inverse theorem then applies, conditional on local finiteness.
The argument does not derive local finiteness from the Keller hypotheses.

2. For the Laurent control, direct differentiation gives `J(P,Q)=1` and the
displayed polynomial `E`, with `EP=rP`, `EQ=sQ`, and divergence `r+s`. The
map is finite etale over `P!=1`; its zero fiber has the `n` retained points
`x^n=-1, y=0`. The displayed whole-plane origin is an additional zero with
eigenvalues `-r/n` and `r+s+r/n`, so the positive-node premise is only true
on the Laurent source. The omitted source condition is exactly the pole of
`P=1+x^-n` along `x=0`; polynomiality of `Q,E,H,PQ` does not restore it.

3. Here is the exact normalization repair. Put `t=1/x`,
`P=1+t^n`, and `q=Q/beta=-y/(n t^(n+1))`. Up to the `r`th power change
`Y=y/t^(n+1)`, the pullback equation over `C(t)` is
`Y^r=c(1+t^n)^s` for `c=(-n)^r beta^r != 0`. At any root `a` of
`1+t^n`, the base valuation has `v_a(1+t^n)=1`. In a root field extension,
`r w(Y)=s w(1+t^n)`; since `gcd(r,s)=1`, its ramification index is divisible
by `r`. The equation has degree `r`, so its polynomial is irreducible over
`C(t)`. Thus the Laurent pullback is reduced and irreducible.

   Choose integers `A,B` with `Ar+Bs=1`. In its fraction field,
   `z=P^A q^B` satisfies `z^r=P` and `z^s=q`; negative exponents are allowed
   in this field. Also `z^r-(1+t^n)` is irreducible over `C(t)` by the simple
   root valuation, so both curve function fields have degree `r` over
   `C(t)` and are equal. Adjoining `z` is therefore finite and birational,
   and gives `C[t,t^-1,z]/(z^r-1-t^n)`. This curve is smooth and hence normal,
   so it is the normalization of the actual Laurent cusp. Its affine
   completion across `t=0` is `C[t,z]/(z^r-1-t^n)`.

4. The finite omitted marks of that affine completion are exactly
   `t=0, z^r=1`: there are `r` of them. At each such point,
   `z-z0=(z0/r)t^n+O(t^(2n))`, so `t` is a local parameter and the map to
   the target cusp normalization has ramification index `n`. Every finite
   point with `t!=0` belongs to the Laurent cusp; in particular the `n`
   points above `z=0` have `t^n=-1` and are retained. The other projective
   completion points lie over `z=infinity`. Thus the complete finite missing
   ramification sum is exactly `r(n-1)`.

5. In the `(t,v)` chart, `v=x^(n+1)y`, the time-parametrized field is
   `E=(r/n)(t^(1-n)+t) d/dt+s v d/dv`, while its saturation by
   `t^(n-1)` is regular and transverse at `t=0`. The logarithmic form has
   coefficient `-s n t^(n-1)/(1+t^n)` there, so it is regular with zero
   residue. These statements concern the foliation or form and do not erase
   the time-field pole or the positive missing ramification.

6. The positive-node control is correct. Writing `u=xy` identifies the
   rational function field with `C(u)(x)` and the derivation as
   `2u d/du + x(1+u)d/dx`. A rational invariant has a Laurent expansion
   `sum_{m>=M} a_m(u)x^m`, allowing negative exponents with finite lower
   bound. Each coefficient satisfies
   `2u a_m' + m(1+u)a_m=0`. For `m!=0`, a nonzero rational coefficient would
   have logarithmic derivative `-m/2-m/(2u)`, which tends to `-m/2` at
   infinity, whereas the logarithmic derivative of a rational function is
   `O(1/u)`. Thus all such coefficients vanish; `a_0` is constant, and
   injectivity of the Laurent expansion proves there is no nonconstant
   rational first integral. The flow formulas are entire in complex time,
   and the iterates have unbounded degree. This example drops rational
   integrability and the full-J eigenpolynomial pair, as stated.

7. `verify.py` passes 85 exact bounded checks. Its four parameter samples
   corroborate the formulas but do not prove the unrestricted family; the
   uniform argument is the valuation and local-parameter proof above.

REPLACEMENT ARGUMENT: The finite-birational-normalization argument in item 3
repairs the only gap without strengthening the hypotheses.

CONDITIONAL SUFFIX THAT SURVIVES: The local-finiteness inverse consumer, the
uniform Laurent source formulas, all `r` finite missing marks and their
ramification sum, and the positive-node analytic-complete control survive.
The missing actual-Keller global implication remains open.

UNNECESSARY DEPENDENCIES: The bounded verifier is corroborative only; no
finite sample is needed for the uniform proof. No literal RNS realization or
polynomial Keller counterexample is established.

NON-CLAIMS: The packet does not prove that an actual Keller source has locally
finite weighted Euler field, globally controls every missing boundary prime,
or satisfies JC2. The node example does not refute a theorem retaining
rational integrability and the actual eigenpolynomial pair.

REOPENING CONDITION: Prove local finiteness for the weighted Euler field of
every actual Keller source, or prove a direct global boundary-control theorem
under the full source hypotheses and all missing-prime markings.
