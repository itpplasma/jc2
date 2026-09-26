# Independent Luna review: row-8c pole-to-total-degree transfer

23 September 2026. **PASS WITH SCOPE** for the degree-transfer lemma, the
fixed-output degree-<32 consequence, and the stated twig consumers, conditional
on the explicitly assumed exact original-plane chart and the cited reviewed
twig data. No universal production of that chart is proved here; chart
universality and unrestricted JC2 remain open.

## Frozen input and decision

- Reviewed source: commit `a32dbf0f4cc9a7f5121f711a84bf6ce9b108c2d2`.
- `proof.md` SHA256: `8806409f09fc1a55cd8b477dcce102234d482a373b98f4cecf23050182bd37e6`.
- That commit adds only `proof.md` in this packet. The exact-rational kernel
  oracle described in §4 is not committed at this source revision, so I did
  not treat it as evidence or reproduce its claimed 40-case run. The proof
  below is algebraic and does not depend on that oracle.
- First bad bridge: none within the stated chart/twig scope.

The carrier is the whole original source ring `S=C[f,u]`, with a noninvertible
Keller pair in it. The compactification valuation is used to estimate ordinary
degree in these same global coordinates. The proof does not apply H16 to a
Laurent, cyclic, punctured, or marked chart ring. Nor does it assert that every
abstract residual row-8c source admits these `f,u` coordinates and this twig.

## Degree transfer

Write the corrected E1 coordinate as

```text
lambda = f^3 u + f^-2 beta(f),   deg beta <= 4,
u = f^-3 lambda - f^-5 beta(f).
```

For `S0 in C[f,u]`, set `r=deg_u S0` and expand
`S0(f,f^-3 lambda-f^-5 beta)=sum_{j=0}^r b_j(f)lambda^j` in
`C[f,f^-1,lambda]`. In the generic E1 chart `f=z^-1`, the coefficient
`b_j(f)lambda^j` is precisely the coefficient of `lambda^j`; since lambda is
transcendental in the residue field, absence of any z-power below `-a` forces
every exponent of f in every `b_j` to be at most `a`. This argument does not
assume the false raw ray `v_E1(u)=3`; beta's lower terms are retained.

Substitution back gives

```text
S0(f,u)=sum_j b_j(f)(f^3u+f^-2 beta(f))^j.
```

For a Laurent monomial `f^i u^k`, use weight `i+k`. Every monomial in `b_j`
has weight at most `a`; `f^3u` has weight 4; and each monomial of
`f^-2 beta(f)` has weight at most 2. Thus every term on the right has weight
at most `a+4j <= a+4r`. Cancellation can remove terms but cannot introduce a
larger-weight term. Because the left side lies in `C[f,u]`, its Laurent
monomial weights are its ordinary total degrees, proving
`deg S0 <= a+4 deg_u S0`. This remains valid for beta zero and degree <5
after the stated lawful normalization. The degree is measured after that
polynomial change of coordinates, as the source correctly specifies.

## Fixed-output degree threshold

The cited lower bound is correctly stated in a form usable here. Heitmann's
Theorem 2.23 / abstract says that for `F,G in C[x,y]` with unit Jacobian and
`C[F,G] != C[x,y]`, `gcd(deg F,deg G)>=16`; the repository's
`research/r18-literature-constraints/02-heitmann-corner-and-kaliman.md`
records its primary-text check and the 1993 corrigendum's limitation to
Theorem 2.5. Independently, Guccione--Guccione--Valqui,
arXiv:1401.1784v3, §6, Corollary 6.6 (printed p. 34), defines `B` as the
minimum of these gcds over counterexamples (infinity if JC holds) and proves
`B>=16`. Thus every counterexample pair has gcd at least 16; this is not a
minimal-counterexample-only hypothesis. The primary PDF's abstract (§6
introduction) and Corollary 6.6 support the exact statement. Neither theorem
concerns the marked chart: H16 is applied only after `F,G` are viewed as
ordinary polynomials in the assumed global coordinates `f,u`.

Here is the fixed-output descent with no bound on the mate degree. Let
`m=deg F<32`. A Keller output cannot be constant. If `m<16`, H16 is
impossible. If `16<=m<32`, every proper divisor of `m` is at most
`floor(m/2)<=15`, so H16 forces `gcd(m,n)=m` and hence `m|n`, where
`n=deg G`. For homogeneous top parts `H=F_m`, `K=G_n`, the top degree of
`J(F,G)` is positive, so `J(H,K)=0`. Euler's identities, together with
`dH wedge dK=0`, give `nK dH=mH dK`; consequently `K^m/H^n` is constant.
Writing `n=km`, it follows that `K=cH^k` for some `c in C*`. The target
shear `(F,G)->(F,G-cF^k)` is a polynomial automorphism of the target, keeps
the Jacobian constant and `C[F,G]` unchanged, and strictly lowers the second
degree. If the pair remained a counterexample, H16 would again force its
second degree to be a positive multiple of the same fixed `m`. Strict descent
among positive multiples of `m` is impossible. Therefore such a pair is
invertible. This proves precisely the one-output bound; no degree bound on
`G` has entered.

With E1 pole order `a=2`, `deg_u P<=7` gives `deg P<=30<32`, so a hypothetical
noninvertible chart pair must have `deg_u P>=8`. For the stated twig,

```text
p2 = 2 + m0 + z1 = deg_u P,
pN = 6 + 7m0 + 7z1 + 4z2 + z3
    = 7 deg_u P - 8 + 4z2 + z3.
```

All corner and M terms used here are nonnegative by the reviewed actual
intersection contract. Hence `deg_u P <= floor((pN+8)/7)`. At `pN<=47`,
this is at most 7 and the preceding degree threshold excludes the pair.
At `pN=38`, it is at most 6 and `deg P<=26`. The four listed `z` triples
with `m0=0` each give `pN=38` under the displayed formula. The argument does
not require `m0=0` for the bound. For Q, the same calculation from E1 order 3
gives `qN=7 deg_u Q-12+4z2'+z3'`, hence the claimed `qN<=43` exclusion.
The cutoffs are correct; at `pN=48` the degree bound permits 34 and gives no
such conclusion.

## Scope and limits

The claimed applicability is correctly restricted to an exact original-plane
chart `C[f,u]` with the stated corrected E1 parameter and the reviewed NQ/bb2
twig and valuation identities. The lawful beta normalization consists of
polynomial changes in this same source; ordinary degrees are then taken in the
normalized global coordinates. No inference promotes this chart to every
marked chart or every residual row-8c source. In particular the review
supports the conditional chart-scoped removal of `pN<=47` (including the
`pN=38` family), not chart universality, row 8c as a whole, or JC2.

The three-dimensional control is not contradicted: both the transfer and the
decisive inversion threshold are explicitly two-variable statements on an
original plane polynomial ring; the control has neither this carrier nor a
plane Keller pair to which H16 could be applied. No computation is load-bearing.
