# Square resonance: exact full-array handoff

25 September 2026. **PRECISE NO-GO; full nonzero-J verdict remains open.** The three ODE survivors admit exact nonzero-forcing assignments through the first power/Jacobian rows and the highest membership rows, with every resonance value (C) allowed in the aligned examples below. Those assignments are not full coefficient arrays. The remaining rows and actual endpoints are exactly the selected-carrier terminal Keller problem; no (C) is claimed to survive or fail all rows.

## Claim and scope

Keep the reviewed (q_{chart}=1,n=3,\beta(s)=s) carrier

```text
I=C[t,st,s^2*t,c] = C[s,t] intersect C[u,c],
u=1/s, c=s^3*t+s,
P,Q in I, J_(s,t)(P,Q)=kappa in C*,
in_t(P)=alpha*(r*t^d)^h, in_t(Q)=beta*(r*t^d)^k,
p=d*h, q=d*k, gcd(h,k)=1, h,k>=2,
L=h*k-h-k, w=d*L+2, D=d*(h+k)-2,
r=eta^d, deg(eta)=e in {0,2,3}, d>=3.
```

The source-degree filter is conditional on this same-source q=1 profile. Since
`deg_s(r)=e*d` (including degree zero when `e=0`), its index is
`g=gcd(d,e*d)=d`; the reviewed Moskowicz adapter covers `g=1,2`, leaving
exactly `d>=3` here. It supplies no further cutoff in these ranges.

Use the complete finite arrays from the reviewed exact-system result:

```text
P=t^p*A(s,z), Q=t^q*B(s,z), W=Q^h-lambda*P^k=t^w*G(s,z), z=t^(-1),
A=sum_(i=0)^p A_i*z^i, B=sum_(i=0)^q B_i*z^i, G=sum_(j=0)^w G_j*z^j,
B^h-lambda*A^k=z^D*G,                                      (R)
E_m=sum_(i+j=m)((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
   =h*kappa*[z^(m-1)]B^(h-1), for every m>=0.                (J_m)
```

All literal membership rows remain imposed on this same pair:

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
                 *u^(2*ell+j)*a_ell(1/u) in C[u], 0<=j<=p,
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
                 *u^(2*ell+j)*b_ell(1/u) in C[u], 0<=j<=q.
```

Here `P=sum a_ell(s)t^ell`, `Q=sum b_ell(s)t^ell`; `W` membership follows
from the ring property. No finite prefix substitutes for these rows.

## Exact first-row substitution

Normalize `eta=x^e` when `e=2,3`, with `x=s-a`; absorb its nonzero scalar
into `alpha,beta,gamma`. For `e=0`, take `eta=1`. Then

```text
A_0=alpha*x^(e*p), B_0=beta*x^(e*q), G_0=gamma*x^(e*w),
S_ode=c_ode*x^(2e),
Z_C = nu*s/(2*c_ode)+C                         (e=0),
Z_C = -nu/(2*c_ode*x^3)+C/x^2                 (e=2),
Z_C = -nu/(4*c_ode*x^5)+C/x^3                 (e=3),
A_1=A_0*H, B_1=(k/h)*B_0*H,
G_1=G_0*(Z_C+(w/p)*H).
```

The (z^1) power row and first Jacobian row give these relations, with
`nu=-2*c_ode*kappa*beta^(h-1)/(d*alpha*gamma) != 0` in this normalization.
For the first two membership rows put
`U_P=s^2*A_1-p*A_0`, `U_Q=s^2*B_1-q*B_0`, and
`U_W=s^2*G_1-w*G_0`. Their shared compatibility is the identity

```text
A_0*U_W-(w/p)*G_0*U_P = s^2*A_0*G_0*Z_C.          (M1)
```

Exact assignments show why this layer cannot select (C):

- For `e=0`, set `H=0`. Then `A_1=B_1=0`, `G_1=G_0*Z_C`, and `U_P,U_Q`
  are constants while `deg(U_W)<=3`. The required bounds are
  `deg(U_P)<=3p-1`, `deg(U_Q)<=3q-1`, `deg(U_W)<=3w-1`; all hold since
  `p,q>=6`, `w>=5`.
- For `e=2` and `e=3` in the aligned case `a=0`, set `H=p/s^2`. Then
  `U_P=U_Q=0` and `U_W=G_0*s^2*Z_C`. For `e=2`, its terms have degrees
  `2w-1,2w`; for `e=3`, they have degrees `3w-3,3w-1`. All are polynomial
  and satisfy the same membership degree bound for every (C).

In all three cases the displayed assignments satisfy the exact (z^1)
power/Jacobian relations and the `j=p-1,q-1,w-1` membership degree
conditions after substituting the stated nonzero `nu`. They are first-layer
assignments only: no complete R identity has yet tied the displayed G
coefficients back to `Q^h-lambda*P^k`, so they are not full membership
controls for a pair.
For arbitrary root location `a`, this packet makes no claim that those
membership rows are compatible; the aligned examples suffice to show that
the ODE and this membership layer do not uniformly exclude a square profile
or a value of (C).

## Full rows and endpoint conditions still active

Because `D>=10`, the next power equation is still below the right side of
(R), and the same `A_2,B_2,G_2` must satisfy both

```text
R2: h*B_0^(h-1)*B_2 + binom(h,2)*B_0^(h-2)*B_1^2
    -lambda*(k*A_0^(k-1)*A_2+binom(k,2)*A_0^(k-2)*A_1^2)=0,
