# Independent Luna audit: joint quadratic candidate

Date: 2026-09-22. Review-only report. No author proof, PLAN, graph,
route-ledger, or authoritative status was edited.

## Frozen packet

* Candidate: `research/autonomous-20260922/mu6-joint-quadratic/proof.md`
* Candidate SHA-256: `a5a660541fbb4f13fbc3ae3cb150dd15429bedff8af919e7b2760b28abd1c0f1`
* Requested base: `8f64b9b5b39a5c8edc00d0f447338cb81281fada`
* Requested uncommitted-addition patch digest: `ef10d286b31d46ca46fec8987bb373d285bedede60c8c502c50ac9783c730179`
* Exact Lemma-T source read: `research/unblock-round-20260920/torsion/workers-20260921/RED-mu6-profile/02-result.md`, SHA-256 `bab5c1350c7091362e000f73c393491cb8286b9a3c086589efc2765275ea095d`.
* Exact scoped source review read in full: `.../RED-mu6-profile/review-luna-20260922/review.md`, SHA-256 `9bf96649704cfe3365bd5a7a5e9589c4d61f78554617411ccac24227c718f549`.

Primary literature was checked at the cited versions and pages: García
Barroso--Płoski, arXiv:1208.0913v1, Theorem 2.2 (printed pp. 9--10),
Moh--Ephraim Pencil Theorem 8.4 and Remark 8.5 (printed p. 31, continuing
onto p. 32), and Embedding Line Theorem 6.9 (printed p. 23); Lamy's Jung
translation, Theorem 2 p. 1 and §4.2 p. 15; Stacks tags 03GS,
Theorem 29.57.1, and 00R3, Lemma 10.128.1.

## Verdict

**VERDICT: REPAIR.** The candidate's geometric theorem and its scoped

`(2m,km)`, `m >= 5` odd, `k >= 3` odd, and at least seven intrinsic nodes

consumer are mathematically sound after one exact local replacement. There
is no counterexample to the full claim in the frozen hypotheses. The first
unsupported inference is the use of the strong triangle inequality alone to
propagate the initial contact (c=(de-2)/(de)) through both pencils. The
strong triangle inequality permits contact values (c,1,1), so the sentence
“the smaller contact must stay (c)” does not follow from Theorem 2.2.
The missing implication has a short valuation proof under the same
hypotheses, given below. All later bridges survive conditionally on that
replacement and on the already scoped Lemma-T review.

## Bridge audit

### 1. Translated intersections: REPAIR

Let (F,G) be the homogenizations of (f,g), of degrees (d,e), and let
(Z=0) be the line at infinity. If the infinity centers differ, all
translates have the same disjoint infinity supports. Bézout and the original
finite length two then give (de=2) and finite length two for every pair.

Suppose the center is the same point (O). Degree-one members are direct;
for degrees (>1), Theorem 8.4 plus Remark 8.5 apply over (mathbb C)
(“permissible” is automatic in characteristic zero), so every translated
projective curve has one infinity branch. Write (A_a) and (B_b) for the
branches of

\[
 F-aZ^d=0,\qquad G-bZ^e=0.
\]

The original pair has

\[
 I_O(A_0,B_0)=de-2.
\]

On a normalization parameter of (B_0),
\(\operatorname{ord}(Z)=e\), hence
\(\operatorname{ord}(Z^d)=de\), whereas
\(\operatorname{ord}(F)=de-2\). Therefore

\[
 I_O(A_a,B_0)=\operatorname{ord}(F-aZ^d)=de-2
 \quad\text{for every }a.
\]

Now parameterize (A_a). It has \(\operatorname{ord}(Z)=d\), and the
previous equality gives \(\operatorname{ord}(G)=de-2<de=
\operatorname{ord}(Z^e)\). Thus

\[
 I_O(A_a,B_b)=\operatorname{ord}(G-bZ^e)=de-2
 \quad\text{for every }a,b.
\]

Bézout then gives affine intersection length (de-(de-2)=2), including
nonreduced fibres. This is the exact replacement for the invalid STI-only
step. It also rules out coincident translated curves. The Moh--Ephraim
input remains needed to know that the translated infinity germs are single
branches; the STI itself is no longer load-bearing in this propagation.

### 2. Constant length to finite flat degree two: PASS, with an omitted
algebraic-explicitness sentence

Equation (4) makes every closed fibre nonempty of scheme length two. Hence
(f,g) are algebraically independent, (A=\mathbb C[f,g]\cong
\mathbb C[u,v]), and the finite-type map is quasi-finite (fiber-dimension
criterion; closed fibres are all zero-dimensional). Let \(\overline B\) be
the integral closure of (A) in \(\operatorname{Frac}(B)). The field
extension is finite, normalization is finite, and \(\overline B\subset B\)
because (B=\mathbb C[X,Y]) is normal. Zariski's Main Theorem (03GS)
identifies \(\operatorname{Spec}B\) with an open subscheme of
\(\operatorname{Spec}\overline B\).

