# External-model frontier candidates — 20 September 2026

Status: **CANDIDATE / UNREVIEWED**. These items survived hostile triage of
clean-room Gemini, DeepSeek and Grok outputs. They are recorded to preserve
useful mechanisms, falsifiers and scope corrections. Nothing in this file is
a promoted proof node. Fresh Luna must rebuild any positive claim before use.

Live-main context at creation: \`ca84cd0aa0225c1e4ce393f0b46733ab253516e3\`.

## 1. Source-to-SV: the normal/tangential split is load-bearing

The reviewed/author A0 differential-hull work already separates the normal
derivative \(\xi\) from a tangential derivative \(\eta\) at a target divisor
\(h\). A missing branch contributes a normal principal-part sector
\[
\kappa(E)((h))/\kappa(E)[[h]],
\]
and an M1 pole can give a nonzero normal de Rham residue class. This does not
by itself determine the tangential motion of the boundary parametrization
\[
p_E=P|_E,\qquad q_E=Q|_E.
\]

Candidate Source-to-SV work should therefore target an actual theorem about the
\(\eta\)-action on source-derived residue/restriction data. Informal formulas
that identify a normal residue with \(dq_E/dp_E\) are invalid.

### Hard stops recorded during triage

- \(\operatorname{Tr}_{L/K}(P)=\mu P\) and
  \(\operatorname{Tr}_{L/K}(Q)=\mu Q\); traces of target coordinates cannot be
  M1 witnesses.
- A residue-field quotient \(A\to\kappa(h)\) is not an embedding of
  \(K=\operatorname{Frac}A\); do not manufacture a field trace from it.
- The ambient target derivative \(\partial_P\) holding \(Q\) fixed is not the
  tangent derivative along \(h(P,Q)=0\).
- A divisorial normal residue detects the \(ds/s\) coefficient, not a
  tangential \(dw\) coefficient such as \(q_E'(w)\,dw\).
- A local normal-residue/codifferent model can therefore at most falsify a
  purely local implication; whole-plane polynomiality may remain decisive.

## 2. Conditional integral-linear-form boundary lemma

Let \(Cbar\) be the finite normalization of \(A=\mathbf C[P,Q]\) in
\(L=\mathbf C(x,y)\), with the actual open immersion
\(\operatorname{Spec}\mathbf C[x,y]\hookrightarrow\operatorname{Spec}Cbar\).

**Candidate lemma.** Suppose a nonconstant affine-linear source form
\[
\ell=\alpha x+\beta y+\gamma
\]
is regular at every missing height-one prime. Then \(\ell\in Cbar\). After an
invertible affine source change write \(\ell=y\). For every missing component
\(E\),
\[
y|_E=c_E\in\mathbf C.
\]

Local proof candidate: if
\[
x=s^{-a}(X_0(w)+O(s)),\qquad
y=y_0(w)+O(s),\qquad a>0,
\]
then the coefficient of \(s^{-a-1}ds\wedge dw\) in
\(dx\wedge dy=dP\wedge dQ\) is
\[
-aX_0y_0'.
\]
Regularity at the finite normalization divisor forces \(y_0'=0\).

This is a scoped candidate lemma only. It does **not** imply SV.

### Global residual configuration

For each missing divisor define the regular-direction subspace
\[
R_E=\{(\alpha,\beta)\in\mathbf C^2:
v_E(\alpha x+\beta y)\ge0\}.
\]
A common regular nonconstant linear form exists iff
\[
\bigcap_E R_E\neq\{0\}.
\]
Failure of this intersection need not mean that every component is both-polar:
different one-polar components can have different regular directions.

## 3. Local Newton setup under one integral coordinate

Assume the conditional lemma and fix a missing component \(E\). Put
\[
\widetilde y=y-c_E,
\]
and write
\[
x=s^{-a}\sum_{i\ge0}X_i(w)s^i,\qquad
\widetilde y=s^k\sum_{j\ge0}Y_j(w)s^j,
\]
with \(a,k>0\) and \(X_0Y_0\neq0\). Let
\[
g=\gcd(a,k),\qquad
\tau=x^{k/g}\widetilde y^{a/g},\qquad
\tau_0=X_0^{k/g}Y_0^{a/g}.
\]
The local weight of \(x^i\widetilde y^\nu\) is
\[
\omega(i,\nu)=-ai+k\nu.
\]

The leading two-form coefficient is
\[
-X_0Y_0\bigl(\log(X_0^kY_0^a)\bigr)'
s^{k-a-1}ds\wedge dw.
\]
Therefore the first polar layer gives only the dichotomy
\[
k\ge a+1
\quad\text{or}\quad
\tau_0\in\mathbf C^\times.
\]

### Exact local falsifier of the inequality \(k\ge a+1\)

\[
x=\frac ws,\qquad
y=\frac sw+s^2
\]
has \(a=k=1\), \(\tau_0=1\), and
\[
dx\wedge dy=-2\,ds\wedge dw.
\]
Hence regularity of the volume form does **not** force \(k\ge a+1\).

## 4. Candidate exclusion of nonconstant primitive zero-weight residue

**Candidate theorem, unreviewed.** Under the setup in Section 3, if
\(P,Q\in\mathbf C[x,y]\) are regular at \(E\), \(J(P,Q)=1\), and \(P|_E\) is
nonconstant, then \(\tau_0\) cannot be nonconstant.

Proposed argument to be rebuilt by Luna:

For a fixed weight every face has the form
\[
\rho(x,\widetilde y)f(\tau).
\]
If \(\tau_0\) is nonconstant, it is transcendental over \(\mathbf C\), so a
negative-weight face cannot cancel on \(E\). Thus regular source polynomials
have only nonnegative weights and their weight-zero faces lie in
\(\mathbf C[\tau]\). Write
\[
P=A(\tau)+P_+,\qquad
Q=B(\tau)+Q_+,
\]
with strictly positive-weight remainders. The zero-zero Jacobian vanishes.
The proposed remaining claim is that any nonzero weight-zero contribution to
\(J(P,Q)\) lies in
\[
\tau\,\mathbf C[\tau],
\]
so a constant Jacobian would give
\[
1=\tau_0R(\tau_0),
\]
forcing \(\tau_0\) algebraic over \(\mathbf C\), hence constant.

**Review obligation:** check all tied faces and the claim that a nonzero
constant monomial cannot be produced by brackets involving positive-weight
terms without an illegal negative-weight source monomial.

Do not treat this candidate as established until that review is complete.

## 5. Constant-\(\tau_0\): one-generator graded claims are false

Let
\[
\sigma=v_E(\tau-C),\qquad C=\tau_0.
\]
A tempting claim is that the valuation-zero associated graded is generated by
one element
\[
\rho=x^{\sigma/g'}(\tau-C)^{a/g'},
\qquad g'=\gcd(a,\sigma).
\]
This is false in general.

Exact local counterexample:
\[
a=2,\quad k=3,\qquad
x=s^{-2}w^2,\qquad
\widetilde y=s^3w^{-3}(1+s/2).
\]
Then
\[
\tau=x^3\widetilde y^2=(1+s/2)^2,\quad
\tau_0=1,\quad \sigma=1.
\]
The proposed \(\rho=x(\tau-1)^2\) has boundary class proportional to \(w^2\),
while the source polynomial
\[
F=x^2\widetilde y(\tau-1)
\]
also has valuation zero and boundary class proportional to \(w\). Hence the
graded restriction algebra is not \(\mathbf C[\rho]\).

The next candidate object is therefore the full restriction algebra
\[
\mathcal R_E=
\operatorname{im}\left(
\{F\in\mathbf C[x,y]:v_E(F)\ge0\}\to\mathbf C(E)
\right),
\]
together with its associated graded, normalization and conductor.

## 6. Exact local formal non-SV control

The following formal chart is an exact negative control:
\[
x=\frac ws,\qquad
y=\frac sw+s^2,
\]
\[
P=w^3-\frac{2s}{1+2w},\qquad
Q=w+w^2.
\]
A direct Jacobian calculation gives
\[
dP\wedge dQ=dx\wedge dy=-2\,ds\wedge dw.
\]
At \(E=\{s=0\}\),
\[
y|_E=0,\qquad
v_E(x)=-1,\qquad
p_E=w^3,\qquad
q_E=w+w^2.
\]

This boundary motion is not SV. Indeed
\[
\frac{dq_E}{dp_E}
=\frac{1}{3p_E}w+\frac{2}{3p_E}w^2,
\]
whereas
\[
a(p_E)q_E+\beta(p_E)
=\beta(p_E)+a(p_E)w+a(p_E)w^2.
\]
The basis \(1,w,w^2\) over \(\mathbf C(w^3)\) gives incompatible \(w\) and
\(w^2\) coefficients.

**Scope:** this is local/formal only. \(P,Q\notin\mathbf C[x,y]\); solving the
chart gives the ramified relation
\[
w^2=x(xy-1).
\]
Thus the control proves
\[
\text{local exact volume + one regular coordinate}\not\Rightarrow\text{SV},
\]
and identifies whole-plane polynomiality as load-bearing. It is not a Keller
counterexample and not a finite-normalization source packet.

## 7. Corrected rational non-SV tangential pair

For testing tangential claims without elliptic distractions, use
\[
p(w)=w^3,\qquad q(w)=w+w^2.
\]
Then \(w=(p+q)/(q+1)\) generically, so the image curve is rational and has
normalization \(\mathbf A^1\). The same basis calculation proves non-SV.

This pair may be used in a valid target-DVR/formal control, but by itself it
does not provide:
- a finite extension \(L/K\),
- an M1 source-coordinate trace witness,
- or a polynomial-plane Keller source.

The previously proposed elliptic control is retired: its claimed field trace
was undefined, its missing component did not match the \(\mathbf A^1\) source
record, target-coordinate traces were tautological, and the quadratic
elliptic relation actually satisfies SV.

## 8. AP classification correction from clean-room models

For
\[
\Delta_t+(aT+\beta)\Delta_T=d\,a\Delta
\]
and centered coefficients
\[
\Phi(t,X)=X^d+\sum_{i=2}^d c_i(t)X^{d-i},
\]
the relation
\[
c_i'=i a c_i
\]
does imply, after finite algebraic extension, a common multiplicative scale
\(A(t)\) with
\[
c_i=C_iA^i
\]
for nonzero coefficients. Equivalently the roots move as
\[
\alpha_j=\zeta+\lambda_jA.
\]

Do **not** infer a single collision value. For example
\[
\Delta(t,T)=T^2-[t(t-1)]^2
\]
satisfies AP with
\[
a=(t(t-1))'/(t(t-1)),\quad \beta=0,
\]
and has collisions at both \(t=0\) and \(t=1\).

Current E-GENERIC work already has the stronger finite collision-set
formulation. This item is retained only as a clean-room scope correction, not
as a new E theorem.

## 9. External-model ideas retired by exact triage

Do not reopen unchanged:

- conductor adapter using \(\operatorname{Ann}_{Cbar}(Cbar/B)\): wrong
  inclusion direction, since \(Cbar\subset B\);
- affine \(H^1\) obstruction on \(\operatorname{Spec}B/H^N\): quasi-coherent
  \(H^1\) on an affine scheme vanishes;
- support-only mixed-volume/Ehrhart/cluster closers;
- naive log-Chern baseline \(c_1=c_2=0\) for a compactification of
  \(\mathbf A^2\);
- special horizontal field \(D_0\) as equivalent to existence of a general
  logarithmic lift \(D_0+hD_Q\);
- traces of \(P,Q\) as missing-branch witnesses;
- one nonzero local residue as an automatic global contradiction;
- flat/etale preservation of fibre cardinality across a nonproper locus;
- the claim that a singular target cusp must have a source preimage;
- the universal discrepancy bound \(a_E\le2k_E\);
- single-generator constant-\(\tau_0\) restriction algebra.

## 10. Candidate next experiments

1. Under the conditional common-integral-linear-form hypothesis, compute
   \(\mathcal R_E\), its graded semigroup, normalization and conductor.
2. Insert the exact polynomial identity \(J(P,Q)=1\) into the first nonzero
   layer after all cancelled negative faces and higher normal jets.
3. Determine whether whole-plane polynomiality forces common SV, an affine
   boundary coordinate, or contradiction.
4. In parallel, use the reviewed A0 normal residue module only together with an
   explicit tangential connection; do not infer tangential motion from normal
   residues alone.

These are candidate discovery tasks, not changes to the canonical red-parent
status.
