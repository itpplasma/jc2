# Low-u content membership rows: exact reduction and remaining block

## Scope

Fix the same selected strict q-chart=1 pair from the package result, with
`P,Q in I=C[s,t] intersect C[u,c]`, `u=s^(-1)`, `c=s^3*t+s`,
`J(P,Q)=kappa in C*`, the full power identity, and every coefficient row of
the Jacobian. Let `V_P,V_Q` be the disjoint content-root sets and
`Pi_P,Pi_Q` their squarefree products. This note computes every prescribed
low-u coefficient row after factoring the joint fibre divisors. It does not
solve those rows together with the full power/Jacobian system.

## Exact formula for the rows

For `F=sum_(m=0)^M f_m(s)t^m`, the coefficient of `c^j` in
`F(1/u,(c-1/u)u^3)` is

```text
H_j^F(u) = sum_(m=j)^M (-1)^(m-j) binom(m,j) u^(2*m+j) f_m(1/u).
```
Thus `F in I` iff each `H_j^F` has no negative powers of `u`.

Set

```text
U_P=Pi_P^2 Pi_Q,   kappa_P=deg(U_P)=2|V_P|+|V_Q|,
U_Q=Pi_P Pi_Q^2,   kappa_Q=deg(U_Q)=|V_P|+2|V_Q|.
```
The joint fibre divisibilities say `U_P | P_m` and `U_Q | Q_m` for every
`m>=2`. Write `P_m=U_P*Ptilde_m` and `Q_m=U_Q*Qtilde_m` for these indices.
For each `2<=j<=p`, respectively `2<=j<=q`, all terms in the corresponding
coefficient row are factored, so

```text
H_j^P(u)=U_P(1/u)*Htilde_j^P(u),
Htilde_j^P(u)=sum_(m=j)^p (-1)^(m-j) binom(m,j) u^(2*m+j) Ptilde_m(1/u),
H_j^Q(u)=U_Q(1/u)*Htilde_j^Q(u),
Htilde_j^Q(u)=sum_(m=j)^q (-1)^(m-j) binom(m,j) u^(2*m+j) Qtilde_m(1/u).
```
Writing `U_P(1/u)=u^(-kappa_P) U_P^*(u)` with `U_P^*(0)=1` (and likewise
for Q), polynomiality is equivalent to the complete low-order systems

```text
[u^r] Htilde_j^P = 0   (2<=j<=p, 0<=r<kappa_P),
[u^r] Htilde_j^Q = 0   (2<=j<=q, 0<=r<kappa_Q).
```
In terms of quotient coefficients these rows are exactly

```text
sum_(m=j)^p (-1)^(m-j) binom(m,j)
  [s^(2*m+j-r)] Ptilde_m(s) = 0,
sum_(m=j)^q (-1)^(m-j) binom(m,j)
  [s^(2*m+j-r)] Qtilde_m(s) = 0,
```
for the same respective ranges of `j,r`. This keeps every membership row; no
finite low-row truncation was used. Rows for `j=0,1` are separate and are not
factored by the full `U_P,U_Q` because the exact fibre theorem only gives
`Pi_P | P_0`, `Pi_P^2 | P_1`, `Pi_Q | Q_0`, `Pi_Q^2 | Q_1`.

## What this establishes about the budget

In the strict branch `epsilon=w-d(hk-h-k)-1>=1`, each distinct content root
has `ord_a(r)*(epsilon+1)>=2d`. Since `deg_s(r)<=3d`,

```text
|V_P union V_Q| <= floor(3*(epsilon+1)/2),
```
and in the delta-one case this is at most three. The displayed H rows
constrain the high-degree coefficients of every quotient `Ptilde_m,
Qtilde_m`; they are not implied by the individual degree envelopes alone.
For the largest delta-one budget, `|V_P union V_Q|=3`, they impose up to
`kappa_P` or `kappa_Q` tail-cancellation equations in each row with index
`j>=2`.

However, those are equations in the still-unknown same-pair arrays. Their
compatibility with

```text
B^h-lambda*A^k=z^D*G,
E=A_s*(q*B-z*B_z)-(p*A-z*A_z)*B_s=kappa*z^N,
```
all polynomial-termination conditions, both endpoint rows, and the exceptional
`j=0,1` membership rows has not been eliminated. The equations above therefore
do not prove a sharper root budget, and they do not exhibit a full same-pair
array attaining the existing budget. In particular, coefficient count is not
an independence or rank argument.

At `Pi_P=Pi_Q=1`, `kappa_P=kappa_Q=0`; the low-u systems are empty, as required
for the no-content boundary. No content obstruction is inferred there.

## Disposition

**Precise block.** The exact simultaneous H-row equations are now explicit, but
the assigned discriminator remains unresolved: no uniform rank/valuation
argument proves that they sharpen the multiplicity budget, and no fully
terminated nonzero-J pair satisfying them at the budget is known. The next
mathematical bridge is to eliminate these equations with the full same-pair
power/Jacobian coefficient arrays (including `P_0,P_1,Q_0,Q_1`) or construct
one complete compatible array. Nothing here promotes the conditional chart
carrier, proves universal source coverage, or changes W16 status.

## Continuation audit: top rows and endpoint coupling

The only single-term factored membership rows are the top rows `j=p` and
`j=q`. They can be evaluated exactly without introducing quotient arrays.
Since `P_p=alpha*r^h` and `U_P | P_p`,
`deg(Ptilde_p)=h*deg(r)-kappa_P`; therefore

```text
ord_(u=0) Htilde_p^P = 3*p - h*deg(r) + kappa_P.
```

The required order `>=kappa_P` is exactly `h*deg(r)<=3*p`, or
`deg(r)<=3*d`. Likewise the Q top row reduces to `deg(r)<=3*d`. Thus these
two rows recover the already-known membership degree envelope and cannot
sharpen the content-root budget. This calculation remains valid for
nonempty content and becomes the ordinary top-row membership condition at
`Pi=1`.

The first potentially new factored row is `j=p-1` (or `q-1`): it mixes the
leading quotient tail with the otherwise free coefficient
`Ptilde_(p-1)` (respectively `Qtilde_(q-1)`). Its low-order equations alone
do not determine either term. The exact exceptional rows retain the form

```text
H_0^P = P_0(1/u) + sum_(m=1)^p (-1)^m u^(2*m) P_m(1/u),
H_1^P = u^3 P_1(1/u) + sum_(m=2)^p (-1)^(m-1)*m*u^(2*m+1) P_m(1/u),
```

with analogous Q formulas. Here only `Pi_P | P_0` and
`Pi_P^2 | P_1` are available; replacing these rows by divisibility by
`U_P` would be invalid. Their coupling to the factored rows is through the
full power/Jacobian arrays and the endpoint residues at content roots. No
coefficient-independence claim follows from their count. I did not find a
valid elimination of that coupled system or a terminated array attaining
the budget.

**Continuation disposition: precise block remains.** The top-row reduction
is an exact narrowing of the assigned discriminator: any sharper result
must use at least one non-top H row together with the nonlinear same-pair
identities or endpoint data. The next falsifier is an exact elimination of
the `j=p-1,q-1` rows against those identities (preserving the separate
`j=0,1` rows), or a complete terminated array satisfying the whole system
at the budget. No verifier or independent review was run for this capsule;
the conclusions here are direct coefficient computations only.
