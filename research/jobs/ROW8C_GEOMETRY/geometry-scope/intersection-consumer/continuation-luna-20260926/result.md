# Divisor/module continuation

**Scoped no-go for the natural divisor/module route.** On the same actual factor block, the principal-ideal identity is exactly the previously derived full divisor identity. Its degree and normalization-module length consequences are tautological and do not bound the unmarked terms by `N,W0,W1`. The elementary polynomial Bezout route introduces `deg(P)` and leaves every source-infinity intersection in the count, so it also does not supply the missing estimate.

## Fixed source and complete factor

Keep the original polynomial Keller pair `(P,Q)`, `J_{x,y}(P,Q)=1`, the same target component `H=Q^2-P(P+1)^2`, and its full factorization. For the chosen actual irreducible factor `f | H`, keep the entire complementary cofactor `K=H/f`; do not replace it by a selected local factor. On `f=0`,

\[
 KJ_{x,y}(f,P)=-2Q.
\]

This identity holds in the coordinate domain `R=C[x,y]/(f)` and hence in its normalization. It includes all finite points and every place over the projective source line at infinity. It does not identify this factor with a missing or retained prime of the complete finite normalizer; those primes and their complete ledgers remain separate.

## What the natural module route yields

In `R`, the identity gives `(K)(J(f,P))=(Q)` as principal ideals. Since `R` is a domain and `Q` is not identically zero on this factor, normalization gives at every place `b`

\[
\operatorname{ord}_bK+\operatorname{ord}_bJ(f,P)=\operatorname{ord}_bQ.
\]

Summing over the complete smooth projective normalization gives `0+0=0`: each side is a principal divisor of degree zero. Restricting to affine points gives only the complementary sum of all poles at infinity. The same obstruction appears in any length calculation on the normalization: local valuation lengths add according to the displayed equality. Returning from the normalization to the possibly singular factor ring introduces conductor/Tor corrections; the exact principal-divisor equality supplies no bound or sign for them. Thus the module formulation repackages the same identity; it does not eliminate unmarked finite zeros, any infinity place, or a conductor correction.

At the seven forced germs, the prior result already supplies the exact orders from both complete P,Q arrays and the two paired rows

\[
E_0=2N+v_0-12W_0-11W_1\ge0,\qquad
E_1=2N+v_1-11W_0-12W_1\ge0.
\]
The local order of `J(f,P)` is `2 ord_b(t)+ord_b(Q)` in the normalized chart, independent of the signed `v_i`; the `K` and `f` orders cancel in the exact-J identity. Neither the principal-ideal equality nor its degree-zero sum adds an equation for `E_0`, `E_1`, `v_0`, or `v_1`. Dropping any unmarked finite term, infinity branch, or conductor term would therefore be an unsupported truncation.

## Why polynomial Bezout does not close the gap

Because `Q` is nonzero on `f=0`, the identity rules out `f | J(f,P)`. Ordinary Bezout can consequently bound the projective intersection of `f=0` and `J(f,P)=0` by

\[
N\,\deg J(f,P)\le N(N+\deg P-2),
\]

when the Jacobian polynomial is nonconstant (with the evident lower-degree adjustment otherwise). This is a legitimate same-source bound, but it introduces `deg(P)`, which the marked arrays and `N,W0,W1` do not bound. Its projective count includes all infinity intersections and does not give their signs or a separate bound on the residual divisor after the seven marks. The complete exact-J factorization gives no degree ceiling for `H` or `P` here. Any proposed scalar-only estimate from polynomiality and the seven germs also remains subject to the known degree-46 control; that control is not itself a Keller pair and does not falsify a stronger estimate using additional exact-J source information.

## Nearest falsifier and scope

The nearest falsifier of this no-go is a source-valid estimate for the divisor of `J(f,P)` on this same normalized factor that controls, together, every unmarked finite contribution, every projective-infinity place, and any conductor correction, using only `N,W0,W1` and the actual exact-Keller hypotheses. After substitution of both paired rows it must force a negative `E_i` or incompatible signed valuations. A Bezout estimate retaining an uncontrolled `deg(P)`, or one counting only the marked germs, does not meet that test.

This continuation establishes no new obstruction. It keeps the actual full factor/cofactor and all infinity places intact, leaves the complete retained/missing/exceptional normalizer ledger untouched, and supplies no `m=7` adapter or transfer to the d=0 complement, historical gate, or unrestricted JC2. Any stronger source-global divisor claim needs fresh independent Luna review before controller promotion.
