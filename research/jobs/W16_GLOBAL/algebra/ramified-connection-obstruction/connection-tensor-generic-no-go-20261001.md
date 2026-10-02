# Generic multiplication connection gives no ramification obstruction

1 October 2026. Scoped no-go for the proposed connection/tensor mechanism;
W16_SCOPE_ASSEMBLY, U3. This does not settle the broader source-global claim.

## Claim and scope

Let an actual Keller source be $R=\mathbb C[P,Q]\subset S=\mathbb C[x,y]$,
with $J(P,Q)=\kappa\ne0$, $K=\operatorname{Frac}(R)$, and
$L=\operatorname{Frac}(S)$. The finite extension $L/K$ is separable.
The derivations $\partial_P,\partial_Q$ on $K$ commute and have unique
extensions $D_P,D_Q$ to $L$. For the generic $K$-vector space $L$,
these extensions define a flat connection that preserves the multiplication
tensor and its unit. This holds for every finite separable extension, hence
also at every actual normalization degree and without any restriction on the
source coefficients.

Consequently, an incompatibility deduced only from the two extended field
derivations and the multiplication tensor is impossible: their compatibility
is automatic. Any useful obstruction must additionally prove a source-forced
integral lattice or other extension condition at the ramified divisors.
This result does not say that such a lattice cannot yield an obstruction.

## Proof

Because $J(P,Q)=\kappa$, the source derivations are
\[
 D_P=\kappa^{-1}(Q_y\partial_x-Q_x\partial_y),\qquad
 D_Q=\kappa^{-1}(-P_y\partial_x+P_x\partial_y).
\]
They preserve $S$, commute, and restrict to $\partial_P,\partial_Q$ on
$R$. Since $L/K$ is finite separable, each derivation of $K$ has a unique
extension to $L$. The commutator of the two extensions extends the zero
commutator on $K$, so uniqueness gives $[D_P,D_Q]=0$ on $L$.

Choose any $K$-basis $e_1,\ldots,e_\mu$ of $L$, write
\(e_i e_j=\sum_k c_{ij}^k e_k\), and define connection matrices by
\(D_a(e_i)=\sum_k \Gamma_{a,i}^k e_k\) for $a=P,Q$. Applying $D_a$ to
the product equation gives
\[
 \partial_a c_{ij}^k+\sum_\ell c_{ij}^\ell\Gamma_{a,\ell}^k
 =\sum_\ell\Gamma_{a,i}^\ell c_{\ell j}^k
  +\sum_\ell\Gamma_{a,j}^\ell c_{i\ell}^k.
\]
This is exactly horizontality of the multiplication tensor. Since $D_a(1)=0$,
the unit is horizontal as well. Commutation already proved gives flatness.
These identities hold in every chosen basis and require no equations specific
to a Keller source beyond separability.

The generic construction is meromorphic with respect to an integral basis
near ramification. It does not imply $D_a(A)\subseteq A$, even though
$A\subset S$ and $D_a(S)\subseteq S$: membership in $A$ is a separate
integrality condition over $R$. Thus it supplies no regular extension over
the actual normalization.

## Quantified accounting and first falsifier

Before: the capsule asks whether the two exact-target derivations, their
meromorphic connection, and the multiplication tensor conflict with extension
to the original polynomial source, uniformly over finite normalization
degrees and ramified divisors.

After: the generic-field part is ruled out uniformly: every finite separable
extension has the flat multiplication-compatible connection above. No source
quantifier or universal obligation is removed for the integral-extension
problem. The actual field map remains
\(\mathbb C(P,Q)=K\subset L=\mathbb C(x,y)\), with the same literal
\(R\subset S\); this argument neither replaces $A$ by a chart ring nor
identifies $K$ with a cover field.

First falsifier for any stronger inference: exhibit a proof that the extended
derivations preserve a named finite $A$-lattice (or another specified
source-forced integral object) at a ramified divisor. Regularity cannot simply
be assumed. In particular, the reviewed no-go for a finite $R$-module
containing $1/x$ and stable under both exact-J derivations rules out that
candidate lattice. The all-degree norm identity
\(N'=\Delta T/h\) retains the full cofactor tensor but supplies neither this
lattice nor a selector for general mixed coefficients.

Review status: author argument only; independent review pending. This is a
scoped mechanism no-go, not a theorem that no other global obstruction exists.
