# Polynomial de Rham projections: the exact coefficient-descent threshold

22 September 2026. **AUTHOR-PROOF; independent review not yet obtained.**
Source base: `f43084fb6918dff2ad4623461d145d5da48d1c9d`.
Owner: `de_rham_feec_max`. This note changes no authoritative status.

For an actual plane Keller pair, a complex-linear contracting homotopy
preserving the target de Rham subcomplex exists automatically. In contrast,
a target-ring-linear cochain retraction exists exactly when the map is a
polynomial automorphism. Its degree-zero part is forced to be normalized
field trace. Thus the additional multiplication compatibility, not ordinary
div/curl exactness or a commuting diagram, carries the inverse problem.

The new distinction concerns arbitrary linear homotopies and cochain
projections. It supplements the reviewed finite-order/radial obstruction in
[A0-14](../../frontier-parallel-20260920/A0/14-multiplier-rigidity-and-differential-idealizers.md)
and its [review](../../frontier-parallel-20260920/A0/15-luna-review-multiplier-rigidity.md);
it does not claim a new source-global trace-regularity producer.

## 1. Original carrier and the proposed implication

Normalize the nonzero Jacobian to one by scaling an output. Throughout,

\[
S=\mathbf C[x,y],\qquad R=\mathbf C[P,Q]\subset S,
\qquad K=\operatorname{Frac}R,\quad L=\operatorname{Frac}S,
\quad \mu=[L:K].
\]

The literal pullback complex is

\[
\Omega_R^\bullet:
R\xrightarrow d R\,dP\oplus R\,dQ
\xrightarrow d R\,dP\wedge dQ,
\]

inside the original source complex \(\Omega_S^\bullet\). The Keller
identity gives \(dP\wedge dQ=dx\wedge dy\) and the polynomial coframe

\[
D_P=Q_y\partial_x-Q_x\partial_y,\qquad
D_Q=-P_y\partial_x+P_x\partial_y.
\]

Thus the source complex has coefficient form

\[
S\xrightarrow{f\mapsto(D_Pf,D_Qf)} S^2
\xrightarrow{(a,b)\mapsto D_Pb-D_Qa}S.
\tag{1}
\]

Both complexes have only constants in degree-zero cohomology and vanish in
positive degrees. Also \(\Omega_{S/R}=0\), and

\[
d(P\,dQ-x\,dy)=0,\qquad P\,dQ-x\,dy=dH\quad(H\in S).
\tag{2}
\]

These are established baselines; (2) does not put \(H\) in \(R\).

The initially plausible FEEC bridge is that a polynomial contracting
homotopy or cochain retraction respecting \(\Omega_R^\bullet\) might
force \(R=S\). The first checkpoint is to distinguish linear respect for
this subcomplex from compatibility with multiplication by its coefficients.
The inverse consumer is literal recovery of \(x,y\in R\), with all four
identities as in Section 3.

## 2. Linear contractions and commuting projections are automatic

**Theorem 1.** Suppose only that \(P,Q\) are algebraically independent in
\(S\). There exist:

1. a \(\mathbf C\)-linear contraction \(h_S\) of the augmented polynomial
   de Rham complex, taking polynomial forms to polynomial forms and
   preserving the subcomplex \(\Omega_R^\bullet\);
2. a \(\mathbf C\)-linear cochain retraction
   \(\pi:\Omega_S^\bullet\to\Omega_R^\bullet\).

No locality, analytic boundedness, prescribed degree bound, finite
differential order, or compatibility with multiplication is asserted.

**Proof.** Algebraic independence makes pullback on differential forms
injective: it is injective on the fraction fields and their differentials
because the resulting finite field extension is separable. Choose a source
point \(a\), let \(\varepsilon\) be evaluation there, and use evaluation
at \(F(a)\) on the target. They agree under pullback.

Choose a linear section
\(s_R:\Omega_R^2\to\Omega_R^1\) of \(d\). Since both top derivative
maps are onto, extend a basis of \(\Omega_R^2\) to one of
\(\Omega_S^2\), choose polynomial primitives for the additional basis
elements, and obtain a section \(s_S\) extending \(s_R\).

Every \(\alpha\in\Omega_S^1\) has a unique decomposition

\[
\alpha=df+s_S\beta,\qquad
\varepsilon(f)=0,\quad \beta=d\alpha.
\tag{3}
\]

