# Singleton (q=1,e\ge3): source-specific discriminator remains open

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`.

**Disposition: precise block.** The marked divisor classes and canonical class do not exclude the actual singleton branch. The known full finite-normalization family defeats a class-only argument, but fails the constant-Jacobian hypothesis on the source plane. I find no actual-source implication making (K_Y) primitive from (C_0) primitive, and no uniform exclusion of the complete (q=1,e\ge3) arrays.

## Fixed actual-source scope

Keep one unchanged pair (P,Q\in\mathbb C[x,y]) with (J(P,Q)=\kappa\in\mathbb C^*\), its literal (R=\mathbb C[P,Q]\), (L=\mathbb C(x,y)), and the integral closure (A\subset L) of (R). Let (Y=\operatorname{Spec}(A)), (X=\operatorname{Spec}(\mathbb C[x,y])\), and assume (Y\setminus X=M) is the complete singleton complement. In the admitted chart suppose the actual parameters are (q=1,e\ge3), and put (n=e+1\ge4). No auxiliary Kummer field or different source pair is substituted.

The actual divisor ledger is

```text
Cl(Y)=Z[M],     [C0]=q[M]=[M],     [K_Y]=(e-1)[M]=(n-2)[M].
```

Here (C_0) is the retained closure of the source line (x=0). Thus ([C_0]) is primitive while ([K_Y]) is not. This is consistent with the class identities themselves and does not imply a contradiction.

## Full hostile-family discriminator

For each (n\ge4), the reviewed control uses the literal pair

```text
P_n=y,       Q_n=x^n*y+x,
R_n=C[P_n,Q_n],       L_n=C(x,y).
```
Its finite normalization is the smooth surface glued from the complete charts

```text
U=Spec C[x,y],                 c=x^n*y+x,
V=Spec C[u,c],                  y=u^n*c-u^(n-1),
U intersect V: x=1/u.
```
The full complement is (M=(u=0)\simeq\mathbb A^1_c); projection to the literal target is finite of degree (n), so this is the normalization in (L_n), not a cover-field model. The source (x)-fibration has (q=1,e=n-1), and the complete divisors give

```text
[C0]=[M],     [K_Y]=(n-2)[M].
```
The omitted interior different is the actual curve

```text
H=(n*x^(n-1)*y+1=0) in X,
div_Y(dP_n wedge dQ_n)=(n-2)M+H,       [H]=0.
```
Crucially, the unchanged source Jacobian is

```text
J(P_n,Q_n)=-(n*x^(n-1)*y+1),
```
which is nonconstant. Therefore this complete family proves that class data alone—even retaining the entire finite normalization and its zero-class interior different—cannot distinguish the branch, but it is not a Keller-source counterexample and cannot replace the actual (J=\kappa\) condition. The frozen independent review confirms this scope and does not claim a singleton Keller exclusion.

## Actual coefficient system not eliminated

For a candidate actual source in the stated branch, the normalized chart retains

```text
c=s^n*t+beta(s),  u=s^(-1),
beta(s)=sum_(1<=k<=n-2) beta_k*s^k,
P=sum_(i=0)^p A_i(s)*t^i,   Q=sum_(j=0)^q B_j(s)*t^j.
```

Every literal source membership row remains required, for all ℓ:

```text
sum_(i=ell)^p binom(i,ell)*A_i(s)*s^(-ni)*(-beta(s))^(i-ell) in C[s^(-1)],
```
with the complete analogous list for (Q), including both endpoints. On these same arrays the full Jacobian system is

```text
J_m=sum_(i+j=m+1)(j*A_i'(s)*B_j(s)-i*A_i(s)*B_j'(s)),
J_0=kappa!=0,   J_m=0 (1<=m<=p+q-1).
```
The known top-row reduction gives a common leading factor but only a degree bound growing with (n); it does not uniformly eliminate the lower membership, endpoint, and exact-J rows. I have no complete compatible actual-source array and no uniform incompatibility proof.

**Reopening condition:** prove, on the same unchanged Keller pair and actual normalization, that the full different cannot be supported only on (M) in this branch (or prove the stated primitivity implication), while distinguishing the full family above despite ([H]=0); alternatively eliminate the complete same-array system uniformly in admitted (n,\beta). This is a scoped block, not a theorem or promotion claim. No conclusion about (r\ge2) follows.

Inputs: dispatched job packet; `continuation-single-prime-codex-luna-20260926/result.md`; `continuation-q1-ege3-discriminator-block-codex-20260926/result.md`; `astra-xhigh-20260926T013522Z/result.md`; and its frozen independent review. No new independent review is claimed.
