# Source support does not give a uniform filtered-degree bound

26 September 2026. **PRECISE BLOCK; no degree exclusion.** On the unchanged
m=9 source, the endpoint equations force a first-layer restriction, and the
constant coefficient forces the already known floor \(d\ge d_0+18\). The
full endpoint/normalizer data presently give no universal incompatibility and
no bound on the support or filtered degree of the first layer.

Let \(p=P(x,0),q=Q(x,0)\), \(A=\mathbb C[p,q]\), and let \(E_0\) be the
constant coefficient of the primitive eliminant. Retain the complete finite
normalizer residual in
\[
 E_0=c\ell g_0^3g_1^3R,\qquad H=E_0/\ell=cg_0^3g_1^3R.
\]
The exact source Jacobian gives \(p'Q_y(x,0)-P_y(x,0)q'=1\), hence
\(\gcd(p',q')=1\). With \(\ell(p,q)=0\), there is a polynomial \(\lambda\)
such that
\[
 (\ell_U(p,q),\ell_V(p,q))=\lambda(q',-p').
\]
The primitive-eliminant gradient identity then gives the exact necessary
condition
\[
 E_1(p,q)=\lambda H(p,q).
\]
This retains every finite prime in \(R\); it does not supply its coefficients
or a bound on its support. The reviewed conductor identity says
\((A:\mathbb C[x])=\lambda\mathbb C[x]\), so \(\lambda H(p,q)\in A\) is
automatic. It says nothing about membership in
\(A_{\le d}=\operatorname{span}\{p^iq^j:i+j\le d\}\).

## Support/termination check

For an individual source pair, every Laurent or polynomial support is finite.
The exact all-layer Jacobian convolution and its source-cone inequalities are
just coefficient form of \(J(P,Q)=1\); they impose no pair-independent
support ceiling. The finite-jet families have supports depending on the jet
order, so they give no termination argument for this exact pair. The constant
factor proves \(d\ge d_0+18\), but an upper bound on \(d\), or a contradiction
to the filtered equation, does not follow. In particular, no actual
same-source full residual \(R\) has been reduced to a bounded-degree span
test here.

## Exact open bridge and falsifier

The open graph edge is the \(\texttt{ROW8C_GEOM_CONSUMPTION}\) requirement
\[
 (\texttt{NORMALIZER_DIVISOR_BRIDGE}\ \land
 \texttt{source-specific-intersection-upper-bound})\quad\text{or}\quad
 \texttt{paired-fibre-source-obstruction-for-both-remaining-cases}.
\]
This capsule targets the missing first branch's source-specific upper bound.
The missing transfer bridge is from the one source's endpoint equation and
complete finite/infinity divisor ledger to either nonmembership of
\(\lambda H(p,q)\) in \(A_{\le d}\), or a uniform degree bound that conflicts
with the eliminant. Endpoint conductor membership transfers only to \(A\),
not to its degree filtration; finite support for each pair does not transfer
to a uniform bound over pairs.

A hostile same-source falsifier to any proposed filtered-degree exclusion is
an actual primitive target polynomial \(E_1(U,V)\), \(\deg E_1\le d\), on
the unchanged Keller pair, with
\(E_1(p,q)=\lambda c g_0(p,q)^3g_1(p,q)^3R(p,q)\), where \(R\) includes
all actual retained and missing finite primes and the complete normalizer, and
where the same source's infinity branches are included in the ledger. No
different pair at different orders, selected subset of primes, or target-only
ansatz is a falsifier.

For an explicit same-source instance, an independent behavioral oracle for
filtered membership is exact coefficient linear algebra in \(\mathbb C[x]\):
form columns for every \(p^iq^j\), \(i+j\le d\), and test whether the exact
coefficient vector of \(\lambda H(p,q)\) lies in their span. A separate exact
substitution check must verify the candidate \(E_1(p,q)\) equality. Such a
finite oracle decides an instance; it does not prove a uniform statement for
all admissible sources without a source-wide bound/elimination argument.

**Outcome:** precise block at degree-filtered membership/source-wide support.
No claim of incompatibility, no new inequality, and no m=7 transfer.