Indeed \(\alpha-s_Sd\alpha\) is closed and hence polynomial exact;
evaluation fixes the additive constant. If \(\alpha\in\Omega_R^1\),
then \(\beta\in\Omega_R^2\) and the unique primitive \(f\) belongs to
\(R\). Set \(h_S^2=s_S\) and \(h_S^1\alpha=f\). Then

\[
h_S^1df=f-\varepsilon(f),\qquad
dh_S^1+h_S^2d=1\ \text{on }\Omega_S^1,\qquad
dh_S^2=1\ \text{on }\Omega_S^2.
\]

This proves the first assertion and its subcomplex preservation.

Choose vector-space retractions \(p_0:S\to R\) and
\(p_2:\Omega_S^2\to\Omega_R^2\), with
\(\varepsilon p_0=\varepsilon\). Such \(p_0\) exists by choosing a
complement to \(R\cap\ker\varepsilon\) inside \(\ker\varepsilon\).
Together with the constants this gives \(S=R\oplus W\), where
\(W\subset\ker\varepsilon\). Define

\[
\pi^0=p_0,\qquad \pi^2=p_2,\qquad
\pi^1(df+s_S\beta)=d p_0(f)+s_Rp_2(\beta).
\tag{4}
\]

Equation (3) makes this well-defined. Directly,
\(\pi^1d=d\pi^0\), \(d\pi^1=\pi^2d\), and each \(\pi^k\) fixes
\(\Omega_R^k\). All outputs are finite polynomial forms. This proves the
second assertion. \(\square\)

The same result holds in every dimension. For the augmented complexes,
choose a basis of the boundaries in the smaller complex, extend it to one
in the larger complex, and choose lifts under \(d\), using the smaller
complex for its original basis elements. In each degree this decomposes
the complex into boundaries and their chosen lifts. Sending each boundary
back to its lift gives compatible contractions; projecting these basis
pairs gives a cochain retraction. Exactness guarantees every required lift.

Consequently the quotient \(\Omega_S^\bullet/\Omega_R^\bullet\) is
acyclic even when its degree-zero vector space \(S/R\) is nonzero. An
acyclic quotient cannot be identified with the zero quotient.

## 3. Target-ring-linear projection is exactly trace regularity

**Theorem 2.** For an actual plane Keller pair, the following are equivalent:

1. \(R=S\).
2. There is an \(R\)-linear cochain retraction
   \(\pi:\Omega_S^\bullet\to\Omega_R^\bullet\), where linearity is
   required in every degree.
3. There is an \(R\)-linear map \(p:S\to R\), with \(p(1)=1\),
   commuting with \(D_P,D_Q\).
4. \(\operatorname{Tr}_{L/K}(S)\subset R\).

If the map in (3) exists, it is uniquely
\(p=\operatorname{Tr}_{L/K}/\mu\). In (2), all degrees are the same
normalized trace applied coefficientwise in the Keller coframe.

**Proof of (2) implies (3), including the coefficient issue.** For
\(s\in S\), cochain compatibility and the Leibniz rule give

\[
\begin{aligned}
\pi^1(s\,dP)
 &=\pi^1\bigl(d(Ps)-P\,ds\bigr)\\
 &=d\bigl(P\pi^0(s)\bigr)-P\,d\pi^0(s)
 =\pi^0(s)\,dP.
\end{aligned}
\tag{5}
\]

The same holds with \(Q\). Comparing coefficients in
\(\pi^1ds=d\pi^0s\) now proves commutation with both target
derivations. Also, using
\(d(Ps\,dQ)-P\,d(s\,dQ)=s\,dP\wedge dQ\) proves that \(\pi^2\)
is coefficientwise \(\pi^0\). Thus no coefficientwise assumption was
hidden in (2).

**Uniqueness and (3) implies (4).** Localizing the \(R\)-linear map gives
a \(K\)-linear functional \(p_K:L\to K\); indeed
\(S\otimes_RK=K[x,y]=L\), since \(x,y\) are algebraic over \(K\).
The nondegenerate separable trace pairing gives a unique \(b\in L\) with

\[
p_K(s)=\operatorname{Tr}_{L/K}(bs).
\]

