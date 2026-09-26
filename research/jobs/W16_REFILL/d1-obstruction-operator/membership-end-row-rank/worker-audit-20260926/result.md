# Independent audit: full-array linear reduction and its remaining discriminator

26 September 2026. **SCOPED AUDIT / PRECISE BLOCK.** Consumer W16_INTEGRALITY; unchanged marked source ring
`I=C[s,t] intersect C[u,c]`, `u=1/s`, `c=s+s^3*t`. This audit concerns the q=1 source system in the dispatched capsule. It makes no q>1 or source-to-cover transfer and no W16/JC2 conclusion.

## Findings

The all-support converse and endpoint reduction in the frozen result are algebraically consistent under its stated hypotheses `p=dh>=3`, `q=dk`, `hq=kp`, nonzero `A0=alpha*r^h`, `B0=beta*r^k`, and `lambda=beta^h/alpha^k`. In particular they retain the entire same pair and both actual Jacobian coefficients; no generic pivot or fibrewise division is needed.

Put `A=z^p P(s,1/z)`, `B=z^q Q(s,1/z)`, and `N=h*A*B_z-k*B*A_z`. Direct differentiation gives

```text
U_P(Q)=h*P*Q_t-k*P_t*Q = -t^(p+q-2) N(s,1/t).
```

The leading term of `N` cancels because `hq=kp`, so `deg_z N<=p+q-2=:D`. Also

```text
(B^h/A^k)'/(B^h/A^k) = N/(A*B),
(B^h/A^k)(0)=lambda.
```

Since `A,B` are units at `z=0` and the characteristic is zero, `ord_z(N)>=D-1` is equivalent to `B^h-lambda*A^k=O(z^D)`. These are respectively `deg_t U_P(Q)<=1` and `deg_t(Q^h-lambda*P^k)<=p+q-2` after undoing the leading power. The first coefficient is

```text
B0^(h-1) * [t]U_P(Q) = -D*A0*[t^w](Q^h-lambda*P^k),
w=dhk-D.
```

This checks the sign and exponent in the unique leading-W coefficient relation. The identity is over the polynomial fraction field only as a derivation; the resulting equalities are polynomial identities and do not remove any roots of `r`.

Once the complete power-support condition holds, `J(P,Q)=K_P(Q)` has `t`-degree at most one: from `J(P,W)=h*Q^(h-1)*J(P,Q)` and `deg_t J(P,W)<=p+w-1`, polynomial cancellation yields `deg_t J(P,Q)<=p+w-1-q(h-1)=1`. Its constant and linear coefficients are exactly

```text
C0=a0'*b1-a1*b0',
C1=2*a0'*b2+a1'*b1-a1*b1'-2*a2*b0'.
```

Thus `C0=kappa!=0` and `C1=0` are necessary and sufficient for the full constant nonzero Jacobian, including both endpoint equations. This is an exact converse only together with the full power-support and literal membership hypotheses.

The membership basis `E_(j,ell)=c^a*s^b*t^(j-a)` (`ell=3a+b`, `0<=ell<=3j`) has distinct leading coefficients `s^ell*t^j`. Descending in `t` shows that every element of `I_N` has a unique such expansion, provided the stated literal top coefficient bound `deg_s [t^j]F<=3j` is applied at each residual degree. Therefore fixing `B0` leaves exactly the affine space `Qlead+I_(q-1)`. For `F` of `t`-degree `j<=q-1`, the leading coefficient of `U_P(F)` is `h*(j-q)*A0*[t^j]F` at degree `p+j-1`. It is nonzero for a nonzero leading coefficient and lies in the retained high part (`p+j-1>=2`). Hence the projected map is injective for every permitted `P`, including repeated roots and proper powers. This proves uniqueness of a compatible Q for fixed P; it does not prove that one exists or that its Jacobian is zero.

## Pivot patches and unresolved point

For the affine equations (5), the full-column-rank claim is also valid: a homogeneous solution first has `x=0` from the high-U block, then `tau=0` from the `[t]U-tau*S` row, then `kappa=0` from `C0-kappa`. This argument uses `S` as a nonzero polynomial, not pointwise nonvanishing. Consequently every parameter specialization in scope has at least one nonzero maximal minor. On each such minor patch, consistency is exactly vanishing of the augmented `(m+1)`-minors; Cramer's numerators give the exact `tau!=0`, `kappa!=0` conditions. Taking the union over every maximal-minor patch retains pivot zero loci. This is a correct finite decision formulation for each fixed degree/profile.

The task's requested discriminator is not established by that formulation. No all-patch augmented-minor elimination as the full `P` array varies, and no identity forcing the unique `kappa` numerator to vanish, is present in the evidence. Full column rank only gives uniqueness of Q. The exact controls in `verify.py` are d=2 examples (outside the source residual `d>=3` slice) with zero Jacobian; they check finite identities and rank, not the open feasibility condition `tau*kappa!=0` for the actual residual profiles. The corrected square-resonance finite prefixes through `R2/J2` likewise do not settle the complete arrays.

**Precise block:** for each retained q=1 source profile, prove that every parameter point satisfying the exact leading-coefficient and prior necessary constraints lies outside the open consistency set on every maximal-minor patch, or exhibit one point in that set. The current result does neither. No universal exclusion or compatible Keller pair follows.

## Source paths checked

- `research/jobs/W16_REFILL/d1-obstruction-operator/membership-end-row-rank/astra-xhigh-20260926T013522Z/result.md`
- `research/jobs/W16_REFILL/d1-obstruction-operator/membership-end-row-rank/astra-xhigh-20260926T013522Z/verify.py` (executed; bounded finite controls pass)
- `research/jobs/W16/delta-one-survivor-lifts/square-resonance/continuation-full-array-20260925/result.md`
- `research/jobs/W16/delta-one-survivor-lifts/square-resonance/continuation-j2-aligned-20260925/result.md`
