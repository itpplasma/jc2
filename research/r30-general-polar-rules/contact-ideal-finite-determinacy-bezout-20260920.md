# Simple-branch contact finite determinacy by Bézout

20 September 2026. **DISCOVER / EXACT-COMPUTATION-SCOPED.** This packet
repairs the false shortcut recorded in the post-resonance contact-ideal
falsifier. It proves a degree-dependent statement for a simple critical
branch. It does not prove the native source adapter, a uniform q3 theorem, or
JC2.

## Statement

Let \(K\) be a characteristic-zero field and let

\[
 \Psi(s,v)\in K[s,v],\qquad
 F=\partial_v\Psi,\qquad
 G=M\Psi-s\partial_s\Psi,
\]

with \(M\in\mathbb Z_{\ge0}\). Put \(d=\deg \Psi\), and let
\(\hat F,\hat H\) denote total-degree homogenizations in
\(K[s,v,z]\). Suppose \(F=0\) has a formal branch
\(v=\gamma(s)\in K[[s]]\) through \(\gamma(0)=\alpha\) with
\(F_v(0,\alpha)\ne0\). Define

\[
 \phi(s)=\Psi(s,\gamma(s)),\qquad
 g(s)=G(s,\gamma(s)),qquad
 B=(d-1)\max(d,M).
\]

If \(\operatorname{ord}_s g>B\), then the projective curves
\(\widehat F=0\) and \(\widehat H=0\) have a common component for
\[
 H(s,v)=\Psi(s,v)-c s^M,
\]
where \(c=[s^M]\phi\) when \(M\le B\), and \(c=0\) when \(M>B\).
The same conclusion holds when \(g\equiv0\), with the usual convention
\(\operatorname{ord}(0)=\infty\).

This is deliberately a projective conclusion. A common component may lie at
infinity, so converting it into an affine common-polar component requires a
separate infinity audit.

## Proof

The Euler identity along the critical branch is exact:

\[
 g=M\phi-s\phi',
 \qquad [s^n]g=(M-n)[s^n]\phi.                 \tag{1}
\]

If \(\operatorname{ord}g>B\), then (1) gives
\(\phi-cs^M=O(s^{B+1})\): all coefficients through order \(B\) vanish
except the unconstrained resonant coefficient at \(n=M\), which is absorbed
by \(c s^M\). Consequently

\[
 H(s,\gamma(s))=O(s^{B+1}).                    \tag{2}
\]

Because \(F_v(0,\alpha)\ne0\), the branch is a smooth local component of
\(F=0\), and the local intersection multiplicity satisfies

\[
 I_{(0,\alpha)}(F,H)=\operatorname{ord}_s H(s,\gamma(s))>B. \tag{3}
\]

If \(\widehat F\) and \(\widehat H\) had no common projective component,
Bézout would give

\[
 I_{(0,\alpha)}(F,H)
 \le \deg(F)\deg(H)
 \le (d-1)\max(d,M)=B,
\]

contradicting (3). Therefore they have a common projective component.
The argument never divides by (M-n) at the Euler resonance, and it does
not assume that the higher critical branches are finite or simple.

## Relation to the failed saturation shortcut

For
\(\Psi=v^2+s^4(1+cv)\), \(M=4\), the critical branch is
\(\gamma=-cs^4/2\) and \(g=c^2s^8\). Here \(d=5\), \(B=20\), so the
post-resonance falsifier correctly lies below the Bézout threshold. It does
not contradict this theorem. For \(\Psi=v^2+s^4\), \(g\equiv0\), and the
resonant shadow \(H=\Psi-s^4=v^2\) shares the component \(v=0\) with
\(F=2v\), exactly as predicted.

## First remaining implication

To use the lemma for JC2 one would still need all of the following:

1. a literal simple branch in the actual native source chart;
2. a contact order exceeding (B), not merely exceeding the global polar
   budget; and
3. an argument excluding projective components supported at infinity or
   converting the component into the forbidden affine polar common factor.

Ramified \(m\ge3\) branches, arbitrary terminal \(A(v)\), source transport,
and the unrestricted Keller conclusion remain outside this packet.

## Verification

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/check_contact_ideal_finite_determinacy_bezout.py
```

The checker verifies the Euler coefficient relation, the two finite-contact
examples, the exact branch orders, the Bézout degree bounds, and the common
component in the identically resonant example. It is a control for the stated
finite theorem, not a proof by finite sampling.
