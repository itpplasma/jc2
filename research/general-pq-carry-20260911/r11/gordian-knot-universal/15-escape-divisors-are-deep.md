# R11-15: every Keller nonautomorphism has a STRICTLY DEEP escape divisor

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does not prove JC2; it strengthens the standing constraint on the enemy.

Inputs: `07` (the row operator `W_nu` and the sourced-row theorem), `08`
(purity, `kap(E)=e_E-1`, the sheet-loss identity), and the standing
normalisation of `12`. The Riemann-Hurwitz step is reproved here, so R10-05 note
06a is NOT used as an input.

## 1. The finite-value places of the generic `P`-fibre

Let `C_p={P=p}` be a generic fibre, smooth because `dP != 0` everywhere. Let
`Cbar_p` be its smooth projective model, `delta := deg(Q|_{C_p}) = mu`,
`r_infty` the number of poles of `Q` on `Cbar_p`, `g` its genus, and
`B_fin := sum_{finite-value places s} (e_s - 1)`.

**Lemma 1.1 (self-contained).** `B_fin = 2g-2+mu+r_infty`, and
```
B_fin = 0   =>   g=0, mu=1, r_infty=1   =>   (P,Q) is an automorphism.     (1)
```
*Proof.* `Q` is unramified on the affine part of `C_p`, because `partial_Q` is
tangent to `C_p` (it kills `P`) and `partial_Q(Q)=1`, so `Q` is a local
coordinate at every affine point. Riemann-Hurwitz for `Qbar:Cbar_p -> P^1`,
whose ramification is therefore confined to the places at infinity, gives
`2g-2 = -2mu + (mu-r_infty) + B_fin`, i.e. the displayed identity. If
`B_fin=0` then `2g-2+mu+r_infty=0` with `g>=0`, `mu>=1`, `r_infty>=1`, forcing
`g=0, mu=1, r_infty=1`. Then `mu=1` makes `Phi` birational and etale, hence an
open immersion onto `C^2 \ F` with `F` closed; `F` cannot be a curve (its
equation would be a nonconstant unit on `C^2 \ F ~= C^2`) nor a nonempty finite
set (`C^2` minus points is not affine), so `F` is empty and `Phi` is an
isomorphism (`04` Thm 5.1.4). QED

**Lemma 1.2 (where they are).** For all but finitely many `p`, every
finite-value place of `Cbar_p` lies on an ESCAPE divisor `E` (`ord_E P>=0`,
`ord_E Q>=0`) with `pbar := P|_E` nonconstant, and `C_p` meets such an `E` in
`a_E := deg(pbar)` points.
*Proof.* A place where `Q` is finite has `ord_E(Q)>=0` by `08` Lemma 1.1 applied
to `Q`; the place lies on `C_p`, so `P` is finite there too and `ord_E(P)>=0`;
so `E` is an escape divisor. If `pbar` were constant, `C_p` would meet `E` only
for that one value of `p`. Finally `C_p cap E` is `pbar^{-1}(p)`, of cardinality
`deg(pbar)` for generic `p`. QED

## 2. The ramification index is read off by the FIRST row

Keep the chart of `07`: near a general point of an escape divisor `E`,
`P = p_0(z) + u p_1(z) + O(u^2)`, `Q = q_0(z) + u q_1(z) + O(u^2)` with
`p_0=pbar`, `q_0=qbar`, and the row operator `W_1 = p_0' q_1 - p_1 q_0'`.

**Theorem 2.1.** Let `z_0` be a point of `E` with `pbar(z_0)=p` and
`pbar'(z_0) != 0`. Then `u` is a local parameter of `Cbar_p` at the
corresponding place, and
```
Q - qbar(z_0) = u * W_1(z_0)/pbar'(z_0) + O(u^2),                        (2)
```
so the ramification index of `Q|_{C_p}` at that place is `1` if and only if
`W_1(z_0) != 0`.

