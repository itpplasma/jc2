# R11-13: the terminal contact condition holds AUTOMATICALLY at every boundary divisor

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does not prove H9, H10 or JC2.

Inputs: `03`, `05`, `08` of this lane, and the standing normalisation of `12`.

## 1. The row displacement

For a dicritical divisor `E` (over a base point or at infinity) define the **row
displacement**
```
e_E := kap(E) + (m+n) D_E + 1   = (index of the sourced row) - (leading row),
```
which is `>=0` by `07` Theorem 2.1 (no row below the leading one can be
sourced). At an escape divisor `D_E=0` and `e_E = kap(E)+1 = ord_E(F_Gamma(P,Q))`
by `08` Theorem 5.1. At a `D_E>=1` dicritical, `e_E=0` is exactly the statement
`kap(E) = -((m+n)D_E+1)`, i.e. exactly the terminal contact condition
`D(n h' k - m h k') != 0` of `05` Theorem 1.3.

## 2. The theorem

**Theorem 2.1.** For every polynomial Keller pair, every coprime `m,n>=1` and the
standing normalisation,
```
sum_{E at infinity dicritical, D_E>=1} e_E d_E = 0,                    (1)
```
and since every term is `>=0` with `d_E>=1`,
```
e_E = 0,  i.e.  kap(E) = -((m+n) D_E + 1),                             (2)
```
at EVERY dicritical divisor at infinity with `D_E>=1`. Equivalently: at every
such divisor the leading angular bracket is a nonzero constant, so by `03`
Theorem 3.3 the leading pair `(h,k)` is coprime and squarefree and `k^m/h^n` is
a Belyi map with the stated passport, and by `04` Theorem 1.1 it is a
Davenport-Zannier extremal pair.

*Proof.* Let `F` be a general fibre of `Rt: Y -> P^1`; it is smooth and its
components are pairwise disjoint, so `F^2=0` and, summing adjunction over
components, `K_Y . F = sum_i (2 g_i - 2)`. Since `dx ^ dy` is nowhere zero on
`C^2`, `K_Y = sum_E kap(E) E` over the exceptional divisors and the strict
transform of the line at infinity; only dicritical ones meet `F`. With `05`
Theorem 1.2 (`kap(E_zeta)=m+n-1`, `d_{E_zeta}=1`, one per point of `Z`),
```
mu(m+n-1) + sum_{E at infinity} kap(E) d_E = sum_i (2 g_i - 2).        (3)
```
Now compute the right side by Riemann-Hurwitz on each component of `F` mapped to
the orbit `P^1_tau` by `Phi`. The total degree is `mu`; `Phi` is etale on `C^2`,
so ramification occurs only at punctures. Over `tau=0` the punctures are the `mu`
points of `Z`, each with `e=1`; over `tau=infinity` they are the points on the
`D_E>=1` dicriticals, `d_E` of them each with `e=D_E` (so `sum D_E d_E = mu`,
which is `03` (5)); the remaining punctures are the finite-value ones, which by
`08` Lemma 1.1 lie on escape divisors. Hence
```
sum_i (2 g_i - 2) = -mu - sum_{D_E>=1} d_E + B_fin,                    (4)
```
where `B_fin` is the total finite-value ramification. At a puncture of `F` on an
escape divisor `E`, choose target coordinates `(rho,sigma)` at the image with
`Gamma=Phi(E)={sigma=0}`; then `Phi^* sigma = u^{e_E} * unit`, the orbit is
transverse to `Gamma` because `E` is dicritical, so `tau - tau_0` pulls back with
order exactly `e_E`; there are `d_E` such punctures. Therefore
```
B_fin = sum_{escape E} (e_E - 1) d_E.                                  (5)
```
Substituting `kap(E) = e_E - (m+n)D_E - 1` (valid at every dicritical, escape or
not) into (3) and using `sum D_E d_E = mu`:
```
mu(m+n-1) + sum_E e_E d_E - (m+n) mu - sum_E d_E
      = -mu - sum_{D_E>=1} d_E + B_fin,
```
i.e. `sum_E e_E d_E - sum_{escape} d_E = B_fin`. Comparing with (5) gives
`sum_E e_E d_E = sum_{escape} e_E d_E`, which is (1). QED

**Corollary 2.2.** `B_fin = sum_{escape E}(e_E-1) d_E`, and with `08`
Theorem 4.1 and Corollary 3.2 (`d_E = deg(Phi|_E) * w_max(F_Gamma)`),
```
B_fin = sum_{Gamma component of S_Phi} w_max(F_Gamma) (lambda_Gamma - nu_Gamma),
nu_Gamma := sum_{E -> Gamma} deg(Phi|_E),   lambda_Gamma = sum_{E -> Gamma} e_E deg(Phi|_E).
```

## 3. What this settles, and what it does not

1. **The contact condition is not a hypothesis.** R10-07's terminal interface
   requires `D(n h'k - m h k') = -H kappa != 0`; Theorem 2.1 shows this holds at
   EVERY `D_E>=1` dicritical of EVERY Keller pair, automorphisms included. So it
   selects nothing.
2. **Hence the entire content of the H9 terminal state is the mark
   `ord_E(y) = H >= 1`,** as `03` Remark 2.3 already argued on other grounds and
   `11` now bounds. This is now proved rather than argued.
3. **The Davenport-Zannier structure is universal at infinity.** For every Keller
   pair, the leading angular pair at every `D_E>=1` dicritical is a DZ extremal
   pair with the Belyi passport of `03` Theorem 3.3. Combined with `04` section 3
   (such pairs exist in abundance), this closes the angular route completely:
   there is nothing to exclude there, for any pair.
4. It does NOT exclude anything. In particular it does not bound `mu`, does not
   prove `S_Phi` empty, and says nothing about the mark `H`.

## First gap

Unchanged: exclude `ord_E(y)=H>=1` at a `D_E>=1` dicritical (H9), or exclude the
escape divisors (JC2). Theorem 2.1 removes one candidate mechanism from the H9
lane rather than supplying one.

## Controls

- `P=x, Q=y`, `(m,n)=(2,3)`: the unique dicritical at infinity has `D=1`, `d=1`,
  and an explicit blow-up chain gives `kap=-6 = -((2+3)*1+1)`, so `e_E=0` ✓.
  `Z` is one point, `kap(E_zeta)=4=m+n-1` ✓, and (3) reads `1*4+(-6)*1=-2`,
  matching `2g-2=-2` for the genus-zero fibre ✓, with `B_fin=0` ✓.
- Any automorphism: `S_Phi` empty, so there are no escape divisors, `B_fin=0`,
  and (1) forces `e_E=0` at the single dicritical, consistent with `mu=1`.
- Non-Keller controls: `J` is not a unit, so `K_Y` is not `sum kap(E)E` over
  boundary divisors alone and the argument does not start.

## Checker

`check_r11_contact_automatic.py`: verifies the numerical identities (3),(4),(5)
and the conclusion `e_E=0` on the fully computable fixtures `P=x, Q=y` for
several `(m,n)` (with the dicritical data obtained from explicit blow-up chains),
and verifies the algebraic elimination that turns (3),(4),(5) into (1) as an
identity in the symbols `mu, d_E, D_E, e_E, B_fin`.
