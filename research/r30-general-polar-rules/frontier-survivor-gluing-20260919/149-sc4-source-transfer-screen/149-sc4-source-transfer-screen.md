# SC-4 source-transfer screen: two exact failure mechanisms

19 September 2026. This Luna discovery note records the first unsupported
bridges encountered when trying to transfer the SC-3 target tube cycle to an
actual polynomial-plane source. It is a negative route screen, not a JC2
obstruction or a source-uniform theorem.

## Target claim tested

For a polynomial Keller map \(F:\mathbb A^2\to\mathbb A^2\), a nonzero target
tube class around a smooth end of a missing divisor should produce a canonical
nonzero source cycle or source-boundary relation. The target tube lives in the
target complement, while the source map need not be proper over that tube.

## Failure 1: local etaleness does not give a closed lift

The map

\[
G(x,y)=(x^2,y),\qquad J(G)=2x,
\]

is finite etale over \(u\ne0\). A target meridian
\(u=\varepsilon e^{i\theta}\) lifts as
\(x=\sqrt\varepsilon e^{i\theta/2}\), which changes sheet after one turn;
only the doubled meridian closes. Thus even finite-over-complement data needs
explicit sheet and ramification bookkeeping. For a genuinely nonproper Keller
map, the weaker implication

\[
\text{etale}\Longrightarrow\text{proper/covering over the whole tube}
\]

is unsupported: a local inverse can run to infinity or change sheet before it
closes. The Kulikov control in packet 07 is a direct warning that a connected
degree-three etale map to the simply connected plane need not be finite, since
the source is not \(\mathbb A^2\).

## Failure 2: a complement cycle dies after filling the plane

Even if a lift exists in a source complement, it need not survive in the whole
source. For the triangular automorphism

\[
T(x,y)=(x,y+x^2),\qquad J(T)=1,
\]

take the smooth target divisor \(D=\{uv=1\}\cong\mathbb C^\times\). A normal
tube over its unit circle is a nonzero class in the complement, and \(T^{-1}\)
transfers it perfectly to the source complement. But the tube is the boundary
of its normal disk bundle after the deleted divisor is filled, so its image in
\(H_2(\mathbb A^2)\) is zero. A complement-level transfer therefore does not
produce a nonzero whole-plane source class or a source-at-infinity relation.

The localized map

\[
L(x,y)=(x,xy),\qquad J(L)=x,
\]

is an isomorphism over \(x\ne0\) and transfers the same local tube data while
being globally nonproper. It is a control against using local tube
correspondence as a source-plane theorem.

## Only valid scoped adapter identified

If one separately assumes that \(F\) is proper over a chosen tubular
neighborhood, finite etale off a named source divisor, and extends to specified
compactifications with a source boundary component mapping to the target
divisor, then the compact preimage is a union of source tube cycles and

\[
F_*[\widetilde\tau_j]=m_j[\tau_D].
\]

This remains a complement-level statement. A source-boundary contradiction
requires, in addition, a source-faithful compactification/dual-graph map and a
nonbounding certificate. None of those hypotheses is supplied by SC-3 or by
the generic Keller identity.

## Result and reassignment

Two distinct approaches therefore reach the same first gap: the missing
properness/compactification-and-filling adapter. Do not identify the target
normalization graph with the source boundary, and do not infer a source-plane
class from a target tube alone. SC-4 remains OPEN and should move only with a
new source-faithful boundary input.

The executable checker records the exact Jacobian, inverse, smooth-divisor and
localized-isomorphism controls. It does not attempt to formalize the
topological tube or filling statements.
