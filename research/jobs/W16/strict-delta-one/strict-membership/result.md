# W16 delta-one: complete selected-carrier coefficient system

25 September 2026. Narrowed exact-system result for the reviewed selected
`q_chart=1,n=3,beta=s` carrier. It does not exclude the carrier or construct a
polynomial pair.

## Frozen scope and conclusion

Assume the reviewed carrier
`S=C[s,t]`, `T=C[u,c]`, `u=1/s`, `c=s^3*t+s`,
`I=S intersect T=C[t,st,s^2*t,c]`; one unchanged pair `P,Q in I` with
`J_(s,t)(P,Q)=kappa in C*`; and

```text
in_t(P)=alpha*(r*t^d)^h,  in_t(Q)=beta*(r*t^d)^k,
p=dh, q=dk, gcd(h,k)=1, h,k>=2, deg_s(r)<=3d.
```

Put `lambda=beta^h/alpha^k`, `L=hk-h-k`, and
`w=dL+2` (the `delta=1` case). Strict degree gives
`D=dhk-w=d(h+k)-2 >= 1`. The input reviewed ODE is used as a necessary
first-correction identity only. No root-shape addendum, chart admission, other
chart, or source-wide transfer is used.

**Result:** For this *same* `P,Q`, the full strict-case requirements are the
two polynomial identities below plus every displayed `I` row for `P` and
`Q`. The reviewed ODE, these exact rows, and the lower coefficients can be
coupled without truncating at finite order. I found no full-degree
contradiction and no exact pair. The first gap is solving or contradicting
this coupled polynomial system.

## Exact full-degree identities

Use the finite expansions, with zero padding,

```text
P=t^p A(s,z),  A=sum_(i=0)^p A_i(s)z^i,
Q=t^q B(s,z),  B=sum_(i=0)^q B_i(s)z^i,
W=Q^h-lambda*P^k=t^w G(s,z), G=sum_(i=0)^w G_i(s)z^i,
z=t^(-1).
```

Here `A_0=alpha*r^h`, `B_0=beta*r^k`; all `A_i,B_i,G_i` are polynomials
in `s`. The exact common-power relation, coefficient by coefficient, is

```text
B(z)^h-lambda*A(z)^k = z^D*G(z).                 (R)
```

Thus `[z^m](B^h-lambda A^k)=0` for every `0<=m<D`, and equals `G_(m-D)`
for every `D<=m<=dhk`; coefficients outside the polynomial degrees vanish.
This is the entire relation, not a finite jet.

The exact Jacobian identity `J(P,W)=h*kappa*Q^(h-1)` is

```text
A_s*(w*G-z*G_z) - (p*A-z*A_z)*G_s
       = h*kappa*z*B^(h-1).                       (J)
```

For every integer `m>=0`, its coefficient equation is

```text
E_m := sum_(i+j=m) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
     = h*kappa*[z^(m-1)]B^(h-1),                  (J_m)
```

where the right side is zero for `m=0` and coefficient indices below zero;
the finite polynomials make all sufficiently high rows identically zero.
In particular, `E_0=0` gives `(G_0^p/A_0^w)'=0`, and `J_1` gives the
reviewed forced ODE. Writing `Z=G_1/G_0-(w/p)A_1/A_0`, one gets

```text
2*S*Z' + S'*Z = eta != 0,
S=prod_i (s-a_i)^(2*m_i/d),
eta=-2*kappa*beta^(h-1)/(alpha*c0*d),
G_0=c0*r^L*S.
```

The notation `c0` here is a nonzero scalar, separate from chart coordinate
`c`. The divisibility conditions and `deg(S)<=6` are those of the reviewed
ODE result. `Z` is rational; no polynomiality assumption is made. Every
`J_m`, not only `J_0,J_1`, remains required.

## All literal membership rows for the same pair

Write the ordinary `t` coefficients as
`P=sum_(ell=0)^p a_ell(s)t^ell` and
`Q=sum_(ell=0)^q b_ell(s)t^ell`. Substitution into the fixed chart map gives
for each `0<=j<=p` and `0<=j<=q`, respectively,

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*a_ell(1/u) in C[u],
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*b_ell(1/u) in C[u].
```

These conditions are necessary and sufficient for `P,Q in I`; all rows are
imposed simultaneously on the coefficients already used in (R) and (J).
Because `W=Q^h-lambda*P^k` and `I` is a ring, `W in I` follows. If written
as separate redundant rows, with `W=sum_(ell=0)^w g_ell(s)t^ell`, they are

```text
H^W_j(u)=sum_(ell=j)^w (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*g_ell(1/u) in C[u], 0<=j<=w.
```

Here `g_ell` are the coefficients determined by the same `P,Q` identity,
not free variables. In particular, the top two rows imply the familiar
degree bounds, but those two rows alone are not substituted for the complete
membership system.

The map used is exact:
`F(1/u,u^3*c-u^2)=sum_j H_j(u)c^j`. Therefore this formulation imposes
literal `I` membership at every degree, not agreement of a bounded jet.

## ODE survivor control and exact first gap

Keep the reviewed ODE survivor `S=s^3(s-1)`, `Z=eta/s^2` as a control:
direct substitution satisfies `2*S*Z'+S'*Z=eta`. It is only a solution of
the first-correction ODE. It has not been shown to satisfy (R), all `J_m`,
or all `H_j`, and is not a counterexample or a full pair. The reviewed
non-survivor examples and residue exclusions likewise remain ODE controls.

The next proof obligation is to eliminate the remaining coefficients from
(R), every (J_m), and the full `H^P_j,H^Q_j` conditions under the single
unchanged pair. No contradiction follows merely from `J_1` or ODE residues;
conversely, a coefficient family surviving any finite prefix is not a
polynomial pair. This is the precise unresolved bridge.

## Provenance and scope boundary

- Base commit: `a3342a3e4f415bdecdd76a2ff0a1a4e62521eaea`.
- Reviewed strict-residual result SHA-256:
  `22bc4a8f53e8527ce1f03e51f457ff024066246e6080b2a30bfb592742f4fd8f`.
- Strict-residual Luna Low review SHA-256:
  `84fbe8e776543a0b09d466e500670616aee5f168674dfad0cd211a95cd431246`.
- Reviewed delta-one ODE result SHA-256:
  `0a3d5e988a40f5d8eeca7b6f467097855165b7cd6c42a97c37bb7d3fe924a560`.
- Independent ODE review SHA-256:
  `1bf43a61530a3e4d5befe2996284dafe6bd8f72cf73c0a84dd5c4a340a5084b6`.

No strict-degree exclusion, exact pair, source admission, `q_chart>1` transfer,
literal `C[P,Q]` integrality, target descent, universal source coverage, or
unrestricted JC2 conclusion is claimed. This artifact does not promote parent
proof state.
