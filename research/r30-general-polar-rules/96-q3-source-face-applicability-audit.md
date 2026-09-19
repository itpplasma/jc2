# q=3 source/face applicability: actual-scale lemma and exact boundaries

19 September 2026. **DISCOVER / EXACT-COMPUTATION-SCOPED.** This note audits
the first open implication in `R27_Q3_SOURCE_TO_CHART_BRIDGE`. It does not
edit `PLAN.md` or `docs/proof-graph.yaml`, and no displayed control is a legal
Keller pair.

## Frontier packet

The intended source-faithful implication is

```text
literal q=3, ell=0, r=2 RNS/native hypotheses
  => maximal-span [0,4]x[0,6] face, actual Q scale/corner,
     nonzero direct m=1 residual, and removable constant prefix.
```

Notes 22/25 identify the missing passport-to-packet implication. Note 85
proves an actual-scale top-row consequence, while note 94 records the
advertised-box degree-drop boundary. The present result keeps those notions
separate.

Frozen base and control hashes:

```text
9524b9ccf220b0ed7a14ebfe19e24ef4d58c2945
cfddac04396cb877334d42d1aeff22e2b4c35a6c0044d97fdc922dfe8cf924b2  85-q3-repeated-profile-closure.md
38db9bee581eb8adb75abd93d504a4eb0e76bde905a0f0ab2bc4b00e40bcf5aa  check_q3_repeated_profile_closure.py
6adfa02d6c071706d3fec412a27f7d3533d7feade694db4b01520539c081de83  94-q3-collision-lower-row-scale-obstruction.md
e9fe4847015335af32d7e233a70ff983826b9e97a36e3b082af2c8083039f9f0  check_q3_collision_lower_rows.py
82aa7c68e06fdd54fdc6ffefc8a329296a844b3f716e845fa06e51996ff7ebd3  22-q3-rns-source-bridge-audit.md
adbcd3861df7b001897f70d02ca4eaeff3aa253e16845f696d3948e7c3346f4c  25-q3-source-bridge-current-main-obstruction-luna-review.md
```

## 1. Source-faithful actual-scale sublemma

Assume the literal P rectangle has attained corner
`[x^4 y^6]P=1`, and let (Q_d) be the nonzero homogeneous top part of an
actual polynomial mate (Q), with (J(P,Q)=1). The unique degree-ten top
monomial gives

\[
 P_{\mathrm{top}}=x^4y^6=H^2,
 \qquad H=x^2y^3.
\]

The highest homogeneous Jacobian row is

\[
 J(H^2,Q_d)=0.
\]

Since the polynomial ring is a domain,

\[
 J(H,Q_d)=x y^2(2y(Q_d)_y-3x(Q_d)_x)=0.
\]

On the homogeneous monomial (x^iy^j), the parenthesized operator has
eigenvalue (2j-3i). Therefore every nonzero top monomial has

\[
 (i,j)=(2m_*,3m_*),
 \qquad d=5m_*.
\]

Consequently

\[
 Q_d=\beta_*(x^2y^3)^{m_*},
 \qquad \beta_*\ne0.
\]

This is an exact source-level implication, but only for the *actual* degree
scale (m_*=\deg(Q)/5). If the reduced q=3 condition is the exact degree
interface (gcd(10,5m_*)=5), then

\[
 \gcd(2,m_*)=1,
\]

so (m_*) is odd and the actual northeast Q corner is nonzero. The argument
does not identify (m_*) with an advertised upper rectangle scale.

## 2. Exact advertised-box degree-drop control

Let

\[
 H_0=x^2y^3-y^2,\qquad P_0=H_0^2+x,
 \qquad Q_k=P_0^k.
\]

Then (Q_k) is supported in
`[0,4k]x[0,6k]`, has actual degree (10k=5(2k)), and

\[
 J(P_0,Q_k)=0.
\]

Embed this exact native-supported non-Keller shadow in the larger advertised
scale (S=2k+1). It lies in `[0,2S]x[0,3S]`, but its advertised northeast
coefficient `[x^(2S)y^(3S)]Q_k` is zero. Thus support bounds and homogeneous
opposite rows do not force the advertised Q corner, actual scale, or a
nonzero inhomogeneous residual. This is the same degree-drop mechanism as
note 94, not a Keller counterexample. A genuine mate cannot evade the
actual-scale top-row lemma; it must instead be shown to attain the advertised
scale before odd-parity conclusions are consumed.

