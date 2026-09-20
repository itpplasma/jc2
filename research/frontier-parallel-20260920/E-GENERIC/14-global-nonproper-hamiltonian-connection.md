# E-GENERIC 14: the global nonproper Hamiltonian preserves the normalization, missing ideals, and codifferent

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-5.6 Sol. Novelty: **NOVELTY-UNRESOLVED**.
No CAS, repository gate, Lean run, or independent review is asserted.

Pre-write main: \`6af40f797b0395fc7311c488ad5b07e242c0dce2\`.
The current PLAN, E-T packets 01--02, E-GENERIC/03, the rewritten
AGENTS/workflow, and the fresh scoped review of E-GENERIC/12 were read before
this write. This note attacks E-T with a source-forced transport theorem on
the SAME finite normalization.

## 0. Source and theorem

Normalize the Keller constant to one:
\[
F=(P,Q):\mathbf A^2\to\mathbf A^2,\qquad J(P,Q)=1.
\]
Put
\[
R=\mathbf C[P,Q]\subset S=\mathbf C[x,y],\qquad
K=\operatorname{Frac}R,\quad L=\operatorname{Frac}S.
\]
Let \(A\) be the integral closure of \(R\) in \(L\),
\[
X=\operatorname{Spec}A,
\]
and retain the actual open immersion
\[
U=\operatorname{Spec}S=\mathbf A^2\hookrightarrow X.
\]
The reviewed source package gives \(A\) finite locally free over \(R\).

Assume the complete reduced nonproper-value locus is nonempty and, after the
recorded initial target choice, finite over the \(P\)-axis. Let
\[
\Delta(T,Z)\in\mathbf C[T,Z]
\]
be its reduced equation, chosen monic in \(Z\). Thus every irreducible target
boundary image occurs exactly once in \(\Delta\).

Write
\[
\mathscr H
=
J\!\left(-,\Delta(P,Q)\right)
\]
for the literal polynomial Hamiltonian derivation on \(S\).

**Theorem GH (global Hamiltonian stability).**
The derivation \(\mathscr H\) preserves simultaneously

\[
\boxed{
R,\quad A,\quad S,\quad I_{E_j}\ ( \text{every missing component }E_j),
\quad I_M,\quad A^\vee.
}                                                       \tag{GH}
\]

Here

* \(I_{E_j}\subset A\) is the prime ideal of a reduced missing component;
* \(I_M=\bigcap_j I_{E_j}\) is the reduced full missing-boundary ideal;
* the trace codifferent is
  \[
  A^\vee=\{z\in L:\operatorname{Tr}_{L/K}(zA)\subset R\}.
  \]

It consequently induces derivations on

\[
A/I_{E_j},\qquad A/I_M,\qquad A^\vee/A,
\]
and on all symbolic valuation powers attached to the missing primes.

On the target ring,
\[
\boxed{
\mathscr H(P)=\Delta_Z(P,Q),\qquad
\mathscr H(Q)=-\Delta_T(P,Q).
}                                                       \tag{0.1}
\]
Hence modulo \(\Delta\) it is exactly the denominator-cleared value
connection
\[
\boxed{
\mathscr H
=
\Delta_Z\left(\partial_T+c\,\partial_Z\right),
\qquad
c=-\Delta_T/\Delta_Z .
}                                                       \tag{0.2}
\]

Thus the whole polynomial Keller source forces the same tangential
connection that appears abstractly in the E-T value algebra, multiplied by
the canonical invertible factor \(\Delta_Z\) on the generic reduced
boundary-value algebra.

This theorem does **not** yet prove that the pole-bounded residue image
\(\rho(\mathcal F)\) of E-T is stable under the undivided connection
\(\nabla=\partial_T+c\partial_Z\). The source-forced object is the
denominator-cleared derivation on the actual normalization/codifferent
package.

## 1. Preliminary inclusion \(A\subset S\)

Every \(a\in A\) is integral over \(R\). The same monic equation has
coefficients in
\[
R\subset S.
\]
Thus \(a\) is integral over \(S\). Since \(a\in L\) and
\[
S=\mathbf C[x,y]
\]
is integrally closed,
\[
\boxed{A\subset S.}                                      \tag{1.1}
\]

Therefore the polynomial Jacobian \(J(a,\Delta(P,Q))\) is a literal element
of \(S\) for every \(a\in A\).

No finiteness of \(S\) over \(A\) is used.

## 2. Height-one estimate at every missing component

Fix a missing prime \(E\). Let its target image be the irreducible component
\[
D:\ H(T,Z)=0
\]
of the reduced nonproper locus. At the generic point of \(E\), all other
irreducible factors of \(\Delta\) are units. Write
\[
\Delta=H\cdot G,\qquad G(P,Q)\in\mathcal O_{X,E}^\times.
\]

Let \(e=e_E\) be the divisorial ramification index along \(E\). In the DVR
\(\mathcal O_{X,E}\), choose a uniformizer \(s\) and a separating residue
parameter \(w\). Then
\[
\Delta(P,Q)=s^e u(w)+O(s^{e+1}),
\qquad u(w)\ne0.                                        \tag{2.1}
\]

The Keller identity and tame characteristic-zero normal ramification give
\[
v_E(dx\wedge dy)=v_E(dP\wedge dQ)=e-1.                  \tag{2.2}
\]

Take \(a\in A\) and write
\[
a=s^r(a_0(w)+O(s)),\qquad r=v_E(a)\ge0.
\]
Then
\[
da\wedge d\Delta(P,Q)
\]
has order at least
\[
r+e-1.
\]
Indeed differentiating one factor can lower its normal order by at most one;
the term with normal order \(r+e-1\) is the first possible contribution.

Since
\[
da\wedge d\Delta(P,Q)
=
\mathscr H(a)\,dx\wedge dy,
\]
equation (2.2) gives the exact inequality
\[
\boxed{
v_E(\mathscr H(a))\ge v_E(a).
}                                                       \tag{2.3}
\]

In particular,

* \(a\) regular at \(E\) implies \(\mathscr H(a)\) regular at \(E\);
* \(v_E(a)\ge n\) implies \(v_E(\mathscr H(a))\ge n\).

This estimate is componentwise and does not assume that the reduced
boundary curve itself is normal.

## 3. Stability of the finite normalization

The normal affine domain \(A\) is the intersection of its height-one
valuation rings:
\[
A
=
\bigcap_{\operatorname{ht}\mathfrak p=1}A_{\mathfrak p}
\subset L.
\]

For a height-one prime lying in the original open \(U\),
\[
\mathscr H(a)\in S
\]
is regular because \(\mathscr H\) is a polynomial source derivation.

For a missing height-one prime \(E_j\), (2.3) gives regularity.

There are no other codimension-one points of \(X\). Hence
\[
\mathscr H(a)
\]
is regular at every height-one point of the normal affine surface \(X\).
Therefore
\[
\boxed{\mathscr H(A)\subset A.}                         \tag{3.1}
\]

This is a genuinely source-forced extension of the target tangential
Hamiltonian to the full finite normalization.

It is stronger than merely obtaining a derivation on the generic boundary
function fields.

## 4. Stability of every missing ideal and its valuation filtration

For a missing component \(E_j\), let
\[
I_{E_j}\subset A
\]
be its reduced prime ideal. If \(a\in I_{E_j}\), then
\[
v_{E_j}(a)\ge1.
\]
Equation (2.3) gives
\[
v_{E_j}(\mathscr H(a))\ge1.
\]
Since \(\mathscr H(a)\in A\),
\[
\boxed{
\mathscr H(I_{E_j})\subset I_{E_j}.
}                                                       \tag{4.1}
\]

More generally the symbolic valuation ideals
\[
I_{E_j}^{(n)}
=
\{a\in A:v_{E_j}(a)\ge n\}
\]
satisfy
\[
\boxed{
\mathscr H(I_{E_j}^{(n)})\subset I_{E_j}^{(n)}
\quad(n\ge0).
}                                                       \tag{4.2}
\]

The reduced full missing ideal
\[
I_M=\bigcap_j I_{E_j}
\]
is therefore stable:
\[
\boxed{\mathscr H(I_M)\subset I_M.}                     \tag{4.3}
\]

Thus the derivation descends simultaneously to every actual boundary
component and to their complete reduced union.

No disjointness hypothesis is needed for the formal intersection statement
(4.3), although the reviewed plane boundary package supplies disjointness.

## 5. Exact target formula and the denominator-cleared E-T connection

By the chain rule,
\[
\mathscr H(P)
=
J(P,\Delta(P,Q))
=
\Delta_Z(P,Q),
\]
\[
\mathscr H(Q)
=
J(Q,\Delta(P,Q))
=
-\Delta_T(P,Q).
\]

Hence on \(R\),
\[
\mathscr H
=
\Delta_Z\,\partial_T-\Delta_T\,\partial_Z.               \tag{5.1}
\]

The ideal \((\Delta)\subset R\) is stable because
\[
\mathscr H(\Delta(P,Q))
=
J(\Delta(P,Q),\Delta(P,Q))
=0.
\]

Over
\[
k=\mathbf C(T),
\]
the reduced finite value algebra is
\[
V=k[Z]/(\Delta).
\]
Separability gives
\[
\Delta_Z\in V^\times.
\]
Define
\[
c=-\Delta_T/\Delta_Z\in V.
\]
Then the induced derivation on \(V\) is
\[
\boxed{
\mathscr H_V
=
\Delta_Z
\left(
\partial_T+c\partial_Z
\right)
=
\Delta_Z\nabla.
}                                                       \tag{5.2}
\]

This is exactly the connection \(\nabla\) used in E-T, with its denominator
cleared by the canonical unit \(\Delta_Z\).

The important distinction is:

* \(\mathscr H\) is source-forced and acts on \(A,A^\vee,I_M\);
* \(\nabla\) is obtained only after inverting \(\Delta_Z\) in the generic
  value algebra.

A \(k\)-subspace stable under \(\Delta_Z\nabla\) need not be stable under
\(\nabla\) unless it also has the required \(\Delta_Z^{-1}\)-module
closure. No such inference is made here.

## 6. The codifferent is stable

The finite extension \(L/K\) is separable. The target derivation
\[
\theta
=
\Delta_Z\partial_T-\Delta_T\partial_Z
\]
extends to \(\mathscr H\) on \(L\).

For every \(z\in L\),
\[
\boxed{
\theta\!\left(\operatorname{Tr}_{L/K}z\right)
=
\operatorname{Tr}_{L/K}(\mathscr H z).
}                                                       \tag{6.1}
\]

One proof is to pass to a normal closure and sum over the \(K\)-embeddings:
the extension of a characteristic-zero derivation to a finite separable
field extension is unique, so it commutes with the embeddings. The identity
then descends.

Now let
\[
z\in A^\vee,
\qquad
A^\vee
=
\{z\in L:\operatorname{Tr}(zA)\subset R\}.
\]
For every \(a\in A\),
\[
\operatorname{Tr}((\mathscr H z)a)
=
\theta\operatorname{Tr}(za)
-
\operatorname{Tr}(z\,\mathscr H a).                    \tag{6.2}
\]

The first term lies in \(R\), because
\[
\operatorname{Tr}(za)\in R
\]
and \(\theta(R)\subset R\).

The second lies in \(R\), because
\[
\mathscr H a\in A
\]
by (3.1) and \(z\in A^\vee\).

Therefore
\[
\operatorname{Tr}((\mathscr H z)A)\subset R,
\]
so
\[
\boxed{
\mathscr H(A^\vee)\subset A^\vee.
}                                                       \tag{6.3}
\]

Since \(A\subset A^\vee\) is also stable, the trace-ramification quotient
inherits a connection:
\[
\boxed{
\mathscr H:A^\vee/A\longrightarrow A^\vee/A.
}                                                       \tag{6.4}
\]

This places the E-T tangential motion directly on the same codifferent
object used by the retained/missing and A0/C0 source records.

## 7. Dual modules and stable annihilators

More generally, let \(M\) be any finite \(A\)-module carrying a
\(\mathscr H\)-connection compatible with the Leibniz rule. Then
\[
M^\vee_R=\operatorname{Hom}_R(M,R)
\]
has the dual connection
\[
(\nabla^\vee\varphi)(m)
=
\theta(\varphi(m))-\varphi(\nabla m).                    \tag{7.1}
\]

Applying this to \(M=A\) recovers Section 6.

If \(N\subset M\) is \(\mathscr H\)-stable, its annihilator in \(M^\vee_R\)
is stable under the dual connection. Therefore the retained/missing
subquotients cut out by the stable boundary ideals acquire induced
connections functorially.

This is the precise route by which the denominator-cleared E-T connection
can be transferred to source trace/codifferent modules without identifying a
normal residue with a tangential derivative.

It does **not** yet prove that the particular pole-bounded Riemann--Roch
image \(\rho(\mathcal F)\subset V\) is one of these module subquotients.

## 8. Relation to one boundary component

Let \(D_i:H_i=0\) be one irreducible component of the nonproper locus and
\(E_j\) a missing component above it. Write
\[
\Delta=H_iG_i
\]
with \(G_i\) nonzero at the generic point of \(D_i\).

Modulo \(H_i\), the target derivation becomes
\[
\theta
=
G_i
\left(
(H_i)_Z\partial_T-(H_i)_T\partial_Z
\right).                                                \tag{8.1}
\]

Thus the per-component Hamiltonian transport of E-GENERIC/13 is exactly the
restriction of one global source derivation, scaled by the nonzero factor
\(G_i\).

No independent choice of a boundary equation is needed component by
component.

## 9. Controls and failure boundaries

### Smooth target boundary component

If \(D_i\) is smooth, its normalized tangent Hamiltonian has no conductor
zero. E-GENERIC/13's discriminant argument then forces the associated finite
boundary algebra to be degree one once the induced derivative has a slice.
The global theorem here supplies the same derivation without assuming
boundary normality.

### Nodal/cuspidal image

At a singular point the target Hamiltonian vanishes by the pulled-back
conductor factor. This is expected and is exactly what permits proper
nonnormal finite boundary algebras to remain stable. No false claim that
\(\mathscr H\) is everywhere nonvanishing is made.

### Why division by \(\Delta_Z\) is not automatic

In the generic value algebra \(V\), \(\Delta_Z\) is a unit. But an arbitrary
\(k\)-subspace \(W_0\subset V\) can satisfy
\[
\Delta_Z\nabla(W_0)\subset W_0
\]
without satisfying
\[
\nabla(W_0)\subset W_0.
\]
Therefore GH is not by itself the missing E-T theorem
\[
\rho(\mathcal F)\text{ is }\nabla\text{-stable}.
\]

The next task must use the additional module structure or pole bounds of the
actual source image.

### Empty nonproper locus

If \(\Delta=1\), the derivation is zero. That branch is already the proper
finite-etale/invertible branch and is intentionally excluded from the
nonempty-boundary theorem.

## 10. Exact new frontier

The source-forced object is now

\[
\boxed{
(R,\theta)
\longrightarrow
(A,\mathscr H),
\qquad
A^\vee,\ I_M,\ A/I_M,\ A^\vee/A
\text{ all }\mathscr H\text{-stable}.
}
\]

Generically over \(T=P\), the induced target connection is
\[
\theta=\Delta_Z\nabla.
\]

This removes one major ambiguity in E-T: the tangential connection is not an
anonymous value-algebra construction. Its denominator-cleared form is forced
by one literal polynomial Hamiltonian on the original source and preserves
the entire finite normalization/codifferent record.

The remaining load-bearing implication is narrower:

> identify the pole-bounded residue image \(\rho(\mathcal F)\), or a
> sufficiently large quotient of it, as a module/subquotient on which the
> stable \(\mathscr H\)-connection and \(\Delta_Z^{-1}\) action together force
> full \(\nabla\)-stability.

Equivalently, expose the exact obstruction to division by \(\Delta_Z\) inside
the source-derived module and show that the Keller source kills it.

Fresh Luna obligations:

1. independently verify the height-one estimate (2.3) at generic singular
   normalization boundary points;
2. check the Krull-intersection step proving \(\mathscr H(A)\subset A\);
3. verify preservation of every missing symbolic valuation ideal;
4. reconstruct the trace/codifferent calculation (6.1)--(6.4);
5. check the sign conventions relating \(\mathscr H\) to the E-T
   \(\Delta_Z\nabla\);
6. build a finite-algebra countercontrol showing why
   \(\Delta_Z\nabla\)-stability alone need not imply \(\nabla\)-stability;
7. compare the induced codifferent connection with E-GENERIC/03's exact
   residue map without assuming the missing adapter.

No universal logarithmic lift, \(\rho(\mathcal F)\)-stability theorem,
source-velocity theorem, or unrestricted JC2 conclusion is claimed.
