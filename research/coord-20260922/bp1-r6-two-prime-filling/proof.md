# R6(c) I=2: the first genuinely open two-prime marked end

**Status.** OPEN / conditional marked presentation. This packet selects the
degree-six unresolved orbit in the reviewed `(4,14)` `s=7` family. It does
not claim that a Keller source exists. It records the complete integral
homology calculation that such a source would have to pass.

The scalar I=2 ledger is

```text
e=4, c=2, J=2, L=0, mu=9, d=5;
(e_1,e_2)=(2,2),  f_1=f_2=1.
```

Thus the two actual missing primes are retained separately. This is the
smallest ledger left after the I=1 and `(6,9)` cases named in the assignment;
no `(4,14)` I=1 argument is used here.

## 1. Exact open carrier

Put

```text
p=t^4+4t,
q_a=Pol(w^7-(3a/10)w^5+a w^3+(70-6a)w),  w=p^(1/2).
```

The exact degree-six factor for the unresolved `Q3` orbit is

```text
Phi6(a) = 53217*a^6 - 3063960*a^5 + 73045600*a^4
          - 922272000*a^3 + 6499200000*a^2
          - 24217600000*a + 37248000000.
```

Fix the real root `alpha` in `(6.48,6.49)`. The current exact orbit packet
leaves all six roots of `Phi6` open: no number-field Zariski--van Kampen
calculation has returned for this orbit. The factor is coprime to the fold,
cusp-resultant and leading-coefficient factors, so for this `alpha`

```text
gcd(p',q'_alpha)=t^2-t+1,
q'_alpha(-1)=36 alpha != 0,
nu_1=[t^-1]q_alpha(w)=112-12 alpha != 0.
```

The two roots of `t^2-t+1` are ordinary cusps, hence `I=2`; the third root of
`p'` is a smooth fold. The protected residual inequality is sharp:
`delta_bad=2` and `beta=s-2-floor((s-1)/2)=2`. Birationality and the
one-place normalization are the symbolic identities in the reviewed `s=7`
family packet. Therefore this is an exact R6(c) first-gap carrier, rather
than the already excluded generic members or the closed `(4,10)` example.

Since `nu_1 != 0`, the first non-even Puiseux exponent is `beta_2=-1`. Hence
the link at infinity is

```text
(n_1,n_2)=(4,14)=(m'r,m's),  (m',r,s)=(2,2,7),
K_inf=C_(2,13)(T(2,7)),  a_2=2*s*(r-1)+beta_2=13.
```

Its genus and signed end margin are

```text
g(K_inf)=2*g(T(2,7))+(13-1)/2=12,
c_inf=2g=24,
kappa=n_2-beta_2=15,
B=m'a_2-2g=26-24=2.
```

## 2. Full marked end and companion inclusions

Use the closed braid

```text
beta_7,13=(sigma_2 sigma_1 sigma_3 sigma_2)^7 sigma_1^(-1)
```

on four strands. The Wirtinger presentation has `x_1,...,x_33`, crossing
relations `x_v=x_o^epsilon x_u x_o^(-epsilon)`, and closure relations
`x_32=x_1, x_33=x_2, x_26=x_3, x_28=x_4`. Put `mu_K=x_1`. In the
orientation used by Bridge B, the Seifert longitude is

```text
lambda_K = ell_bb * mu_K^(-27),
ell_bb = x8 x6 x16 x14 x24 x22 x2 x1 x12 x10 x20 x18 x28 x26 x32^(-1)
          x8 x6 x16 x14 x24 x22 x2 x1 x12 x10 x20 x18 x28 x26.
```

The two JSJ pieces and their **integral** edge maps are retained as follows.
Set `y_1=x_1x_2`, `y_2=x_3x_4`, `mu_1=y_1`,
`h_1=(y_1y_2)^7`, and `ell_1=h_1 y_1^(-14)`. On the splice torus `T`

```text
E_1=E(T(2,7)):          h_1 = ell_1 + 14 mu_1,
E_2=C(2,13):            h_2 = 2 ell_1 + 13 mu_1,
outer boundary T_K:     h_2 = lambda_K + 26 mu_K.
```

These are equalities in the indicated peripheral `Z^2` groups, and the
source convention gives `det((1,14),(2,13))=13-28=-15`; the absolute splice
intersection is 15. The inclusions are the displayed words in the full
Wirtinger group, so no companion piece or splice edge is collapsed to a
scalar count.

## 3. Two actual primes and signed cap slopes

Let `rho:G->S_9` be a hypothetical connected end action with

```text
rho(mu_K)=(1 2)(3 4),   M_1={1,2}, M_2={3,4}, R={5,6,7,8,9}.
```

The two `M_i` are the two actual index-two primes. The marked-cap condition
on each is

