# Theorem 34 developed: the constant-leading depressed cubic-quartic chart forces integrality of u

Author: Fable/Claude, 21 September 2026, developing the external note
`grok.md` (sha256 `76a5f6ef8554cb7d…`, origin: external model note supplied
by the user; provenance of its reasoning unknown). AUTHOR-PROOF; the algebra
is exactly replayed by `check_theorem34.py` (receipt
`check_theorem34.receipt.txt`). Fresh review required. Consumer: Route-A
chart-integrality lane `research/route-A-20260921/CI-37e70a97-astra/`
(Theorem RL, reviewed at scope in `review-ci-20260921/`: any chart pair with
`u` integral over `C[A,B]` is impossible for an actual Keller map), packet 03's
residual list (smallest nondividing bidegree `(3,4)`), PLAN Q3.

## 1. Setting

Chart problem (W14 A.4, reviewed with scope): `A = P∘theta`, `B = Q∘theta`
in `C[Z,u]` (here `Z` is the chart coordinate `c`), with Jacobian
`J := A_Z B_u - A_u B_Z` in `C[u] \ {0}` (for the actual chart it is
`-q_0 u^(e-1)`; only `J ∈ C[u]\{0}` is used). For the literal substitution
`theta(c,u) = (u^(-q_0), u^n(c - beta(u^(-1))))`, with `q_0,n >= 1`, Theorem
RL says that integrality of `u` over the pullback target ring forces
`u^(q_0) = theta(1/x)` into the normal source ring, hence would put `1/x` in
`C[x,y]`, a contradiction. So it suffices to prove integrality of `u`.

Normalization. Suppose `deg_Z A = 3`, `deg_Z B = 4`, both with leading
coefficients in `C^×` (the "constant-leading" case of packet 03). Let
`A_0 = P∘theta` and `B_0 = Q∘theta` denote the literal pullbacks. After
multiplying them by nonzero constants to make the leading coefficients one
(which does not change `C[A_0,B_0]`), use the same names and write them in the
chart coordinate `c`.
If `a_2(u)` is the `c^2` coefficient of the monic cubic, let `sigma` be the
triangular chart automorphism

    sigma(c) = c - a_2(u)/3,       sigma(u) = u,

and rename `sigma(c)` as `Z`. Thus `A = sigma(A_0)` is depressed, while the
quartic still has a coefficient that must initially be retained:

    A = Z^3 + f(u) Z + g(u),
    B = Z^4 + gamma(u) Z^3 + p(u) Z^2 + q(u) Z + r(u).

A constant target shear may remove a constant part of `gamma` after the
coefficient check below; it is not used to assume that `gamma(u)` is constant.

These chart and target changes preserve `J ∈ C[u]\{0}` up to a nonzero
constant and preserve the generated target ring up to the shear (which does
not change integrality of `u`).

## 2. The Jacobian coefficients

Before `gamma` is known to be constant, `J` can have degree five. At fixed `Z`,
`A_u = f' Z + g'` has no `Z^2` term, while the `gamma(u)' Z^3` term in `B_u`
therefore gives

    [Z^5]J = 3 gamma'(u).

Because `J ∈ C[u]`, this coefficient vanishes, so `gamma'(u) = 0` and
`gamma ∈ C`. Only now is `J` a polynomial in `Z` of degree `<= 4`; its
coefficients are (`check_theorem34.py`, exact):

    Z^4:  3p' - 4f'
    Z^3:  3q' - 4g' - 3 gamma f'
    Z^2:  3r' + f p' - 2p f' - 3 gamma g'
    Z^1:  f q' - 2p g' - q f'
    Z^0:  f r' - q g'

`J ∈ C[u]` forces the first four displayed coefficients to vanish. Integrating
the first three:

    p = (4f + kappa)/3,
    q = (4g + 3 gamma f + mu)/3,
    r = gamma g + (2/9) f^2 + (2 kappa/9) f + nu,          kappa, mu, nu ∈ C,

and with these the `Z^1` coefficient equals `-(2/3) d/du (2fg + kappa g + (mu/2) f)`
(exact identity in the receipt), so its vanishing is

    g (2f + kappa) = delta - (mu/2) f,        delta ∈ C.               (2.1)

## 3. Solutions of (2.1) in C[u]

(a) `f` constant. If `2f + kappa != 0`, then `g` is constant, hence `A_u = 0`
and `B_u = 0`, so `J = 0`: excluded. If `2f + kappa = 0`, `g` is arbitrary and
`A = F(Z) + g(u)` with `F(Z) = Z^3 + fZ`: this is the affine-deformation form
(AD) of Theorem CI (reviewed), which gives `u` integral over `C[A,B]`.