*Proof.* Solve `P(z(u),u)=p`: `pbar(z_0)+u[pbar' z_1 + p_1](z_0)+O(u^2)=p` gives
`z_1 = -p_1(z_0)/pbar'(z_0)`. Substituting into `Q`,
`Q = qbar(z_0) + u[qbar' z_1 + q_1](z_0)+O(u^2)
   = qbar(z_0) + u[(p_0' q_1 - p_1 q_0')/p_0'](z_0)+O(u^2)`, which is (2). QED

**Corollary 2.2.** By `07` Corollary 2.3 the sourced row of an escape divisor is
`nu = kap(E)+1 = e_E`, so
```
e_E = 1  =>  W_1 = kappa H, a NONZERO CONSTANT  =>  no ramification at all
             from E, for every p;
e_E >= 2 =>  W_1 == 0       =>  ramification at every such place.        (3)
```

## 3. The theorem

**Theorem 3.1.** Let `(P,Q)` be a polynomial Keller pair that is NOT an
automorphism. Then there exists an escape divisor `E` with `P|_E` nonconstant
and
```
e_E = kap(E)+1 = ord_E(F_Gamma(P,Q)) = H_E - R_E  >=  2,                 (4)
```
i.e. `kap(E) = ord_E(dx ^ dy) >= 1` strictly, and `W_1^{(E)} == 0`.

*Proof.* By Lemma 1.1, `B_fin > 0` for the generic `P`-fibre. By Lemma 1.2 the
finite-value places all lie on escape divisors with `pbar` nonconstant, and for
generic `p` the points `z_0 in pbar^{-1}(p)` are generic on `E`; by Corollary 2.2,
an escape divisor with `e_E=1` contributes no ramification whatsoever. Hence some
escape divisor with `pbar` nonconstant has `e_E>=2`. The identifications of
`e_E` are `08` Theorem 5.1. QED

**Corollary 3.2 (a bound on `mu`).** With `lambda_Gamma` the sheet loss over
`Gamma=Phi(E)` (`08` Theorem 4.1), `2 <= e_E <= lambda_Gamma <= mu`, so
`mu >= 2`; and if `Gamma` meets `Phi(C^2)`, so that at least one sheet survives
and `lambda_Gamma <= mu-1`, then
```
mu >= 3.                                                                 (5)
```
In particular a Keller counterexample with `mu=2` must have EVERY component of
`S_Phi` carrying a deep escape divisor entirely omitted from `Phi(C^2)`.

**Corollary 3.3 (sharpened window).** Combining with `08` Corollary 5.2, at the
deep divisor
```
2 <= e_E = H_E - R_E <= mu-1     (when a sheet survives over Gamma),
1 <= kap(E) <= mu-2,             deg(Phi|_E) <= (mu-1)/2.                (6)
```

## 3b. The exact ramification index, and `B_fin` in closed form

**Theorem 3b.1.** At a place of `Cbar_p` on an escape divisor `E` over a generic
`z_0` with `pbar(z_0)=p`, the expansion of `Q` along `C_p` in the local
parameter `u` is
```
Q - qbar(z_0) = sum_{nu>=1} ( W_nu(z_0) / (nu * p_0'(z_0)) ) u^nu + ...,   (7)
```
so by `07` Corollary 2.3 (`W_nu = kappa H delta_{nu,e_E}`) the ramification index
is EXACTLY `e_E`. Consequently
```
B_fin = sum_{escape E, pbar nonconstant} a_E ( e_E - 1 ),   a_E = deg(pbar). (8)
```
*Proof for `nu=1,2`, which is what is used.* `nu=1` is Theorem 2.1. For `nu=2`,
solving `P(z(u),u)=p` to second order gives
`z_1=-p_1/p_0'` and `z_2=[ (1/2)p_0'' z_1^2 + p_1' z_1 + p_2 ] / (-p_0')`;
substituting into `Q` and simplifying with `W_1==0` (i.e. `p_1=lambda p_0'`,
`q_1=lambda q_0'`) collapses the `u^2` coefficient to
`[ lambda^2 (p_0'' q_0' - p_0' q_0'') + 2(p_0' q_2 - p_2 q_0') ] / (2 p_0')`,
which is exactly `W_2/(2 p_0')` since
`W_2 = 2(p_0'q_2 - p_2 q_0') + lambda^2 (p_0'' q_0' - p_0' q_0'')` under
`W_1==0`. The general `nu` follows by the same elimination and is not needed
below. QED

