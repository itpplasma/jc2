# Exact admission filters for archived Poisson families

Status: scoped family map, not a new exclusion theorem. Base commit:
`8d79d4c75b1371c08145689836c485408e20c8ab`. Archive pin:
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.

## Common ring and literal-membership test

The audited ring is `B_n=C[q,w,r]/(q^n r-T)`, `T=w(w-1)`, `n>=2`, with
weights `1,0,-n` and bracket `{q,w}=q^n`, `{q,r}=2w-1`,
`{w,r}=nrq^(n-1)`. In its faithful `q`-localization, a Laurent term
`q^k A(w)` belongs to `B_n` exactly when

```text
T^max(0,ceil(-k/n)) divides A(w).
```

This is the first finite test for any proposed family: reduce to the unique
Laurent coefficients and check divisibility at both `w=0` and `w=1`, with
multiplicity. For a single negative term `q^-a H`, equivalently set
`m=ceil(a/n)` and require `T^m | H`; its literal representative is
`q^(nm-a) r^m (H/T^m)`. The notation `q^-a H` alone is not evidence of
membership.

## Excluded-family decision tree

1. **Exactly one negative and one positive layer.** After a scalar shift,
   test whether `F=gamma+q^-a H+q^b K`, with `a,b>=1`, nonzero `H,K`, and
   `T^ceil(a/n)|H`. If yes, the exact root test is: factor `HK`, retaining
   common and repeated roots; let `z_i` be its distinct roots with
   multiplicities `h_i,k_i` in `H,K`. Form

   ```text
   Lambda(w)=sum_i (b*h_i+a*k_i) product_(j!=i)(w-z_j).
   ```

   Each coefficient is a positive integer, so `deg Lambda=s-1>=1` and
   `gcd(Lambda,HK)=1`. Choose any exact root `z` of `Lambda` and solve
   `q^(a+b)=aH(z)/(bK(z))`. The right side is nonzero. Then
   `(q,z,T(z)/q^n)` is an actual critical point of `F`. The critical scheme
   on `qHK!=0` has length `(a+b)(s-1)`. This excludes `{F,G}=kappa!=0`
   for every `G in B_n`, and, through the named polynomial decoder, excludes
   every polynomial mate of the decoded plane polynomial, including mates
   not descending from `B_n`. It does not exclude rational mates.

2. **Balanced three layers.** Test exact shape
   `F=q^-a H+C(w)+q^b K`, with the same `n,a,b,H` membership conditions,
   nonzero `H,K`, and arbitrary `C`. The independently reviewed result
   excludes every polynomial Poisson mate in `B_n`. Its finite quick branches
   are: if `b=1`, top-weight subtraction `G <- G-lambda F^d` strictly lowers
   mate maximum weight, an impossible integer descent; if `b>=2`, inspect
   both boundary origins `(0,0,0)` and `(0,1,0)`. Unless `a=n`, both are
   critical. For `a=n`, inspect the `r`-linear coefficient
   `(H/T)(e)` at `e=0,1`; a zero gives a critical origin. If both are
   nonzero, `H` has simple roots at 0 and 1 and the reviewed negative-end
   descent applies. This theorem does not itself exclude non-descending
   native polynomial mates, rational mates, or other layer orientations.

3. **Rational-time / bottom-profile filter.** For any finite Laurent source
   `F=sum_(i=-a)^b q^i f_i(w)` in `B_n`, `a>=1`, `H=f_-a != 0`, test exact
   solvability of

   ```text
   a H A' - (n-1) H' A = a H,     A in C[w].
   ```

   This is a finite linear coefficient system: first require
   `d=deg(A)=(n-1)deg(H)/a` to be a nonnegative integer, then solve for
   coefficients of `A` through degree `d`; verify the full polynomial
   identity. Failure excludes even a rational mate, regardless of all
   intervening and positive layers. Success is only a necessary-condition
   pass, not admission. Additional exact checks include at every root of `H`
   of multiplicity `m`: `a!=(n-1)m`, `A` has a simple zero, and
   `A'(alpha)=a/(a-(n-1)m)`; every zero away from `H` is simple with
   derivative 1. A useful sufficient exclusion control is
   `H^(n-1)` being an `a`th power, since the two distinct roots 0,1 of `T|H`
   force an impossible rational primitive of a function with at least two
   distinct poles.

## Cross-row, decoder, and orbit controls

These are filters, not substitutes for each other. The two-layer critical
test gives a pointwise obstruction, while balanced three-layer exclusion
uses full polynomial-mate descent and boundary cases. The rational-time
equation applies to arbitrary further layers but is only necessary.

For the three-way packet's `n=2` family
`F=lambda*r*w^2+q*K(w)+q^2*L(w)`, weights are `-2,+1,+2`: it is outside both
the exactly-two-layer and balanced-three-layer shapes. Its bottom
`H=lambda*T*w^2` **passes** the rational-time equation with `A=2T`; do not
call that family excluded by rational time. The whole-plane critical-point
certificate in `three-way-mixing/result.md` is the distinct exclusion. That
packet gives a usable native-orbit check on its fully mixed stratum
`lambda*a*c!=0`: under a recorded q-fixed shear, minimum weight and bottom
coefficient stay fixed; the target `+1` coefficient would have to be a
multiple of `H'` (degree 3), incompatible with quadratic `K`; for balanced
preimages the `+2` row reduces to a multiple of `H''`, whose coefficient
ratio disagrees with quadratic `L`. It explicitly is not a classification
of all `Aut(B_2)`.

Controls that protect against overfiltering: the archived rational pair
`F=r*w^2`, `G=-q/w^2` in `B_2` has bracket 1 and rational poles, so rational
mate exclusion cannot be inferred from the polynomial two-layer theorem.
Also `F=w^2 r` has a critical point at its native singular locus; it is a
degenerate control, not evidence for a generic-family theorem. Retain actual
source arrays, every cross-row and support condition, and decoder polynomial
membership when testing any new family. A surviving membership or
rational-time test means only “not excluded by this filter.”

## Provenance hashes

Hashes are SHA-256 of the exact current packet or `git show` bytes at the
archive pin above:

| Input | SHA-256 |
|---|---|
| current three-way result packet | `d64513e2d1924ac4d82db9a113d723f48f37c43f656abc6b6485c2b77fb2ae7e` |
| archived D0/01 two-layer proof | `d41beb8a191f20aded136b50f5756bfc48ee2e1e728e5371c7fc36a1976dc5af` |
| archived D0/02 balanced proof | `29ab76daa6b62708f3006fa6fe73a930591d41f5f8d37b99bd07022d55f7539b` |
| archived D0/03 rational-time proof | `d08ef9464d73ce8522ff7cea0bc2e9c111f2a7bc21056f75824d35b0827e26ca` |
| archived D0/01 Luna review | `e69db1972ffb4cc38f7291adbf98febf720ba3adad31aefe77a61840ef3ca2fb` |
| archived D0/02 Luna review | `1004b6981a0d030e72679089dbabb961b6465bb4aea6f5acf930144ca948bf56` |

The D0/03 route-ledger statement was AUTHOR-PROOF with independent review
pending at the archive pin; it is recorded here strictly as its displayed
necessary equation and control, not an imported reviewed universal result.
