# (2,3) residue on the complete same-pair system

26 September 2026. Consumer `W16_INTEGRALITY`. This is an exact scoped
reduction and block. It neither decides feasibility nor makes a source-pair
claim. It uses the existing second-layer valuation result and carries its
residue into every full-system identity and actual endpoint.

## Fixed carrier and second-layer coordinates

Keep the literal source frame and chart of the frozen strict-membership packet,
with one unchanged pair and the reviewed delta-one hypotheses. Fix `(h,k)=(2,3)`
and `d>=3`. Thus

```text
p=2d, q=3d, L=1, w=d+2, D=5d-2,
f=A0=alpha*r^2, b=B0=beta*r^3, g=G0=gamma*r*S,
S|r, S'/S=(2/d)r'/r, alpha*beta*gamma!=0, deg(r)<=3d.
```
All divisibility is in `C[s]`. Retain the ODE variable
`Z=G1/g-(w/p)A1/f`, and set `kappa!=0` as required by the source Jacobian.
The established second-layer valuation forces `A1=r*J`; with

```text
F=(w-1)/w*A1*Z + (w/p-1)/2*A1^2/f,
A2=-F+(r/S)*T,                         T in C[s],
```
this is exactly the polynomial `R2/J2` locus for this exponent pair. `F` is
polynomial under these hypotheses. No coefficient of `J`, `T`, `kappa`, or
any array endpoint is assumed nonzero. In particular, this slice is not
extended to `d=2` or reversed exponents.

The forced next coefficients are

```text
B1=(3/2)(b/f)A1,
G1=g*(Z+(w/p)A1/f),
B2=(3/2)(b/f)A2+(3/8)(b/f^2)A1^2,
G2=(w/p)(g/f)A2+(w-1)/p*(g/f)A1*Z
   +(w/p)(w/p-1)/2*(g/f^2)A1^2+C*(g/S), C in C.
```
All are polynomial after the displayed substitutions. `C` remains a free
coefficient at this layer; it must obey the full power identity below.

## Uniform complete system to intersect with the residue

Keep the full finite arrays with zero padding,
`A=sum_(i=0)^p A_i z^i`, `B=sum_(i=0)^q B_i z^i`,
`G=sum_(i=0)^w G_i z^i`. The complete power system is the one polynomial
identity

```text
B^2-lambda*A^3 = z^(5d-2)*G.             (R)
```
It means equality of every coefficient, including zero coefficients and the
mandatory `G2=[z^(5d)](B^2-lambda*A^3)` equation. Thus the displayed second
layer formula does not make `G2` independent of the other array entries.

The complete Jacobian system is the one polynomial identity

```text
A_s*((d+2)*G-z*G_z) - (2d*A-z*A_z)*G_s
       = 2*kappa*z*B.                    (J)
```
Equivalently, for every `m>=0` through finite support,

```text
sum_(i+j=m) ((d+2-j)*A_i'*G_j-(2d-i)*A_i*G_j')
       = 2*kappa*[z^(m-1)]B.
```
No row is dropped, and zero `A_i`, `B_i`, `G_i`, or endpoint coefficients
remain admissible unless these equations themselves exclude them.

For literal source membership, put
`a_l=A_(p-l)`, `b_l=B_(q-l)` (ordinary `t` coefficients). Retain every
coefficient condition `H^P_j,H^Q_j in C[u]`:

```text
H^P_j(u)=sum_(l=j)^p (-1)^(l-j)*binom(l,j)*u^(2*l+j)*a_l(1/u), 0<=j<=p,
H^Q_j(u)=sum_(l=j)^q (-1)^(l-j)*binom(l,j)*u^(2*l+j)*b_l(1/u), 0<=j<=q.
```
These are the exact rows for the unchanged intersection ring. Their familiar
top-row degree caps may be used as consequences, but do not replace the full
membership test. `W=Q^2-lambda*P^3` is in the same ring because that ring is
closed under polynomial operations; its rows, if written, are determined by
(R), not new free variables.

Retain the two actual power endpoints and both actual Jacobian endpoints in
ordinary and array indices:

```text
kappa=a0'*b1-a1*b0',
g0=b0^2-lambda*a0^3,
G_w=B_q^2-lambda*A_p^3,
A_p'*G_(w-1)-A_(p-1)*G_w'=2*kappa*B_q,
kappa!=0.
```
Here `g0` is the ordinary `t^0` coefficient of `W` and `G_w` is the same
coefficient in array indexing; both power endpoint forms are retained. These
equations are explicit even though they follow from the corresponding full
identities. No endpoint variable is divided out.

## Exact outcome and next falsifier

The required intersection is now unambiguous: substitute `A1=rJ` and
`A2=-F+(r/S)T`, the four forced second coefficients, into (R), (J), every
`H^P_j,H^Q_j`, and the four endpoint conditions above, while keeping the
remaining finite array coefficients free and imposing `kappa!=0`. This is a
finite coefficient problem for each fixed `d` and fixed valid first-layer
data. It preserves the complete support and all literal source rows.

No elimination or feasible specialization of that system is supplied here.
Consequently this is neither a full-array exclusion nor an admissible-point
construction. A precise next falsifier is either (i) an exact elimination
certificate showing the constrained system has no solution for a specified
valid first-layer fiber (without localizing at any coefficient beyond the
stated `kappa!=0`), or (ii) a complete coefficient assignment satisfying
all displayed identities, all membership rows and actual endpoints on that
fiber. A universal claim additionally needs control uniform over the allowed
first-layer data and `d>=3`. The universal primitive for `J2` is not a
falsifier and is not repeated here.

## Verification and limits

The capsule's existing `verify.py` passes: 50 coefficient-linear-system module
controls; the `(2,3)` residue and `d=2` mutation controls; square, reversed,
constant-`r`, R2-dominance and two-cubic controls. Those checks validate the
finite arithmetic claims of that verifier, not feasibility or infeasibility
of the complete coupled system. Fresh independent Luna review is required
before any decisive mathematical promotion.
