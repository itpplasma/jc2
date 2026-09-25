# Fixed strict profile: exact reduced system, no elimination verdict

## Scope and disposition

This packet concerns only the exactness-passing profile

```text
d=2, R=s^3(s-1), h=2, k=3, p=4, q=6, delta=3, D=6,
P leading t^4 coefficient R^2, Q leading t^6 coefficient R^3.
```

The 73-parameter membership map was replayed by direct substitution into
`(s,t)=(1/u,u^3*c-u^2)`. I then encoded the complete power identity and exact
Jacobian on that same pair, with the exact membership parameterization already
substituted. This yields a complete 296-equation coefficient ideal and an exact
202-equation reduction. Saturation by `gamma*kappa` did not finish in the
available 90-second Singular runs, so there is **no inconsistency verdict and
no nonzero-kappa point** in this packet.

## Frozen membership input and replay

The exact input is
`../../../strategy-astra-max-20260925/data/fixed-profile-membership.json`.
It has 22 P parameters and 51 Q parameters. The independent replay reports
membership ranks 10 and 21, respectively, and confirms the source substitution
is polynomial in `(u,c)` for every parameter choice. In particular the fixed
leading terms are exactly `R^2` and `R^3`; all lower coefficients remain in the
parameterization.

For `F=sum_(i=0)^m f_i(s)t^i`, the direct substitution gives

```text
H_j(u) = sum_(i=j)^m (-1)^(i-j) binom(i,j) u^(2*i+j) f_i(1/u).
```

The coefficient of `u^(-r)` is

```text
sum_(i=j)^m (-1)^(i-j) binom(i,j) [s^(2*i+j+r)] f_i,
```

for `0<=j<m` and `1<=r<=m-j`. These are precisely the 10 P and 21 Q
membership equations represented by the JSON parameterization. No membership
row was removed from the pair constraint.

## Complete same-pair coefficient system

Set `W=Q^2-P^3` in the source variable `t`, and write
`W=sum w_i(s)t^i`. The strict-tail identity is

```text
W = t^6 G(s,1/t),       [t^6]W = gamma R^3,       gamma != 0.
```

Equivalently, `w_7=...=w_11=0` and `w_6=gamma R^3`; the coefficients
`w_0,...,w_5` are unrestricted by this identity. In particular, `w_5` is
allowed. The exact Jacobian is `J=P_s Q_t-P_t Q_s=kappa`, `kappa!=0`.

The generated Singular inputs are:

* `fixed_profile_system.sing`: all six power-profile rows, all nine source
  Jacobian rows `t^0,...,t^8`, all 73 membership parameters, and saturation by
  `gamma*kappa`; 296 distinct coefficient equations.
* `fixed_profile_system_reduced.sing`: the same complete power relation and
  membership space, with only Jacobian rows `t^0,...,t^3`; 202 equations.

The second input is equivalent to the first after the full power relation is
imposed. Indeed

```text
J(P,W) = 2 Q J(P,Q).
```

Here `deg_t(P)<=4`, `deg_t(W)<=6`, so `deg_t J(P,W)<=9`. Since `Q` has degree
6 in `t`, the identity implies `deg_t J(P,Q)<=3` in the domain `C[s,t]`.
Thus rows `t^4,...,t^8` vanish automatically once rows `t^0,...,t^3` are
imposed; this is an exact consequence of the complete power identity, not a
finite-prefix test.

The full and reduced Singular saturation runs each reached the 90-second
timeout with empty stdout. That is a resource limit, not evidence that either
ideal is empty or nonempty.

## Further exact recurrence reduction

Use `A=z^4 P(s,1/z)=R^2+A_1z+...+A_4z^4` and
`B=z^6 Q(s,1/z)=R^3+B_1z+...+B_6z^6`. The complete power rows uniquely give,
over `C(s)`,

```text
B_n = [z^n] R^3 (1 + (A_1 z+...+A_4 z^4)/R^2)^(3/2),  1<=n<=5,
B_6 = [z^6] R^3 (1 + (A_1 z+...+A_4 z^4)/R^2)^(3/2) + gamma/2.
```

Thus Q can be eliminated over `C(s)` exactly, provided the resulting seven
coefficients satisfy polynomiality, the exact Q-membership subspace, and the
four Jacobian rows. The first three recurrences are

```text
B_1 = (3/2) R A_1,
B_2 = (3/2) R A_2 + (3/8) A_1^2/R,
B_3 = (3/2) R A_3 + (3/4) A_1 A_2/R - (1/16) A_1^3/R^3.
```

Polynomiality of `B_2` forces `ord_0(A_1)>=2` and `ord_1(A_1)>=1`, so first
`s^2(s-1) | A_1`. If `ord_0(A_1)=2`, the cubic term in `B_3` has a pole of
order 3, while the `A_1 A_2/R` term has pole order at most 1 and `R A_3` is
regular there. That pole cannot cancel, so `ord_0(A_1)>=3`. Together with the
order at `s=1`, this gives `R | A_1`, hence `A_1=R U` for a polynomial `U`.

The exact JSON bounds are `deg(A_2)<=7`, `deg(A_3)<=5`, and
`deg(B_3=q_3)<=11`. Substituting `A_1=RU` gives

```text
B_3 = (3/2) R A_3 + (3/4) U A_2 - (1/16) U^3,
```

so `deg(U)<=3`: for `deg(U)>=4`, the `U^3` term has degree at least 12 and
cannot cancel against terms of degrees at most `deg(U)+7` and 9.

Two more exact polynomiality conditions are

```text
R | (3/8 A_2^2 - 3/16 U^2 A_2 + 3/128 U^4),
R^2 | (3/4 U A_4 R^2 + 3/4 A_2 A_3 R - 3/16 U^2 A_3 R
       - 3/16 U A_2^2 + 3/32 U^3 A_2 - 3/256 U^5).
```

These are necessary consequences, not a full solution. With `A_1=RU` and
`deg(U)<=3`, the recurrence leaves 12 original P-membership parameters, four
U coefficients, and `gamma,kappa` (18 variables). The exact Q-membership
conditions and all four Jacobian coefficient rows still need to be eliminated
or satisfied by an explicit point. No zero-J control is counted as a
contradiction or as a solution to the nonzero-J system.

## Reproduction

From the repository root:

```text
python3 research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/fixed_profile_system.py
timeout 90s Singular -q research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/fixed_profile_system.sing
timeout 90s Singular -q research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/fixed_profile_system_reduced.sing
```

The generator directly replays the JSON source substitution and writes both
exact saturated ideals. Singular saturation uses `elim.lib` and the
characteristic-zero coefficient field. The two runs timed out without
producing a Gröbner-basis verdict. This packet narrows the exact system and
records that scoped computational block; it does not exclude this profile or
establish a full source pair.