Trace commutes with the unique extensions of the target derivations.
For either \(D\), the commutation of \(p_K\) with \(D\) therefore gives
\(\operatorname{Tr}((Db)s)=0\) for all \(s\in L\). Nondegeneracy forces
\(D_Pb=D_Qb=0\). The inverse Jacobian expresses the source derivatives
as \(\partial_x=P_xD_P+Q_xD_Q\) and
\(\partial_y=P_yD_P+Q_yD_Q\). A rational function killed by both source
derivatives lies in \(\mathbf C\), so \(b\) is constant. Finally
\(p(1)=\mu b=1\), proving the formula and trace regularity.

**Proof of (4) implies (1).** All power traces
\(\operatorname{Tr}(x^j),\operatorname{Tr}(y^j)\), \(1\le j\le\mu\),
belong to \(R\). Newton identities put the characteristic polynomials
of multiplication by \(x,y\) over \(L/K\) in \(R[T]\). Thus both source
coordinates are integral over \(R\), and \(S=R[x,y]\) is finite over
\(R\). The original Keller map is étale, so this is a connected finite
étale cover of \(\mathbf C^2\). Its analytic map is a covering of the
simply connected target and has one sheet. Hence \(L=K\), and normality
of \(R\) gives \(S=R\). The remaining implications follow from the
identity projection, or from coefficientwise normalized trace. \(\square\)

For the terminal consumer choose target polynomials \(g_1,g_2\) with
\(x=g_1(P,Q)\), \(y=g_2(P,Q)\). These are the first two inverse
identities. Substitution shows that \(P(g_1,g_2)-u\) pulls back to zero;
algebraic independence of \(P,Q\) makes it zero in \(\mathbf C[u,v]\).
The same argument separately gives \(Q(g_1,g_2)-v=0\). Scaling back the
initial output normalization transports all four identities.

Theorem 2 is a conditional consumer, not a construction of its hypothesis.
Its proof is dimension independent; therefore the genuine higher-dimensional
control necessarily obstructs such a projection.

## 4. Exact controls and the special source-radial operator

The [three-dimensional control](../../../docs/control-normalization.md)
has \(J_F=-2\) and three distinct points over \((-1/4,0,0)\). Theorem 1
therefore applies to a genuine polynomial Keller nonautomorphism: a linear
commuting projection and compatible polynomial contraction still exist.
This refutes the dimension-independent weak projection bridge. It does not
refute JC2 or an additional genuinely plane-specific implication.

There is also an explicit obstruction to the stronger projection. In the
notation of that control,

\[
g(t)=ct^3-2t^2+bt-2a,\qquad x=2/g'(t),
\]

and its discriminant is
\(\Delta=4b^2-4cb^3-64a+72abc-108a^2c^2\). Then

\[
\operatorname{Tr}(x)=0,\qquad
\operatorname{Tr}(x^2)=\frac{8(4-3bc)}{\Delta}.
\tag{6}
\]