The generic point lies in this open, so a general closed fibre of the finite
normalization is the same as the corresponding (B)-fibre; its rank is
therefore two. A normal two-dimensional finite (A)-algebra is
Cohen--Macaulay (normal implies (S_2) and dimension is at most two).
Stacks 00R3, Lemma 10.128.1, applied at closed points of the smooth
surface \(\operatorname{Spec}A\), gives flatness; localization handles
nonclosed points. Thus every closed \(\overline B\)-fibre has length two.
The open (B)-fibre already has length two, so it cannot omit any local
Artinian component. A nonempty finite-type closed complement would contain a
closed point, contradiction. Therefore (B=\overline B), and (G) is
finite flat of degree two.

The candidate's conclusion is correct; the report's only requested repair
here is to spell out algebraic independence, quasi-finiteness, and the
generic-rank argument rather than saying only that “common closed-fibre
length” gives the field degree.

### 3. Deck action, linearization, and the invariant ring: PASS

The finite flat degree-two extension is separable in characteristic zero.
Its unique nonidentity field automorphism preserves (B=\overline B), so
it is an actual polynomial involution \(\sigma\) of the original plane.
Moreover

\[
 B^\sigma=\operatorname{Frac}(A)^\sigma\cap B=A
\]

because an invariant element is in \(\operatorname{Frac}(A)\), integral
over the normal ring (A).

Lamy's exact Van der Kulk amalgam (Theorem 2 p. 1 and §4.2 p. 15) implies
that a finite-order element is conjugate into the affine or elementary
factor: a cyclically reduced word of length at least two has powers of
strictly increasing reduced length. Affine involutions translate to a fixed
point and diagonalize. For an elementary involution
\((x,y)\mapsto(ax+P(y),by+c)), translating (y) to its fixed point and
using (aP(y)+P(by)=0) gives the same diagonal alternatives by the explicit
coordinate changes in the candidate.

The \((-x,-y)\) alternative is impossible: its invariant ring
\(\mathbb C[x^2,xy,y^2]\) is singular at the origin (cotangent dimension
three), whereas (A\cong\mathbb C[u,v]) is regular. Thus, after exchanging
coordinates, \(\sigma=(x,-y)\), and

\[
 \mathbb C[f,g]=B^\sigma=\mathbb C[x,y^2].
\]

This is an actual target-plane coordinate statement, not an abstract adapter.

### 4. Nodal normalizations, parity, and quotient-line embeddings: PASS in
the stated extra scope

For (C_i=\{c_i=0\}), base-changing the finite flat map to the axis
\(A/(c_i)=\mathbb C[c_j]\) gives rank two. Hence the induced involution on
the irreducible curve and its \(\mathbb A^1\)-normalization is nontrivial.
After choosing the fixed normalization parameter,

\[
 x|_{C_i}=P_i(t_i^2),\qquad y|_{C_i}=t_iH_i(t_i^2).
\]

Reynolds exactness and
\((c_i)\cap B^\sigma=c_iB^\sigma\) give

\[
 (B/(c_i))^\sigma=A/(c_i)=\mathbb C[c_j].
\]

The pullback (c_j|_{C_i}) has polynomial degree two because the two
mutual intersections are smooth and have total finite intersection number
two. After affine normalization it is (t_i^2=s), yielding the exact
equality

\[
 \mathbb C[P_i(s),sH_i(s)^2]=\mathbb C[s].
\]

Thus this is a genuine polynomial embedding of the quotient line, not merely
the existence of a degree-two element. The coordinate ring is
\(\mathbb C[t_i^2,t_iH_i(t_i^2)]\). Immersion excludes (H_i(0)=0); ordinary
nodes force the nonzero roots of (H_i) to be simple, and the embedding
forces their (P_i)-values to be distinct. Consequently

\[
 \delta_i=\deg H_i,\qquad \deg_t y=2\delta_i+1,
\]

and all intrinsic nodes lie on the common fixed line (y=0). The fixed-line
factorization and \(\gcd(b_1,b_2)=1\) in §5 are also valid: a common fixed
point would make the degree-two fibre a single ramified length-two point,
contrary to the two distinct transverse mutual points.

### 5. Actual target descent and the scoped \(\mu=6\) consumer: PASS-WITH-SCOPE

The quotient-line embedding is subject to the exact Abhyankar--Moh theorem
(García Barroso--Płoski Theorem 6.9, p. 23), so (m=\deg P_i) and
(n=2\delta_i+1) satisfy (m\mid n) or (n\mid m). If (n\mid m),
the actual ambient shear

