# R11-17: normal form at a deep escape divisor — the escape side has the SAME constant-Wronskian shape as the contact side

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does not prove JC2.

Inputs: `07` (the row operator and the sourced-row theorem), `15` (some escape
divisor is deep: `e_E>=2`, `W_1==0`), and the standing normalisation of `12`.

## 1. The jet-straightening change of chart

Near a general point of a dicritical escape divisor `E` write, in the chart
`(z,u)` with `E={u=0}`,
```
P = sum_{i>=0} p_i(z) u^i,     Q = sum_{j>=0} q_j(z) u^j,               (1)
```
and recall `07`: the Keller condition is `sum_nu W_nu u^{nu-1} = kappa H u^{e-1}`
with `e = e_E = kap(E)+1`, so `W_nu=0` for `nu<e` and `W_e=kappa H != 0`.

**Lemma 1.1 (straightening).** There is a change of chart
```
z = w + u mu_1(w) + u^2 mu_2(w) + ... ,     u = u,                      (2)
```
preserving `E` and `u`, after which
```
p_i = q_i = 0   for   1 <= i <= e-1.                                    (3)
```
*Proof by induction on `i`.* Suppose `p_j=q_j=0` for `1<=j<i<e`. Then
`W_i = i(p_0' q_i - p_i q_0')`, and `W_i=0` because `i<e`; since `p_0'` is not
identically zero (`E` is dicritical, so `Phi|_E` is nonconstant; if `p_0` were
constant take `q_0` and exchange the roles), the vector `(p_i,q_i)` is
proportional to `(p_0',q_0')`: `p_i = nu_i p_0'`, `q_i = nu_i q_0'` for a
rational `nu_i`. Substituting `z = w - u^i nu_i(w)` changes
```
P = p_0(w) + u^i ( p_i - nu_i p_0' )(w) + O(u^{i+1}) = p_0(w) + O(u^{i+1}),
```
and the SAME substitution kills `q_i` because the same `nu_i` works for `q`.
The substitution is an automorphism of the neighbourhood of `E` fixing `u`, with
Jacobian `1+O(u)`, so it does not change `E`, `ord_E`, or the order `e-1` of the
chart Jacobian; in particular `W_nu` still vanishes for `nu<e` and
`W_e = kappa H` still holds. QED

## 2. The normal form

**Theorem 2.1.** At a deep escape divisor, after the straightening of Lemma 1.1,
```
P = p_0(z) + u^e p_e(z) + O(u^{e+1}),
Q = q_0(z) + u^e q_e(z) + O(u^{e+1}),                                   (4)
```
and the ENTIRE Keller condition, to the order that matters, is the single
identity
```
p_0'(z) q_e(z) - p_e(z) q_0'(z) = kappa H / e   in C^* ,                (5)
```
equivalently, as an identity of rational 1-forms on `E ~= P^1`,
```
q_e d p_0 - p_e d q_0 = (kappa H / e) dz.                               (6)
```
*Proof.* (4) is (3). For (5): with `p_i=q_i=0` for `1<=i<=e-1`,
`W_e = sum_{i+j=e}( j p_i' q_j - i p_i q_j') = e p_0' q_e - e p_e q_0'`, and
`W_e = kappa H` by `07` Corollary 2.3. (6) is (5) multiplied by `dz`. QED

**Corollary 2.2 (the two sides have one shape).** Compare with the contact side,
`04` Theorem 1.1 and `03` Theorem 3.3: there the leading angular pair `(h,k)`
satisfies `n h' k - m h k' = -H kappa / D`, a nonzero constant, and is therefore
a Davenport-Zannier extremal pair. Here the pair
`(p_0,q_0)` (the parametrisation of `Gamma = Phi(E)`) and its first nonzero
normal jet `(p_e,q_e)` satisfy the constant-bracket condition (5). **Both
boundary regimes are constant-Wronskian conditions**; they differ only in which
pair of functions enters the bracket:
```
contact (D_E>=1):  bracket of the two LEADING ANGULAR forms of P and Q;
escape  (D_E=0):   bracket of the TANGENT to Gamma and the first normal JET.
```
This is the structural unification the programme was looking for, at the level
of the defining equation; `07` Theorem 2.1 already unified them at the level of
the row index, and `13` showed the contact bracket is automatic.

**Corollary 2.3 (geometric reading).** (5) says `det(gamma'(z), N(z))` is a
nonzero constant, where `gamma=(p_0,q_0)` parametrises `Gamma` and
`N=(p_e,q_e)` is the first nonvanishing normal jet of `Phi` along `E`. So the
jet is nowhere tangent to `Gamma`, and the "area" it sweeps against the tangent
is constant along `E`. In particular `gamma` is an IMMERSION wherever `N` is
finite.

**Corollary 2.4 (the one-place case is a four-polynomial DZ condition).** If
`Gamma` has a single place at infinity and the jets are regular there, then
after moving that place to `z=infinity` the functions `p_0,q_0,p_e,q_e` are
POLYNOMIALS and (5) is a constant-Wronskian condition on four polynomials. By
`04` section 3 such conditions are far from vacuous but are also far from empty;
the two-polynomial case is Davenport-Zannier and the four-polynomial case is its
inhomogeneous relative.

## 3. What this buys, and what it does not

It buys: a normal form in which the escape divisor is described by FOUR rational
functions on `P^1` subject to ONE constant-bracket identity, with all
intermediate jets straightened away; and the observation that the contact and
escape regimes are the same kind of condition, which `04` Theorem 2.1 had only
established for the contact side against the H10 equality stratum.

It does not buy an exclusion. By `07` Proposition 4.1 the local system is
solvable at every order, and (5) with four free functions is weaker than the
two-function contact condition. Any exclusion must still couple (5) to the
global finiteness of the support of `P,Q`, i.e. to the fact that `p_0,q_0,p_e,q_e`
all come from ONE pair of polynomials through ONE chart.

## First gap

Couple (5) to the global data. Concretely: `p_0,q_0` parametrise a rational
curve `Gamma` contained in `S_Phi`, and `Gamma` is the image of `E`; the degrees
of `p_0,q_0` are `a_E=deg(P|_E)` and `deg(Q|_E)`, both bounded by `12` section D.
Find the relation those degrees must satisfy against (5).

## Controls

- Automorphisms have no escape divisor; (4),(5) are vacuous for them.
- If `p_0` is constant the roles of `P` and `Q` are exchanged in Lemma 1.1; if
  BOTH are constant then `Phi|_E` is constant, excluded by `08` Theorem 2.1.
- The straightening is a formal change of chart only; it does NOT change `E`,
  `ord_E`, `e_E`, `kap(E)`, or the value `kappa H`. The checker verifies this.
- The `e=1` case is excluded by `15` Theorem 3.1, so `e>=2` and at least one
  straightening step is genuinely performed.

## Checker

`check_r11_escape_normal_form.py`: verifies Lemma 1.1 for `i=1` and `i=2` on
CONCRETE polynomial fixtures (abstract sympy `Function` objects give false
negatives here, see `15`); verifies that the straightening leaves the chart
Jacobian's order and leading coefficient unchanged; and verifies (5) by
computing `W_e` from the definition after straightening.