(b) `f` nonconstant. Comparing degrees in (2.1): `deg g + deg f <= deg f`, so
`g =: g_0` is constant; then `(2g_0 + mu/2) f = delta - g_0 kappa` forces
`mu = -4 g_0` and `delta = g_0 kappa`. After `B -> B - gamma A` (target shear,
does not change `C[A,B]`),

    A = Z^3 + s Z + g_0,
    B = Z^4 + ((4s + kappa)/3) Z^2 + (2/9) s^2 + (2 kappa/9) s + nu,    s := f(u),

and the remaining `Z^0` coefficient gives `J = s'(u) · 2 s (2s + kappa)/9`,
which is in `C[u]` and nonzero for nonconstant `s` (exact, receipt).

No other polynomial solutions exist: a nonconstant `2f + kappa` cannot divide
`delta - (mu/2) f` (degree `<= deg f`) unless the quotient `g` is the constant
`-mu/4`, which is case (b).

## 4. Integrality in case (b)

Let `R(X,Y,s) := Res_Z(A - X, B - Y)` with `A, B` as in case (b). It is a
polynomial in `X, Y, s` (and the constants `kappa, nu, g_0`). Exact computation
(receipt): as a polynomial in `s`, `R` has degree `6` and leading coefficient
`2/729`, a nonzero constant independent of `X, Y`. Substituting `X = A`,
`Y = B` (which have the common root `Z`) gives `R(A, B, s) = 0`. Hence `s`
satisfies a monic (after scaling by `729/2`) degree-6 equation over `C[A,B]`:
`s` is integral over `C[A,B]`. Since `s = f(u)` is a nonconstant polynomial,
`u` is integral over `C[s]`, hence over `C[A,B]`.

The preceding equation is for the normalized pair. To transfer it back to the
literal chart pair, write the monic equation as

    s^d + h_{d-1}(A,B)s^(d-1) + ... + h_0(A,B) = 0,

with `h_i ∈ C[A,B]`, and apply `sigma^(-1)` to the whole equation. Since
`sigma` fixes `u` and hence `s = f(u)`, this gives

    s^d + sigma^(-1)(h_{d-1}(A,B))s^(d-1) + ... + sigma^(-1)(h_0(A,B)) = 0

with coefficients in `C[A_0,B_0]`. Thus `s`, and then `u`, is integral over
the original pullback ring. The same inverse-automorphism step applies to the
monic equation supplied by Theorem CI in branch (a). Constant target scalings
and the shear `B -> B - gamma A` do not change the generated target subring.

Together with (a): in every constant-leading `(3,4)` chart with
`J ∈ C[u]\{0}`, `u` is integral over `C[A,B]`.

## 5. Consequence (Theorem 34)

For the original literal pullbacks `A_0 = P∘theta`, `B_0 = Q∘theta`, let
`S_theta := theta(C[x,y])`. The transfer above gives `u` integral over
`C[A_0,B_0]`, hence also over the normal ring `S_theta`. Its fraction field
contains `u^(q_0) = theta(1/x)`. Normality then gives `u^(q_0) ∈ S_theta`, which would
put `1/x` in `C[x,y]`, a contradiction. Therefore Theorem RL (reviewed scope)
rules out every literal Keller chart whose pullbacks become constant-leading
degree `(3,4)` after the stated triangular chart automorphism and polynomial
target shear. This removes exactly the smallest nondividing bidegree of packet
03's residual in its constant-leading normalization.

Scope. Constant leading coefficients in `Z` are essential: packet 03's
general residual has leading coefficients `a = alpha h^(d/g)`,
`b = beta h^(N/g)` with `h ∈ C[u]` possibly nonconstant; nothing is claimed
there. The bidegrees `(3,5), (3,7), (3,8), (4,5), (4,6)` are not covered; the
external note's cascade claims for `N = 5..8` are developed separately
(`02-…` when produced) and are NOT part of this theorem.

## 6. Controls

* `s = u^2 + u` (two terms of different weights): outside the reviewed WH
  scope and outside (AD) (`f' != 0`), yet covered here: `u` integral.
* `f` constant with `2f + kappa = 0`: reproduces (AD) and Theorem CI's
  conclusion (positive control).
* Mutation: replacing `p = (4f + kappa)/3` by `p = (4f + kappa)/3 + u` makes
  the `Z^4` coefficient of `J` equal to `3 != 0`: `J ∉ C[u]` (the integration
  step is load-bearing).
* The resultant leading coefficient is `2/729` for every `kappa, nu, g_0`: no
  exceptional parameter (receipt).

## 7. Non-claims

No statement for nonconstant leading coefficients, for `deg_Z A >= 4`, or
for the actual monomial Jacobian beyond `J ∈ C[u]\{0}`; no promotion; JC2
remains OPEN. Theorem RL is consumed at its reviewed scope only.
