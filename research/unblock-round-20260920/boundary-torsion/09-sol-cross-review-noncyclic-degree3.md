# Sol cross-model review: noncyclic trigonal control

20 September 2026. **PASS-WITH-EXACT-SCOPE.**

Sol independently replayed the marked root motion, the index-two base change,
the Artin quotient, affine infinity, peripheral image, and retained-sheet
argument for

\[
D:\quad v^3-3u^2v-u^4-u^2=0.
\]

The common marking gives \(A^2,B^2,(AB)^2\), with noncyclic braid factors.
The affine quotient is \(G\cong\mathbb Z\) with all meridians equal.  The
degree-four infinity-line meridian maps to \(m^{-4}\); no projective filling
relation is introduced.  Principal-function horizontal peripheral loops have
zero winding, so the actual peripheral image is \(\Gamma_D=G\).

Under the explicit hypothesis that \(D\) is the complete nonproper divisor,
a connected degree-\(\mu>1\) Keller complement cover is transitive, hence
\(m\) acts as a full \(\mu\)-cycle and has no fixed sheet.  The nonconstant
polynomial \(f(P,Q)\) has a noncontracted curve component, which supplies a
retained sheet; this contradicts the full-cycle action.

The first unsupported extrapolation is unchanged: an arbitrary nonproper
divisor, or one component of a larger divisor, need not have this cyclic
marked complement or peripheral image.  Adding another component changes the
complement group and the retained-sheet argument.  No universal
target-to-peripheral adapter is established.

Finite replay: numerically track root paths and signs, mutate away the cusp
relations to check noncyclicity, compute the degree-four infinity winding,
and add a second deleted component to verify that the scoped argument no
longer applies.