J2: w*A_0'*G_2-p*A_0*G_2'
    +(w-1)*A_1'*G_1-(p-1)*A_1*G_1'
    +(w-2)*A_2'*G_0-(p-2)*A_2*G_0'
    =h*(h-1)*kappa*B_0^(h-2)*B_1.
```

The next literal membership rows are `j=p-2` and `j=q-2`; all later
`H^P_j,H^Q_j` rows remain in force. At the high array endpoint,
`N=p+w-1=q*(h-1)+1`, so the actual equations include

```text
B_q^h-lambda*A_p^k=G_w,
A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1).
```

At the low ordinary-t endpoint they include
`kappa=a_0'*b_1-a_1*b_0'` and `g_0=b_0^h-lambda*a_0^k`. These endpoint
coefficients are not determined by `A_0,B_0,G_0,Z_C`. The high endpoint
does not directly contain `A_1,B_1,G_1`; the intervening equations can still
couple it to them. The low endpoint is in ordinary-t coefficients near
`t=0`, while `A_1,B_1,G_1` are one below the top t-degree; it has no direct
occurrence of those first corrections. No child found an all-row elimination or a compatible
nonzero-kappa array. The arbitrary zero-J family is not used as evidence.

## Precise no-go and first gap

For each fixed `d,h,k,e,a,C`, survival means that one finite set of
coefficients satisfies (R), every (J_m), every literal membership row, and
both endpoint conditions with `kappa!=0`. Reconstructing the ordinary
polynomials from such arrays gives `P,Q in I` and `J(P,Q)=kappa`. The
selected intersection is proper: `s=1/u` is not in `C[u,c]`, hence
`s` is not in `I`. If `P,Q` generated `C[s,t]`, then `s` would lie in
`C[P,Q] subset I`, a contradiction. Thus any all-row nonzero-kappa
control here is a non-automorphic Keller map, while excluding all such
arrays proves this terminal JC subcase. Solving for which (C) survives all
rows therefore is the terminal same-pair Keller problem in these profiles;
the ODE carrier has not reduced it to a scalar test.

**First gap:** eliminate or solve `R2`, `J2`, all later common-power and
Jacobian rows, all literal membership rows, and the low/high endpoints on the
same arrays. Current evidence leaves every (C) open at that full-system
level. It does not assert that every (C) extends.

**Mode / result:** FALSIFY / precise terminal-problem handoff.
**Falsifier:** an exact same-pair all-row exclusion or a nonzero-kappa
full-array solution for any retained profile.
**Non-claims:** no full-array survivor/exclusion; no chart admission, q>1
transfer, literal `C[P,Q]` integrality, W16 closure, or JC2 conclusion.

## Evidence and reproduction

The per-profile derivations are in `children/constant-profile/result.md`,
`children/quartic-profile/result.md`, and `children/sextic-profile/result.md`.
The constant case permits every (C) at the first layer with `H=0`; the
quartic and sextic aligned cases permit every (C) there with `H=p/s^2`.
Each child retains `R2`, `J2`, full membership, and endpoints. The sextic
packet was corrected to avoid an unsupported separate degree bound on
`A_p=a_0` or `B_q=b_0`; those coefficients may cancel across `H_0`.

Run `python3 reproduce.py` from this directory. It uses exact SymPy
arithmetic to verify the ODE substitutions, the aligned first-layer
assignments for the minimal source-relevant sample `(d,h,k)=(3,2,3)`, M1,
and the high/low endpoint coefficient identities. The text gives the
quantified exponent inequalities; the script is a reproducibility check of
the displayed algebra, not an all-degree solver or a test for full-array
existence.

The exact base is `833717f0135066a6b0e11a473b77b2f3be62327a`. Input content
hashes, child result hashes, reproduction hash, and scoped candidate patch
digest are recorded in `freeze.json`.
