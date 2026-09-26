# Generic integral generators and exact-J derivation poles

25 September 2026. Author proof for `W16/normalization-exact-j-defect/integral-generator-derivative`.

## Frozen mathematical scope

Fix one hypothetical plane Keller pair with
\[
 R=\mathbb C[P,Q]\subset S=\mathbb C[x,y],\qquad
 \kappa=J(P,Q)\in\mathbb C^*.
\]
Write \(K_0=\operatorname{Frac}(R)\), \(L=\operatorname{Frac}(S)\),
\(d=[L:K_0]\), and let \(A\) be the integral closure of \(R\) in
\(L\). The graph evidence identifies \(A\) as the finite ordinary
normalization and places \(X=\operatorname{Spec}(S)\) as an open in
\(Y=\operatorname{Spec}(A)\), with complete boundary
\(Y\setminus X=\bigcup_{i=1}^r M_i\). The common Kummer normalization is
used only to justify this same-source boundary and its actual chart cover;
the element below lies in \(A\subset S\), not merely in a Kummer field.

Define the exact-J lifts
\[
 \delta_P(f)=\kappa^{-1}J(f,Q),\qquad
 \delta_Q(f)=\kappa^{-1}J(P,f).
\]
They preserve \(R\) and \(S\), restrict to \(\partial_P,\partial_Q\) on
\(K_0\), and commute on \(L\): their commutator restricts to zero on
\(K_0\), and a derivation of the separable algebraic extension \(L/K_0\)
that vanishes on \(K_0\) vanishes on \(L\). No stability of \(A\) under
either lift is assumed.

## Theorem: a generic primitive integral element detects boundary ramification

If \(d=1\), then \(A=R\), so there is no nontrivial integral field
generator to test. Suppose \(d>1\). There is a nonempty Zariski-open set
of coefficient vectors \(c=(c_1,\ldots,c_m)\in\mathbb C^m\), for a fixed
finite set of \(R\)-module generators \(a_1,\ldots,a_m\) of \(A\), such
that \(\theta=\sum_j c_j a_j\) has both properties:

1. \(\theta\in A\) is primitive, so \(L=K_0(\theta)\), but no equality
   \(A=R[\theta]\) is asserted.
2. For every actual missing height-one prime \(v_i=v_{M_i}\), and
   \(D\in\{\delta_P,\delta_Q\}\), its derivative has the exact valuation
   ledger below. For at least one actual \(M_i\) and at least one of the
   two derivations, that valuation is negative.

Let the monic minimal polynomial be
\[
 F(T)=T^d+\sum_{j=0}^{d-1} f_j(P,Q)T^j\in R[T],
 \qquad F_T(\theta)\ne0.
\]
For \(D=\delta_P\) or \(\delta_Q\), put
\[
 N_D(\theta)=\sum_{j=0}^{d-1}D(f_j)\theta^j\in A.
\]
Then at **each** actual missing prime \(M_i\), retaining its own valuation
and the chosen element's discriminant denominator,
\[
 \boxed{\quad v_i(D\theta)
       =v_i\!\left(N_D(\theta)\right)-v_i\!\left(F_T(\theta)\right).
       \quad}                                                   \tag{1}
\]
The value is \(+\infty\) if \(N_D(\theta)=0\). For the generic \(\theta\)
above, there are an actual \(i\) and one \(D\) for which
\[
 v_i\!\left(N_D(\theta)\right)
   <v_i\!\left(F_T(\theta)\right).                             \tag{2}
\]
Thus both derivatives cannot simultaneously cancel all boundary poles
for a generic primitive integral element. This is a diagnostic about the
actual normalization, not a contradiction to existence of the Keller pair.

## Proof

### 1. A ramification prime is an actual missing prime

The finite map \(\pi:Y\to\operatorname{Spec}(R)\simeq\mathbb A^2\) is
generically separable of degree \(d\). If it were unramified in
codimension one, purity of the branch locus over the smooth surface
\(\mathbb A^2\) would make it finite étale. A connected finite étale
cover of \(\mathbb A^2_{\mathbb C}\) has degree one: analytically it is a
finite covering of the simply connected space \(\mathbb C^2\). Hence for
\(d>1\) there is a ramification divisor. On \(X\), the map \(\pi\) is the
original source map and is étale by \(J(P,Q)=\kappa\ne0\). Consequently
every ramification divisor of \(Y/R\) lies in the deleted boundary, among
the actual \(M_i\).

Choose a ramified height-one prime \(\mathfrak q\subset A\) over a target
prime \((h)\subset R\), with ramification index \(e>1\). At the generic
point of \((h)\), at least one of \(\partial_P h,\partial_Q h\) is a
unit; choose the corresponding \(D\). In the DVRs at these primes write
\(h=u\varpi^e\), where \(u\in A_{\mathfrak q}^*\) and \(\varpi\) is a
uniformizer of \(A_{\mathfrak q}\). If \(D(A_{\mathfrak q})\subseteq
A_{\mathfrak q}\), then
\[
 D(h)=D(u)\varpi^e+e u\varpi^{e-1}D(\varpi)
\]
has positive \(\mathfrak q\)-valuation, while the selected \(D(h)\) is a
unit. This is impossible. Therefore some \(a\in A\) has
\(v_{\mathfrak q}(D a)<0\): otherwise \(D(A)\subseteq A_{\mathfrak q}\),
and the quotient rule would extend \(D\) to \(A_{\mathfrak q}\), contrary
to the calculation.

### 2. One generic coefficient vector is primitive and avoids all pole cancellation