\[
 (x,y)\longmapsto (x-\lambda y^{2m/n},y)
\]

commutes with \(y\mapsto-y\) and strictly lowers (m), while preserving
the quotient embedding. (m=0) is impossible because
\(\mathbb C[sH_i(s)^2]\ne\mathbb C[s]) for (n\ge3). Iteration therefore
ends with (0<m<n), (m\mid n); both are odd and (n=km) with odd
(k\ge3). The original target-plane degree pair is then

\[
 (\deg_t x,\deg_t y)=(2m,km).
\]

For the reviewed actual \(\mu=6) profile, each shear is a genuine target
automorphism. Postcomposing the original Keller map transports the component
labels, local indices, determinant, and source hypotheses. No lift of the
quadratic map (G=(f,g)), its reflection, or the quotient automorphism to
the Keller source is used.

The exact RED Lemma-T source and its full scoped review were read, including
the local line-word and Theorem-E hypotheses. Its reviewed scope gives
\(2m\ge6+g_{\mathrm{direction}}\ge6\), hence odd (m\ge3). If (m=3),
then (n=3k\ge9), \(\delta_1\ge4\), and the degree-six coordinate is
forced by the quotient embedding to be (P_1(t^2)). A critical point of the
cubic (P_1) is at smooth branches (at a root of (H_1), the embedding
forces (P_1'\ne0)); it gives either a bitangent, two order-at-least-three
contacts, or order-at-least-four contact at (t=0). The reviewed Lemma-T
bitangent consumer then contradicts the generic degree-six line data. Hence
\(m\ge5\), and

\[
 \delta_1=(km-1)/2\ge(15-1)/2=7.
\]

This use inherits exactly the RED review's two prose scope repairs: the
tangent-at-a-node word must be stated as the local torus word (the
bitangent contacts used here are smooth), and the no-graph input is needed
for the initial projection-degree lower bound. The unreviewed general
\(\rho_i\) formula and residual Abhyankar--Moh classification are not used.

## Independent behavioral oracle

The standalone oracle is
[`independent_oracle.py`](./independent_oracle.py), with receipt
[`oracle-receipt.txt`](./oracle-receipt.txt).

* Oracle SHA-256: `2a2c39b593399b6f82b79476f24ec533ceb3a72046da7062a3713ca764529fe1`.
* Command: `/Users/ert/code/infra/.venv/bin/python -B independent_oracle.py`.
* Runtime: Python 3.14.6, SymPy 1.14.0.
* Actual result: 33 check PASS lines plus terminal PASS, zero failures.

The checks independently reproduce the candidate's positive free-quadratic
control in the correct reflection frame

\[
V=y^2-4x^3+4x,\quad P(V)=V^3-2V,
\quad f=x-P(V),\quad g=V-8/(3\sqrt3),
\]

including the `(6,9)` and `(2,3)` parametrizations, four simple nonzero C1
node roots, the monic quadratic relation, the fixed-line restrictions
\(x(8x^4-12x^2+3)^2\) and
\(-4(x-\rho)^2(x+2\rho)), distinct transverse origin fibre, and the two
bitangent contacts. It also checks a different-centre one-place toy pair
and the requested negative mutation

\[
 (x,(x-1)y^2-1),
\]

whose special zero fibre has length two but whose second curve normalizes to
\(\mathbb C^*\), has two projective infinity support points, and has the
positive-dimensional translated fibre (x=1) over ((1,-1)). These are
control evidence only, not a universal proof.

## Conditional suffix that survives

After inserting the valuation replacement in §1, Sections 2--5 and the
target-descent consumer in §6 remain valid at their stated hypotheses. The
candidate still does **not** exclude the complete \(\mu=6\) profile: its
remaining joint almost-square constraint/residual source adapter is openly
unproved. The report therefore promotes neither the profile exclusion nor
the unrestricted Jacobian Conjecture.

## Unnecessary dependencies and non-claims

* The STI is not needed for contact propagation once the valuation argument
  is inserted, although Moh--Ephraim is still needed for the one-branch
  translated germs.
* The finite quadratic map (G=(f,g)) is not a Keller map and is never
  substituted for the original source.
* No source-level deck lift, monodromy realization, residual-source
  exclusion, or universal JC2 proof is claimed.
* The standalone oracle does not verify the external source adapters or
  Theorem-E compactification.

## Reopening condition

Reopen this audit only if the candidate changes the one-place/finite-length
hypotheses, the exact target automorphism used in descent, or the scoped
Lemma-T input. The next distinct mathematical input is a proof or refutation
of the residual joint constraint; it is not another STI or quadratic-ring
control.
