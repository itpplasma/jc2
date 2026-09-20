# Luna review: noncyclic trigonal peripheral control

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

Reviewed author packet:
`research/unblock-round-20260920/boundary-torsion/07-astra-noncyclic-degree3.md`.

## Passed calculation

For

\[
D:\quad v^3-3u^2v-u^4-u^2=0,
\qquad (u,v)=(t^3,t^4+t^2),
\]

the discriminant is \(-27u^4(u^2-1)^2\), with the stated cusp, two nodes,
and one place at infinity.  After the index-two base change the marked braid
factors are

\[
\beta_+=A^2,\qquad \beta_-=B^2,\qquad \beta_0=(AB)^2.
\]

They are genuinely noncyclic.  With the stated right-to-left Artin action,
the affine van Kampen quotient gives

\[
G=F_3/\langle\!\langle A^2(g)g^{-1},B^2(g)g^{-1},
(AB)^2(g)g^{-1}\rangle\!\rangle\cong\mathbb Z,
\]

with all three meridians mapping to one generator \(m\).  The affine
calculation does not impose a projective infinity filling; the infinity-line
meridian has image \(m^{-4}\), consistently with the degree-four pole.
The horizontal peripheral loops have zero image, so the actual peripheral
image is also \(\langle m\rangle=G\).  The Kummer cover
\(w^\mu=f(u,v)\) is a valid non-\(\mathbb A^2\) control with full-cycle
meridian monodromy and no retained sheet.

## Scoped source consequence

If this curve is the **complete** nonproper divisor of a polynomial Keller map
of covering degree \(\mu>1\), transitivity makes \(m\) a full \(\mu\)-cycle.
No sheet is then fixed by the target meridian.  But a nonconstant
\(f(P,Q)\) has a curve component, and quasi-finiteness prevents its
contraction, supplying a retained sheet.  Hence this exact complete divisor
cannot occur for such a map.  This is a genuine all-degree exclusion for the
displayed marked divisor (and target-polynomial images), not a JC2 proof.

## Scope boundary

The review does not establish that an arbitrary nonproper divisor has this
marked presentation, cyclic complement, or no-retained-fixed-sheet property.
It also does not treat this curve as one component of a larger nonproper set,
or replace the source-faithful target-to-peripheral adapter required by C.
Node/cusp longitude representatives and the base-change path marking remain
finite replay tasks, although their images are forced by \(G\cong\mathbb Z\).

**First unsupported implication:** an arbitrary polynomial Keller nonproper
divisor admits a complete marked peripheral presentation yielding the same
retained-sheet contradiction.

## Finite replay tasks

1. Reconstruct the index-two marking and braid-product ordering.
2. Recompute the Artin quotient and meridian labels.
3. Replay cusp/node longitude representatives and the \(m^{-4}\) infinity image.
4. Check the retained-sheet argument only under the complete-divisor
   hypothesis.

Two fresh Luna reviews independently returned PASS-WITH-SCOPE with these
same boundaries; no universal topology adapter is promoted.