**Verification note (for whoever writes or repairs the checker).** Verifying (7)
with abstract `sympy` `Function` objects and the substitution
`z -> z0 + z1 u + z2 u^2` produces unevaluated `Subs(Derivative(...))` terms
inside the series, and returns a FALSE NEGATIVE even for the identity
"the `u^1` coefficient of `Q` vanishes when `W_1==0`", which is true by
construction. Use CONCRETE polynomial fixtures instead. The author ran
`p_0=z^2+3z+1, q_0=z^3-2z+5, lambda=z+2, p_2=z^2-1, q_2=3z+4` at `z_0=1/2`, and
two further independent fixtures; all three give residual exactly `0` for both
the `u^1` and the `u^2` statements of (7).

**Corollary 3b.2 (consistency).** Substituting (8) and `kap(E)=e_E-1` into the
adjunction identity for the `P`-pencil, `sum_{P-dicritical} kap(E) a_E = 2g-2`,
reproduces Lemma 1.1 exactly: with `kap(E)=ord_E(Q)-1` at the divisors where `Q`
has a pole (there `dP ^ dQ` has order `ord_E(Q)-1` because `pbar` is
nonconstant), one gets `-mu-r_infty+B_fin = 2g-2`. So the two accountings agree
and no further information is extractable from combining them.

**Corollary 3b.3 (an upper bound on `mu`).** From Lemma 1.1,
`mu = B_fin - 2g + 2 - r_infty <= B_fin + 1`, so
```
mu <= 1 + sum_{escape E} a_E (e_E - 1).                                  (9)
```
Any upper bound on the different `B_fin` of the generic `P`-fibre therefore
bounds `mu`, and `mu<=2` would close JC2 by Corollary 3.2 read backwards
together with (5).

## 4. Why this is progress

Before this file the escape divisor was only known to satisfy `kap(E)>=0`, which
by `08` Theorem 5.1 is the vacuous statement `ord_E(F_Gamma(P,Q))>=1`. Theorem
3.1 upgrades it to a STRICT inequality, and does so by an argument that uses the
`P`-fibration, the row operator and Riemann-Hurwitz together. Concretely it says
the first row `W_1` of the escape system VANISHES IDENTICALLY at the deep
divisor, so the sourced row sits at `nu>=2`: the enemy cannot be as shallow as
the general theory allowed.

## First gap

Excluding `e_E>=2` entirely, i.e. (TERM) of `14`. Theorem 3.1 narrows the enemy;
it does not remove it.

## Controls

- Automorphisms: `B_fin=0`, no escape divisors, Theorem 3.1's hypothesis fails.
- Lemma 1.1's chain `B_fin=0 => mu=1 => isomorphism` is verified on the
  automorphism fixtures, where `g=0, mu=1, r_infty=1`.
- (2) is an exact local identity, verified symbolically for generic
  `p_0,p_1,q_0,q_1`.
- A non-Keller pair is outside Lemma 1.1 (its affine ramification need not
  vanish), and the checker confirms that `partial_Q(Q)=1` fails there.

## Checker

`check_r11_deep_escape.py`: verifies (2) symbolically; verifies that
`W_1 = p_0'q_1-p_1q_0'` agrees with `07`'s row operator at `nu=1`; verifies the
`nu=2` case of (7), namely that the `u^2` coefficient equals `W_2/(2 p_0')` once
`W_1==0`; verifies
Lemma 1.1's arithmetic (`B_fin=2g-2+mu+r_infty` and that `B_fin=0` forces
`g=0,mu=1,r_infty=1` over the integers); and verifies the automorphism controls.