The \(a_j\) span \(L\) over \(K_0\), because localizing the finite
integral domain \(A\) at \(R\setminus\{0\}\) gives the field \(L\).
In a normal closure of \(L/K_0\), each pair of distinct embeddings
\(\sigma\ne\tau\) excludes the coefficient locus
\[
 \sum_j c_j\bigl(\sigma(a_j)-\tau(a_j)\bigr)=0.
\]
It is a proper \(\mathbb C\)-linear locus since the \(a_j\) span \(L\).
There are finitely many embedding pairs, so avoiding their union makes
\(\theta=\sum_jc_ja_j\) primitive.

There are also only finitely many height-one primes at which any of the
rational functions \(D(a_j)\) has a pole. For each such prime \(\mathfrak p\)
and derivation \(D\), set \(m=\min_jv_{\mathfrak p}(D a_j)<0\). The
initial parts of those \(D a_j\) with valuation \(m\) define the nonzero
\(\mathbb C\)-linear map
\[
 (c_j)_j\longmapsto
 \sum_jc_j\,\operatorname{in}_{\mathfrak p}
   (\varpi^{-m}D a_j)\in\kappa(\mathfrak p).
\]
Its kernel is proper. Avoiding these finitely many kernels ensures
\(v_{\mathfrak p}(D\theta)=m\) wherever the generators have a pole.
The primitive-element loci and pole-cancellation loci are a finite union
of proper linear subspaces in \(\mathbb C^m\); a generic vector avoids
all of them. In particular, it avoids cancellation at the ramified
\(\mathfrak q\) found above, so the chosen transverse \(D\) satisfies
\(v_{\mathfrak q}(D\theta)<0\).

Because \(\theta\) is integral, its monic minimal polynomial has
coefficients in the normal ring \(R\). Differentiating
\(F(\theta)=0\) gives
\[
 F_T(\theta)D\theta+\sum_jD(f_j)\theta^j=0,
 \qquad D\theta=-N_D(\theta)/F_T(\theta).
\]
This proves (1) at every actual \(M_i\), including primes where the
numerator cancels and primes where it does not. The ramified \(\mathfrak q\)
gives strict inequality (2). No numerical order is inferred without a
specific Keller pair.

Finally, the denominator has not been suppressed:
\[
 \operatorname{Norm}_{L/K_0}(F_T(\theta))
   =(-1)^{d(d-1)/2}\operatorname{Disc}_T(F).
\]
This is the discriminant of the order \(R[\theta]\); it is not assumed
to be the discriminant of \(A\), and \(A\) need not equal \(R[\theta]\).

## First bad bridge and disposition

The invalid bridge for the proposed producer is to infer from
\(\theta\in A\) and the exact-J identities that \(D\theta\in A\), or
that the two numerators in (1) must cancel the common derivative
denominator at every boundary prime. At a ramified missing prime, the
generic primitive element instead has the strict defect (2) for one of
the two target coordinate derivations. This failure is the expected
ramification behavior of a finite normalization. It does not contradict
anything about \(S\): since \(\delta_P,\delta_Q\) preserve \(S\),
\(D\theta\) remains regular on \(X\) and fails only to extend across the
actual deleted boundary.

The result adds the numerator-versus-discriminant valuation defect for a
generic primitive element, beyond the separate chart determinant
identities. Relative to the standard branch ledger, the added datum is
specifically that for generic \(\theta\) the numerator \(N_D(\theta)\) has
strictly smaller valuation than \(F_T(\theta)\) at at least one actual
missing prime for one of the two exact-J lifts. The proof predicts neither
which prime nor the gap size. This is a scoped diagnostic, not an impossible
simultaneous condition or a new W16 exclusion: the defect is compatible with
expected branch ramification. A contradiction would require an additional
source equation forcing the opposite inequality at that same prime.

## Closest controls

| Control | Exact conclusion | Relation to this result |
|---|---|---|
| Actual all-chart normalization identity | All actual chart memberships give exactly \(A\subsetneq S\); \(x\) has a pole on every missing chart. | Supplies \(A\), the complete boundary, and \(X\subset Y\); it does not give a chosen integral primitive element or its derivative numerators. |
| Common source-frame/Kummer normalization | All actual primes have compatible chart opens in one normalization; \(K_{\rm source}\) remains distinct from the auxiliary Kummer field. | Justifies the full boundary used above. \(\theta\) is chosen in \(A\subset S\), so no field transfer is made. |
| Retained-pole derivation-module no-go | No finite \(R\)-module containing \(1/x\) can be stable under both exact-J derivations. | Different object: the present proof neither contains \(1/x\) in a module nor assumes stability; it forces a pole of a generic element of \(A\). |
| Finite double-cover control \(R=\mathbb C[P,Q]\subset\mathbb C[z,Q]\), \(P=z^2\) | For \(\theta=z\), \(F=T^2-P\) gives \(\delta_Pz=1/(2z)\). | Reproduces why \(F_T\) cannot be dropped. Its Jacobian is \(2z\), not constant, so it is not a Keller source. |
| Exact-J identity control \(P=x,Q=y\) | \(A=R\) and \(\delta_P^n(1/x)=(-1)^n n!x^{-n-1}\). | Degree-one case is vacuous for primitive normalization defects; the pole-growth formula is sharp but this is an automorphism. |

The exact local source identities used are \(J(P,Q)=\kappa\),
\(\delta_P(P,Q)=(1,0)\), and \(\delta_Q(P,Q)=(0,1)\). No chart
selection, \(A=S\), derivative stability, finite stable module, or
literal reciprocal integrality is assumed. No graph, queue, PLAN, or
status file is changed.

## Reproducible exact computations

Run `python3 reproduce_controls.py`. The output is saved in
`control-output.txt`; it computes the discriminant-denominator control and
the exact-J pole-growth control. Both computations are illustrative
controls, not substitutes for the theorem's actual-source hypotheses.
