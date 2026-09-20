# Koszul/residue blindness to the missing Artin factor

20 September 2026. **INDEPENDENT-PASS WITH SCOPE.** This is a negative
control for beta-only residue arguments; it does not prove beta-zero or JC2.

Let \(f=h(P,Q)\), \(g=d(P,Q)\), where \(h,d\in A=\mathbf C[P,Q]\) are
coprime and the target slice is finite and transverse. Then

\[
df\wedge dg=J(h,d)(P,Q)\,dx\wedge dy. \tag{Kz1}
\]

Quasi-finiteness makes \(B/(f,g)\) Artinian, and the source quotient is a
complete intersection. The finite normalizer quotient
\(\bar T=\bar B/(h,d)\bar B\) is also Artinian. Chinese remainder, after
partitioning its closed points according to \(X\) and
\(\bar X\setminus X\), gives

\[
\bar T\simeq T_{\rm ret}\times T_{\rm miss},
\qquad
B/(f,g)\simeq T_{\rm ret}. \tag{Kz2}
\]

Consequently

\[
\length(T_{\rm miss})=\beta_h(d), \tag{Kz3}
\]

including ramification and nilpotent thickness. On a transverse reduced
slice the retained algebra has the nondegenerate source residue pairing

\[
\langle a,b\rangle_{\rm ret}
=\operatorname{Tr}_{T_{\rm ret}}
\!\left(\frac{ab}{J(h,d)(P,Q)}\right), \tag{Kz4}
\]

because the denominator is a unit at retained points. The source Koszul
construction factors through \(B/(f,g)=T_{\rm ret}\), so it has no component
on \(T_{\rm miss}\). A separate finite-normalizer duality may exist, but it
is not supplied by the source pairing.

## Scope and controls

For singular, nontransverse or nonreduced slices, (Kz4) needs local
conductor/different corrections; (Kz3) remains a length statement. The
localized Jacobian-one control has the same blindness but violates the
polynomial-plane/constant-unit hypotheses. HK requires an added transverse
parameter. Non-Keller \(P=x,Q=xy\) can have an infinite source quotient.
Nodes, cusps, unibranch branches, missing ramification, conductor points and
infinity require their own normalization records; automorphisms have
\(T_{\rm miss}=0\).

## FIRST UNSUPPORTED IMPLICATION

\[
\boxed{
\text{source Koszul/residue data detects }T_{\rm ret}
\Longrightarrow
\beta_h(d)=0\text{ or }T_{\rm miss}=0.
}
\]

Thus the whole beta-only Koszul/residue route is falsified as a terminal
bridge. Any remaining proof must act on the global boundary module,
conductor/infinity realization, or source-labelled transport.