The first formula follows by comparing the quadratic coefficients in the
Lagrange interpolation formula for the constant polynomial one. To see the
second formula directly, let \(t_1,t_2,t_3\) be the roots.
Writing each \(g'(t_i)=c\prod_{j\ne i}(t_i-t_j)\) over the discriminant
gives
\(\sum_i1/g'(t_i)^2=2(4-3bc)/\Delta\). This follows by summing the three
squared opposite root differences and using Vieta's identities. On
\(b=0,c=1\), (6) is \(-8/[a(27a+16)]\), so the trace is not polynomial.
Thus even a vanishing first coordinate trace does not produce the required
module-linear projection.

For comparison, the *prescribed source-radial* homotopy in dimension two
has

\[
h_{\mathrm{rad}}^2(dx\wedge dy)
=\frac{x\,dy-y\,dx}{2}
=\frac{-E(Q)\,dP+E(P)\,dQ}{2},
\quad E=x\partial_x+y\partial_y.
\tag{7}
\]

Membership of this one primitive in \(\Omega_R^1\) is already equivalent
to \(R=S\). Indeed it gives \(E(P),E(Q)\in R\), hence \(E(R)\subset R\).
After centering the outputs, finite spectral projection in \(E\) extracts
their degree-one homogeneous parts inside \(R\). Their coefficient matrix
is invertible by the Jacobian at the origin, yielding \(x,y\in R\).
The converse is immediate. This is the reviewed A0 radial consumer in a
single-form formulation. The arbitrary contraction in Theorem 1 need not
be this prescribed radial contraction.

## 5. FEEC, Maxwell, and the first remaining gap

Primary source checked: Arnold--Falk--Winther,
[arXiv:0906.4325v3](https://arxiv.org/pdf/0906.4325v3), Section 3.3,
pages 26--29, and Section 5.1, pages 49--50. Their cochain projection is
linear, fixes the subcomplex, commutes with \(d\), and is bounded in the
specified Hilbert norm. Theorem 3.4 concerns cohomology; Theorem 3.6 transfers
a Poincaré bound. The polynomial Koszul identity in Theorem 5.1 is
\((d\iota_E+\iota_Ed)\omega=(r+k)\omega\) on homogeneous forms.
None of these conclusions asserts equality of coefficient rings or
compatibility with multiplication by arbitrary target polynomials.

The present polynomial complex has no specified Hilbert completion,
boundary conditions, or coercive estimate. Theorem 1 makes no claim to
construct an analytically bounded FEEC projector. Supplying such analytic
data would still need an explicit implication producing target-ring
linearity, trace regularity, or coordinate membership. Ordinary unweighted
\(L^2\) on the noncompact complex plane does not even contain the nonzero
polynomial functions under discussion.

For a Maxwell/div-curl proposal, (1) identifies the exact polynomial
gradient and curl problem. The coefficient restriction is decisive. The
reviewed [A0 trace-kernel theorem](../../frontier-parallel-20260920/A0/13-algebraic-trace-image-and-kernel-cohomology.md),
with its [scoped review](../../frontier-parallel-20260920/A0/14-luna-review-algebraic-trace-image-and-kernel.md),
gives

\[
H^2_{\mathrm{dR}}(K_0)
=K_0/(D_PK_0+D_QK_0)\simeq\mathbf C^r,
\quad K_0=\ker(\operatorname{Tr}:S\to K),
\]

where \(r\) counts the distinct nonproper image components under its
actual-source adapter. A source-polynomial vector potential need not have
trace-zero coefficients. Ordinary exactness of \(\Omega_S\) or a
contraction preserving \(\Omega_R\) does not remove these classes.

The closest E-generic
[infinity-defect control](../../frontier-parallel-20260920/E-GENERIC/logarithmic-transport-20260920/03-sharp-infinity-defect-and-bounded-kernel.md)
and its [review](../../frontier-parallel-20260920/E-GENERIC/logarithmic-transport-20260920/03-sharp-infinity-defect-and-bounded-kernel-luna-review.md)
also separate a complete bounded transport sector from the nonzero scalar
obstruction. No finite-boundary or trace-zero-sector calculation in this
note supplies its missing bounds at all infinity points.

The exact surviving producer is therefore one of:

- prove an \(R\)-linear cochain retraction, necessarily normalized trace;
- prove the prescribed radial primitive (7) has coefficients in \(R\);
- construct the relevant polynomial primitives inside \(K_0\), including
  all retained and missing boundary constraints of the reviewed consumer.

Each remains open. A new continuation must exploit plane-specific source
information beyond exactness and the coframe to produce one of these
properties. The weak homotopy/projection bridge is exhausted at the scope
proved here; FEEC or de Rham methods as a whole are not retired.

## 6. Exact execution and review boundary

Executed on the stated base:

```text
sage -python research/check_controls.py
PASS: 90 exact assertions, SymPy 1.14.0
checker SHA-256:
775d7a0073a420b1222a655c6fc1008613b68f58ca777a16941cef65f158de7a
```

This existing checker includes the original determinant and all three
collisions, cubic field identities, normalization identities, and four
inverse equations for positive automorphism controls. It does not certify
Theorems 1 or 2. The initial run under system `python3` stopped at its
missing SymPy import; the Sage Python run above completed successfully.

Equation (6) was independently checked by exact multiplication matrices:
in the basis \(1,t,t^2\), use

\[
M=\begin{pmatrix}0&0&2a/c\\1&0&-b/c\\0&1&2/c\end{pmatrix},
\qquad X=2(3cM^2-4M+bI)^{-1}.
\]

SymPy gave \(\operatorname{tr}X=0\),
\(\operatorname{tr}(X^2)=8(4-3bc)/\Delta\), and the displayed
specialization. This is a rational-function computation over
\(\mathbf Q(a,b,c)\); the intermediate chart inverts \(c\), and the
specialization has \(c=1\). No numerical or finite-characteristic argument
is used.

Independent reconstruction should check the unrestricted linear splitting
in Theorem 1, the Leibniz reconstruction (5), localization and trace-pairing
uniqueness in Theorem 2, and the distinction between arbitrary and prescribed
radial contractions. These are author proofs until that review occurs.
