# M2 nodal conductor saturation: every endpoint is simple and all curve-map ramification is spent there

20 September 2026. **AUTHOR-PROOF CONDITIONAL ON THE RECORDED COMPANION-SCHEME THEOREM; fresh independent review required.**
This continues M2 notes 180--183. It uses the same-source companion-scheme
formula proved in the earlier author packet
\`6caeab3a6a\` at exactly its stated scope. That packet is not silently promoted
to reviewed status here.

The new observation is an equality case: for an irreducible nodal target
component, retained-sheet existence and the exact conductor length meet with
the same numerical lower bound. Hence every inequality saturates.

## 1. Setup

Let
\[
X=\mathbf A^2\hookrightarrow Y\xrightarrow{\pi}\mathbf A^2
\]
be the actual finite normalizer of a hypothetical Keller source.

Let \(D\) be an irreducible component of the nonproper-value curve whose
only finite intrinsic singularities are ordinary nodes. Write
\[
\delta=\delta(D),
\]
so there are exactly \(\delta\) nodes and therefore exactly \(2\delta\)
marked points on
\[
D^\nu\simeq\mathbf A^1
\]
lying over them.

Let
\[
E\simeq\mathbf A^1\xrightarrow{\psi}D^\nu\simeq\mathbf A^1
\]
be one actual missing component over \(D\), and write \(f=\deg\psi\).

Let \(C^{(D)}\) denote the retained companion divisor for the individual
target equation of \(D\).

The companion-scheme theorem gives
\[
\boxed{
\operatorname{length}(E\cap C^{(D)})
  = f(2\delta-1)+1.
}                                                           \tag{1.1}
\]

Equivalently, if \(H_D(t)\) is the conductor polynomial on the normalization,
whose zero divisor is the sum of the \(2\delta\) node preimages, then the
scheme \(E\cap C^{(D)}\) is cut out on \(E\) by
\[
h_E(w)=\frac{H_D(\psi(w))}{\psi'(w)}
\]
up to a nonzero scalar. Formula (1.1) is its degree.

## 2. Every point over a node-normalization branch is an endpoint

Fix one of the \(2\delta\) normalization points \(a\in D^\nu\) lying over a
node \(p\in D\).

Every point
\[
q\in\psi^{-1}(a)\subset E
\]
lies above the finite multibranch target value \(p\). At the recorded
retained-sheet scope, the normalizer point \(q\) lies in the closure of a
retained source divisor.

At a smooth normalizer point, M2 note 180 excludes the retained divisor from
mapping to the same analytic branch as \(E\). It therefore maps to the other
node branch and is a component of the individual companion \(C^{(D)}\).
At a possible cyclic quotient point, the older companion-scheme theorem
already supplies the invariant-ideal version of the same conclusion.

Hence
\[
\boxed{
\psi^{-1}(S_D)\subseteq
\operatorname{Supp}(E\cap C^{(D)}),
}                                                           \tag{2.1}
\]
where \(S_D\subset D^\nu\) is the set of the \(2\delta\) conductor points.

## 3. Count the distinct preimages

For \(a\in\mathbf A^1\), let
\[
R_a=\sum_{q\in\psi^{-1}(a)}(\ell_q-1)
\]
be the ramification deficit in that fibre. Then
\[
\#\psi^{-1}(a)=f-R_a.
\]

A degree-\(f\) polynomial \(\mathbf A^1\to\mathbf A^1\) has total finite
ramification
\[
\sum_a R_a=f-1.                                           \tag{3.1}
\]

Therefore
\[
\begin{aligned}
\#\psi^{-1}(S_D)
 &=2\delta f-\sum_{a\in S_D}R_a\\
 &\ge 2\delta f-(f-1)\\
 &=f(2\delta-1)+1.                                      \tag{3.2}
\end{aligned}
\]

By (2.1), each of these distinct points contributes at least length one to
the intersection scheme. Combining (3.2) with the exact total length (1.1)
gives equality everywhere.

## 4. Saturation theorem

**Theorem.** Under the hypotheses above:

1. all finite ramification of \(\psi\) lies over the node-normalization
   set \(S_D\):
   \[
   \sum_{a\in S_D}R_a=f-1;
   \tag{4.1}
   \]
2. the support of the companion intersection is exactly
   \[
   \operatorname{Supp}(E\cap C^{(D)})=\psi^{-1}(S_D);
   \tag{4.2}
   \]
3. every local intersection in that finite scheme is reduced of length one;
4. consequently \(h_E\) is squarefree and
   \[
   h_E(w)\doteq
   \prod_{q\in\psi^{-1}(S_D)}(w-q).
   \tag{4.3}
   \]

Here \(\doteq\) means equality up to a nonzero scalar.

### Proof

Equation (3.2) says the known subset of the support already has cardinality
at least the total scheme length (1.1). A finite scheme has length at least
the cardinality of its support. Thus both inequalities are equalities.
Equality in the first step of (3.2) gives (4.1), equality of support gives
(4.2), and equality of length with support cardinality makes every local
Artin factor one-dimensional and therefore reduced. This proves (4.3). QED.

## 5. Interaction with boundary-map rigidity

M2 note 183 independently proves, at the reviewed root-normalizer scope, that
all finite ramification of the boundary map \(E\to D^\nu\) is concentrated
at the unique cyclic quotient point of the ambient normalizer.

Combining that result with (4.1):

- if \(g=1\), then \(f=1\), so there is no ramification and
  \[
  E\xrightarrow{\sim}D^\nu;
  \]
  the companion endpoints are exactly the \(2\delta\) conductor points,
  each once;

- if \(g>1\) and \(f>1\), the unique quotient point must lie above one of the
  node-normalization points.

But the reviewed ordinary-node smoothness input used by the root-chart
programme says that a genuine ordinary-node endpoint is smooth in \(Y\).
Therefore the second alternative is incompatible with that input.

Thus, at the combined scopes,
\[
\boxed{
\text{irreducible nodal }D
\quad\Longrightarrow\quad
f=1
}
                                                               \tag{5.1}
\]
for every missing component covered by the root-normalizer classification.

This conclusion is stronger than the generic \(g=1\Rightarrow f=1\):
even a \(g>1\) missing component cannot have \(f>1\) over a purely nodal
irreducible image component.

## 6. Explicit form in the A-series target pencil

For the A-series pencil
\[
W(U,V)=V^2-T_s(U),\qquad s\ge3\text{ odd},
\]
each exceptional rational fibre has
\[
\delta=\frac{s-1}{2}
\]
ordinary nodes.

Using its standard normalization parameter \(h\), the node preimages are
the nonzero roots of \(T_s(h)\), paired as \(h,-h\). Thus, up to scalar,
the conductor polynomial is
\[
H_D(h)\doteq \frac{T_s(h)}{h},
\]
of degree \(s-1=2\delta\).

By (5.1), the missing normalization map is affine linear at the combined
root-chart/nodal scope. After reparametrizing \(E\),
\[
\boxed{
h_E(w)\doteq {T_s(w)\over w}.
}                                                           \tag{6.1}
\]

Thus the entire retained-companion intersection on that missing line is no
longer an unspecified finite set: it is the reduced set of the \(s-1\)
nonzero Chebyshev roots.

This still does not construct the required global Keller source or prove
that every positive survivor reaches the maximal-gap A-series lane. It gives
an exact source-global endpoint divisor when it does.

## 7. What this removes and what remains

For a nodal irreducible nonproper component, none of the following remain
free parameters:

- where finite ramification of \(E\to D^\nu\) can occur;
- the support of the retained companion on \(E\);
- local companion multiplicities;
- in the root-chart scope, the degree \(f\).

The surviving global problem is now the compatibility of this **fixed reduced
endpoint divisor** with the polynomial-plane generators / monodromy of the
same source.

For the nodal cubic, note 182 already closes that compatibility by cyclic
complement monodromy. For higher A-series fibres, the analogous target
complement/whole-nonproper-curve group must be used; a local symbolic-power
argument cannot improve (4.3).

Fresh review should first audit the older companion-scheme theorem, then
check (2.1), the ramification count, the equality argument, and the
ordinary-node/quotient splice in section 5.

**Status: NEW AUTHOR THEOREM; CONDITIONAL ON THE COMPANION-SCHEME INPUT.**