## 3. The direct residual and prefix are independent hypotheses

In the normalized packet-13 coefficient family, the exact first direct row
is

```text
lambda = b1 + d0.
```

The face, rectangle, and coefficient relations leave (b_1,d_0) free. The
specialization (b_1=d_0=0), with all other lower free coefficients zero,
is the exact polynomial

\[
 P_{\lambda=0}=x^4y^6-2x^2y^5+y^4=(x^2y^3-y^2)^2.
\]

It has the normalized corner and packet support but zero direct residual and
is not a submersion/Keller source. Therefore (lambda\ne0) is an additional
leakage hypothesis unless it is made definitional by the passport sector; it
is not a consequence of support/face equations.

For the prefix boundary, put

\[
 K=y^2(x^2y-1)+y+xy,
 \qquad P_{\mathrm{pref}}=K^2+K+x.
\]

This P-only control has support `[0,4]x[0,6]` and corner coefficient one. In
the toric chart (x=tZ, y=t^{-2}Z^{-1}),

\[
 t^4K=\frac{Z-1}{Z^2}+\frac{t^2}{Z}+t^3.
\]

Writing (Z=1+a_2t^2+a_3t^3+O(t^4)), the first two coefficients of the
root equation are (a_2+1) and (a_3+1), so

\[
 Z=1-t^2-t^3+O(t^4).
\]

The common prefix is genuinely nonconstant. Under a legal diagonal scaling,
an old prefix (h(T)=\alpha+cT^k+\cdots) becomes

\[
 h_{\mathrm{new}}(t)=\alpha^{-1}h\!\left(\frac{t}{ab}\right),
 \qquad
 [t^k]h_{\mathrm{new}}=\frac{c}{\alpha(ab)^k}\ne0,
\]

so diagonal normalization cannot remove it. A T-dependent recentering is
generally rational in the source coordinates. This exact control shows that
support, face shape, and polynomial approximate-root data do not imply a
removable constant prefix.

## Result and first missing hypothesis

The full Keller top row supplies a useful source-faithful sublemma: once the
P corner and the **actual** Q degree are attained, it forces the Q corner and,
on the exact reduced r=2 interface, odd actual scale. It does not supply the
advertised-scale identification when only an upper rectangle is given.

The maximal-span face, nonzero direct m=1 residual, and constant prefix remain
separate source hypotheses. Notes 22/25 correctly identify the first open
bridge as their derivation from an arbitrary literal q=3 passport. The exact
controls above are non-Keller/support controls: they isolate the degree-drop,
(lambda=0), and nonconstant-prefix boundaries without producing a legal
source falsifier.

```text
MODE / RESULT: DISCOVER / exact actual-scale sublemma plus scoped obstruction
CLAIM AND SCOPE: P_top=x^4 y^6 and J(P,Q)=1 force
  Q_top=beta*(x^2 y^3)^m_* with beta!=0; exact reduced r=2 then forces m_*
  odd. Advertised boxes, lambda, and prefix behavior are not thereby fixed.
EVIDENCE: homogeneous top-row operator; Q=P_0^k degree-drop shadows;
  packet lambda=b1+d0 specialization; P_pref nonconstant-prefix identity.
FIRST GAP: broad literal q=3 passport => maximal-span face, attained
  advertised Q scale/corner, nonzero direct residual, and constant prefix.
SURVIVING CONDITIONAL SUFFIX: after actual-scale/corner and packet face/direct
  hypotheses are supplied, note 85/79 opposite-face deductions may be used at
  their recorded scope; collision and lower-row boundaries remain separate.
NON-CLAIMS: no legal Keller counterexample, no passport-to-packet theorem,
  no prefix-removal theorem, no q=3 closure, and no JC2 conclusion.
NEXT DISTINCT ACTION: independently review this source-faithful split; then
  either prove the missing actual-scale/source hypotheses or retain the bridge
  as open while treating degree-drop and lambda/prefix strata separately.
```

Reproduce the exact controls with:

```text
python3 research/r30-general-polar-rules/check_q3_source_face_applicability.py
```
