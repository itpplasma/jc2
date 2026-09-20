# Luna review 172 — Koszul retained/missing blindness

Frozen Astra base: dfbf0b6f. **PASS WITH SCOPE.** No edits by the reviewer.

For coprime transverse \(h,d\), the source quotient
\(B/(h(P,Q),d(P,Q))\) is an Artinian complete intersection and
\[
df\wedge dg=J(h,d)(P,Q)\,dx\wedge dy.
\]
The Artinian normalizer quotient splits by Chinese remainder into retained
and missing closed-point factors:
\[
\bar T\simeq T_{\rm ret}\times T_{\rm miss},\qquad
B/(f,g)\simeq T_{\rm ret}.
\]
Therefore \(\beta_h(d)=\length(T_{\rm miss})\), with nilpotent/ramification
thickness included. At transverse reduced retained points,
\[
\langle a,b\rangle_{\rm ret}
=\operatorname{Tr}_{T_{\rm ret}}
\left(ab/J(h,d)(P,Q)\right)
\]
is nondegenerate. The source Koszul/residue construction factors through
the retained quotient and cannot see \(T_{\rm miss}\).

For nontransverse, singular or nonreduced slices, the length identity remains
but the simple residue formula requires conductor/different corrections.
Localized, HK, non-Keller, node/cusp and automorphism controls retain their
scoped roles.

**FIRST UNSUPPORTED IMPLICATION**
\[
\text{source Koszul/residue data detects }T_{\rm ret}
\Longrightarrow \beta_h(d)=0\text{ or }T_{\rm miss}=0.
\]

This is a central idea falsification with a useful survivor class, not a
source-global contradiction.
