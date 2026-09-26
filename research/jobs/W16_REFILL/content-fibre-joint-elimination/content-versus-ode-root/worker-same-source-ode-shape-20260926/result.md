# Content roots among the delta-one ODE roots

26 September 2026. **Scoped narrowing.** In the selected `q_chart=1,
n=3,beta_chart=s`, strict delta-one carrier, a marked content root must be a
multiple root of the forced ODE polynomial `S`. This removes every simple ODE
root as a candidate content fibre, including the simple roots in `[1]`,
`[3,1]`, `[5,1]` and `[4,1,1]`. At the remaining multiple roots, the P-zero
and Q-zero endpoint orders satisfy their local Jacobian derivative bounds;
they do not contradict the full same-pair system by themselves. The complete
power, Jacobian and literal-membership rows remain an open elimination problem.

## Same-array setup and arithmetic intersection

Assume one unchanged `P,Q in I` satisfy `J_(s,t)(P,Q)=kappa!=0`,
`p=dh`, `q=dk`, `h,k>=2`, `gcd(h,k)=1`, the selected strict delta-one
leading-form hypotheses, the exact identity

```text
B^h-lambda*A^k = z^D G,
```

every coefficient of that identity, every coefficient of the exact Jacobian
identity, and all literal `I`-membership rows. Write `r` for the common
leading source polynomial, `M=deg_s(r)<=3d`, and `S` for the nonzero
polynomial in the reviewed necessary ODE `2*S*Z' + S'*Z = eta != 0`.
The order-zero Jacobian row gives the same root support for `S` and `r`. At
each such root `a_i`, set `m_i=ord_(a_i)(r)` and `nu_i=ord_(a_i)(S)`. The
selected-carrier relation is

```text
d*nu_i = 2*m_i,       N=deg(S)=sum nu_i=2*M/d.
```

Retain the source filter `gcd(d,M)>=3`. The ODE classification permits
positive-degree multiplicity shapes `[1]`, `[3]`, `[4]`, `[3,1]`, `[5]`,
`[6]`, `[5,1]`, `[3,3]`, `[4,1,1]`; degree two is impossible, and in
`[4,1,1]` the simple roots are symmetric about the fourfold root.

The intersection with the source filter is: if `d` is odd, `N` is even,
every `nu_i` is even, and only `[4]` or `[6]` survive; then `gcd(d,M)=d`
and `d>=3`. If `d` is even, `gcd(d,M)=d` for even `N` and `d/2` for odd
`N`, so the thresholds are `d>=4` and `d>=6`, respectively. These
restrictions all refer to this same `r,S` pair.

## Content-root restriction and both endpoints

For strict delta one, the vertical-content result gives, at any content root
`a_i`,

```text
ord_(a_i)(xi_0) = 2*m_i/d >= 2,
```

where `xi_0=Xi(s,0)` is the leading coefficient of the same pair's reduced
Wronskian factor. Since `d*nu_i=2*m_i`, this is exactly `nu_i>=2`. Thus a
content root cannot be a simple ODE root. The exclusion applies whether the
shape is `[1]`, `[3,1]`, `[5,1]`, or `[4,1,1]`; for `[4,1,1]`
only its fourfold root can be a content root. The shape `[3,3]` permits either
root, subject to its shared position constraint. In odd `d`, only the unique
root of `[4]` or `[6]` remains eligible. A constant `S` has no content root.

Suppose first that the marked fibre is P-zero. The exact specialization is
`A(a_i,z)=0`, `A_s(a_i,z)=(kappa/c)z^p`, `Xi(a_i,z)=0`,
`Xi_s(a_i,z)=h*kappa*z`, with `Q(a_i,t)=c*t+e`, `c!=0`. The same-array
Wronskian coefficient identity gives, for `nu_i>=3` (multiplicity two is
absent from the ODE list),

```text
ord_(a_i)(A_1) = nu_i*(p/2-1)+1.
```

At a simple ODE root it would instead give `ord(A_1)=p/2`, but such a root
has just been ruled out as a content root. The first common-power coefficient
row also requires `B_1/B_0=(k/h)*(A_1/A_0)`. Since
`ord(A_0)=p*nu_i/2` and `ord(B_0)=q*nu_i/2`, it forces

```text
ord_(a_i)(B_1) = nu_i*(q/2-1)+1.
```

Thus the two correction orders are coupled on the same coefficient arrays.
The fibre derivative requires `ord(A_1)>=2`; this is satisfied because the
source filter gives `d>=3`, hence `p=dh>=6`, and `nu_i>=3`.

At a Q-zero fibre, the exact symmetric specialization is
`B(a_i,z)=0`, `B_s(a_i,z)=-(kappa/c)z^q`, `Xi(a_i,z)=0`,
`Xi_s(a_i,z)=k*kappa*z`, with `P(a_i,t)=c*t+e`, `c!=0`. The same
calculation and first common-power row give

```text
ord_(a_i)(B_1) = nu_i*(q/2-1)+1,
ord_(a_i)(A_1) = nu_i*(p/2-1)+1.
```

The fibre derivative requires `ord(B_1)>=2`; it too is met since `q=dk>=6`.
So neither endpoint gives a further local contradiction.

## Full-system boundary and falsifier

These orders are necessary conditions on one pair, not a splice of an ODE
control with a different content-fibre example. All higher convolution rows
of `B^h-lambda*A^k=z^D G`, every coefficient row of the exact Jacobian, and
every membership row

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
           *u^(2*ell+j)*a_ell(1/u) in C[u],
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
           *u^(2*ell+j)*b_ell(1/u) in C[u]
```

still constrain these same `A_1,B_1` and all later coefficients. Explicitly,
with `A=sum_i A_i z^i`, `G=sum_j G_j z^j`, the Jacobian rows retained are

```text
sum_(i+j=m) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
    = h*kappa*[z^(m-1)] B^(h-1)       for every m>=0.
```

The complete convolution identity and every such `J_m` use the same `A,B,G`
as the marked-root expansions above. In ordinary-t notation,
`A_1=a_(p-1)` and `B_1=b_(q-1)`, so every displayed `H^P_j,H^Q_j` constrains
these same correction coefficients and all the others. The displayed local orders neither establish
those rows nor violate them, and no
full-array solution or exclusion is obtained. The next falsifier is a full
same-pair array with a marked root of multiplicity at least three satisfying
all power, Jacobian and membership rows. If `Pi=1`, there is no content root
to mark and the endpoint argument is vacuous; that boundary remains separate.
No source admission, universal coverage, reciprocal-integrality suffix, W16
or JC2 conclusion follows.