```text
rho(lambda_K)=rho(mu_K)^(-24) on M_i.
```

For `g_i=gcd(e_i,B)=2`, the signed filling data are

```text
N_i=e_i/g_i=1,  A_i=B/g_i=1,
pi_*(m_i)=2 mu_K,
pi_*(lambda_i)=-(lambda_K+24 mu_K),
h_i=A_i m_i-N_i lambda_i=m_i-lambda_i,
pi_*(h_i)=lambda_K+26 mu_K=h_2.
```

Thus each cap has cone order `|A_i|=1` and fibre degree `N_i=1`, but the two
cap slopes `lambda_M1` and `lambda_M2` remain distinct relations. In a target
group word, write `Lambda=lambda_K mu_K^24`; then the closed lift of the
geometric cap meridian is `lambda_i=Lift_i(Lambda^(-1))`, while
`m_i=Lift_i(mu_K^2)`. The cap attachment kills `lambda_i`; the companion
fillings kill their meridians.

The five fixed `mu_K` sheets are not silently declared to be five tori:
let `R_j` be the orbits of `rho(<mu_K,lambda_K>)` in `R`, with longitudinal
degrees `f_j=|R_j|` and `sum_j f_j=5`. Every such companion torus is retained.

## 4. Complete integral marked homology presentation

Let `H=Stab_G(1)` and choose a right Schreier transversal
`T={t_1,...,t_9}`. For a word `w` and sheet `j`, define

```text
Sh_j(w)=t_j w t_(rho(w)j)^(-1) in H.
```

Let `z_(j,k)=Sh_j(x_k)` for the non-tree Schreier edges, and let
`ab_H(w)` be the exponent-sum vector in the resulting free abelian group
`Z^q`. Let `R_beta` be every Wirtinger crossing relator and every nontrivial
closure relator above. The exact Reidemeister--Schreier relation matrix is

```text
A_H = [ ab_H(Sh_j(r)) : r in R_beta, 1<=j<=9 ].
```

No finite presentation simplification is implicit here. If `J_R` contains
one representative of every retained companion orbit `R_j`, set

```text
C_R = [ ab_H(Sh_j(mu_K)) : j in J_R ],
M_R = [ A_H ; C_R ],
M_Y = [ M_R ; ab_H(Sh_1(mu_K^2)); ab_H(Sh_3(mu_K^2)) ],
M_X = [ M_R ; ab_H(Sh_1((lambda_K mu_K^24)^(-1)));
                 ab_H(Sh_3((lambda_K mu_K^24)^(-1))) ].
```

Rows for the other member of each 2-cycle are conjugate Schreier rows and
are redundant; the two displayed rows are kept separately, one for each
actual prime. The complete marked filling groups therefore have integral
presentations

```text
H_1(E_rho) = Z^q / row(A_H),
H_1(E(K_cap)) = Z^q / row(M_R),
H_1(dW_Y) = Z^q / row(M_Y),
H_1(dW_X) = Z^q / row(M_X).
```

This retains the signed cap meridians, all five companion boundary orbits,
and every original Wirtinger relation. The JSJ edge data are retained
integrally as well: for each orbit `O` of
`<rho(y_1),rho(y_2)>` (an `E_1` component), of
`<rho(y_1),rho(ell_1)>` (a preimage of `T`), and of
`<rho(x_1),rho(x_2),rho(ell_1)>` (an `E_2` component), take the lattice
`L_O=ker(Z^2 -> Sym(O))` in the displayed peripheral basis. A Hermite basis
of `L_O` gives the two edge generators `Sh_j(mu^a lambda^b)`; their images in
the same `Z^q` are the two inclusion columns. This is the full graph-of-groups
presentation, with no assumption that the five companions or either JSJ
piece stays connected.

## 5. Result and first missing bridge

The presentation is parameter-uniform over the unresolved `Phi6` orbit: the
end, all signed slopes, and the scalar ledger are unchanged with `alpha`.
It does not yet yield a homology obstruction or a compatible survivor. The
first unavailable marked datum is the finite-singularity-to-end adapter:
a **transitive** degree-nine `rho` for the carrier `q_alpha` with its two
actual local prime orbits and compatible finite braid monodromy. Even after
that datum, the source `S^3` filling contract is still required. The reviewed
two-piece end analysis
explicitly leaves the `E_1`/`E_2` orbit gluing and companion edge maps free;
end arithmetic alone cannot fill `M_X` with actual rows.

Accordingly this packet is `OPEN`/`CONDITIONAL`, not an exclusion and not a
survivor certificate. The generic `s=7` members, the four quadratic bad
orbits, the explicit `(4,10)` member, and the closed `(4,14)` `I=1` profile
were not used as evidence for this carrier.
