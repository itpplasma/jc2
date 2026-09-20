# M2 node sheet-cost theorem: cross-branch endpoints consume a retained degree-e sheet

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
This continues \`180-m2-ufd-cross-branch-section-algebra.md\`. Current main
was re-read through that commit and the concurrent reviewed root-chart/Euler
dashboard. The theorem below is source-global but scoped: it applies to an
irreducible nonproper component with an ordinary node, the reviewed
\(E\simeq\mathbf A^1\) boundary classification, and a smooth \(g=1\) endpoint.
It does not assert that every finite cycle contains a node.

## 1. Setup

Let
\[
X=\mathbf A^2\hookrightarrow Y\xrightarrow{\pi}\mathbf A^2
\]
be the actual finite normalizer of degree \(N\) for a hypothetical polynomial
Keller map.

Let \(D\) be an irreducible component of the actual nonproper-value curve.
Use the reviewed normalization statement
\[
D^\nu\simeq\mathbf A^1.
\]
Let \(p\in D\) be an ordinary node. Its two analytic branches correspond to
two distinct normalization points
\[
a,b\in D^\nu.
\]

Let \(E\subset Y\setminus X\) be a missing component dominant over \(D\).
At the reviewed root-normalizer scope,
\[
E\simeq\mathbf A^1,\qquad
\psi:E\longrightarrow D^\nu\simeq\mathbf A^1
\]
is a polynomial map of degree \(f\). Let \(e\) be the generic transverse
ramification index of \(\pi\) along \(E\).

We also use the reviewed retained-sheet inclusion over a finite multibranch
value: every normalizer point above \(p\) lies in the closure of a retained
source divisor. Finally, use the root-normalizer fact that each missing
component has at most one cyclic quotient point; every other point of \(E\)
is smooth on \(Y\).

## 2. Two node fibres force at least two unramified points of \(E\)

For \(c\in\mathbf A^1\), write the fibre of \(\psi\) as
\[
\psi^{-1}(c)=\{q_1,\ldots,q_r\}
\]
with local degrees \(\ell_i\). The ramification contribution over \(c\) is
\[
R_c=\sum_i(\ell_i-1)=f-r.
\]

Because \(\psi:\mathbf A^1\to\mathbf A^1\) is a degree-\(f\) polynomial,
its total finite ramification is
\[
\sum_c R_c=f-1.                                      \tag{2.1}
\]

**Lemma.** Across the two fibres \(\psi^{-1}(a)\cup\psi^{-1}(b)\) there are
at least two points of local degree one.

### Proof

Let \(u\) be the number of degree-one points in the union of the two fibres,
and let \(r'\) be the number of ramified points there. The two fibres have
total degree \(2f\). Every ramified point has local degree at least two, so
\[
r'\le {2f-u\over2}=f-{u\over2}.                         \tag{2.2}
\]
On the other hand (2.1) gives
\[
R_a+R_b\le f-1.
\]
Since
\[
R_a+R_b=2f-(u+r'),
\]
we obtain
\[
u+r'\ge f+1.                                           \tag{2.3}
\]
Combining (2.2) and (2.3) gives \(u\ge2\). QED.

Since at most one point on \(E\) is a quotient point, at least one of these
unramified points, call it \(q\), is a smooth point of \(Y\).

## 3. Exact local form at the smooth unramified endpoint

Assume \(q\) lies over the normalization point \(a\), corresponding to the
first branch of the node. Choose target analytic coordinates \(u,v\) at
\(p\) so that
\[
D^\mathrm{an}=(uv=0),
\]
the branch \(a\) is \(u=0\), and the branch \(b\) is \(v=0\).

Because \(\psi\) is unramified at \(q\), the restriction
\[
v|_E
\]
is a local parameter on \(E\). Choose a local equation \(s=0\) for \(E\).
Then
\[
t:=v\circ\pi
\]
together with \(s\) is a regular coordinate system at \(q\).

The M2 same-branch theorem from note 180 excludes any retained divisor
through \(q\) mapping to the branch \(u=0\). The retained-sheet inclusion
therefore supplies a retained divisor mapping to the other branch \(v=0\).

By the disjoint-boundary theorem (Theorem 3(a) of
frontier-essential-jets-20260920/02-polynomialization-kummer-and-boundary-points.md),
no second missing component passes through \(q\). Hence the divisor of
\(u\circ\pi\) near \(q\) is exactly \(eE\). Thus
\[
u\circ\pi=s^e A(s,t)
\]
with \(A\) a unit. Over \(\mathbf C\), absorb an analytic \(e\)-th root of
\(A\) into \(s\). We obtain the exact local normal form
\[
\boxed{
u=s^e,\qquad v=t.
}                                                           \tag{3.1}
\]

The retained divisor over the second node branch is therefore
\[
C=(t=0).
\]
On its normalization the map to the normalization of \(v=0\) is
\[
s\longmapsto u=s^e.                                     \tag{3.2}
\]
Hence its local ramification index at the boundary point \(q\) is exactly
\(e\).

This ramification does not contradict étaleness of the surface map on \(X\):
the point \(q\) itself is outside \(X\), and the surface Jacobian in (3.1) is
\(e s^{e-1}\), whose only ramification divisor is the missing \(E\).

## 4. A retained component of degree at least e is forced

Let \(\widetilde C\) be the normalization of the irreducible retained
component containing the germ \(C\). Since both node branches belong to the
same irreducible target component \(D\), the induced rational/finite curve
map is
\[
\widetilde C\longrightarrow D^\nu.
\]

Its generic residue degree, say \(r_C\), is at least every local degree of
its finite extension to the boundary. Equation (3.2) therefore gives
\[
\boxed{r_C\ge e.}                                       \tag{4.1}
\]

The component \(C\) is genuinely retained: away from \(q\), the germ
\(t=0\) meets \(X\), and the original Keller map is étale there.

## 5. Generic field-degree consequence

At the generic point of the irreducible target component \(D\), the
fundamental degree decomposition for the finite normalizer is
\[
N=
 \sum_{\text{retained }C_\alpha\to D} r_{C_\alpha}
 +\sum_{\text{missing }E_j\to D} e_j f_j .              \tag{5.1}
\]

For the selected \(E\), its contribution is \(ef\). Section 4 supplies a
retained component over the **same irreducible \(D\)** with contribution at
least \(e\). Therefore
\[
\boxed{
N\ge e(f+1).
}                                                           \tag{5.2}
\]

In particular
\[
e\le {N\over2},                                         \tag{5.3}
\]
and for \(f=1\),
\[
N\ge2e.
\]

For the smooth \(e=4\) sector, an ordinary self-node on its image component
forces
\[
N\ge8.
\]
This complements the separate maximal-cyclic \(g=e-1\) route: here the
normalizer point is smooth (\(g=1\)), and the extra sheet cost comes from the
retained component forced onto the opposite node branch.

## 6. Why the irreducible/self-node hypothesis matters

If \(p\) is instead an intersection of two distinct global components
\(D_i,D_j\), the same local form (3.1) forces a retained component of degree
at least \(e\) over \(D_j\), while the missing contribution \(ef\) lives over
\(D_i\). The two contributions occur in different generic degree
decompositions. One may conclude separate inequalities, but not add them to
obtain (5.2).

Thus a reducible finite cycle requires a cycle-wise transport/budget
argument. The theorem here closes the irreducible ordinary-node case only.

Similarly, tangent multibranch points and singular individual branches need
their own local normal forms; the transverse coordinates \(uv=0\) were used
essentially in section 3.

## 7. Interaction with the M2 section-algebra reduction

At the smooth point \(q\), note 180 has
\[
(J_k)_q=(t^k),\qquad d^k=s^{ek}t^k\cdot\text{unit}.
\]
The new fact is that \(t=0\) is not merely an anonymous retained germ: its
global retained component has residue degree at least \(e\).

Thus the symbolic defect \(s^{ek}\) has a directly measurable global sheet
cost. For a self-node, the first unsupported M2 implication is no longer
"does the retained germ globalize?" It does, and its generic degree is
quantitatively constrained.

The remaining irreducible-node problem is to combine all such forced
degree-\(\ge e_j\) retained components around the actual normalization cycle
without double-counting a single retained component that visits several node
branches. The natural next invariant is the ramification divisor of each
retained normalization map together with the node-incidence graph.

## 8. Controls and status

The local model
\[
(s,t)\mapsto(s^e,t)
\]
attains every local statement. It is not a polynomial-plane counterexample
after deleting \(s=0\), because the open source has a nonconstant unit.

A polynomial map \(\mathbf A^1\to\mathbf A^1\) can concentrate all its finite
ramification over one value, so one branch of a node alone would not provide
the smooth unramified point used above. The use of the **two distinct
normalization points of the same node** is load-bearing.

No claim is made for cusp-only points, tangent branches, reducible target
cycles, or arbitrary positive jets.

Fresh review should check the two-fibre ramification count, the "at most one
quotient point" dependency, the exact local coordinate form, and the generic
degree sum (5.1).

**Status: NEW AUTHOR THEOREM; REVIEW REQUIRED.**
