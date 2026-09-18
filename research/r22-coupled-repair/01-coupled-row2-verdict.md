# R22 coupled `A<B`: repaired `(r,s)=(2,3)` row-2 obstruction

Status: AUTHOR PROOF / OPEN pending independent review. This packet records a
finite local calculation; it is not a JC2 proof and does not generalize the
conclusion beyond the scope stated below.

## Scope and question

Use the native coefficient rows

\[
 E_k=\sum_{i+j=k}\bigl((AA-i)p_iq_j'-(BB-j)p_i'q_j\bigr)
\]

for the oblique `A<B` chart at a simple root `C(alpha)=0` of the common edge.
Set `AA=r delta`, `BB=s delta`, and assume rows 1 and 2 are homogeneous. The
R20 residue relation at the same root is

\[
 \Delta(\alpha)=p_1(\alpha)C''(\alpha)-p_1'(\alpha)C'(\alpha)=0.
\]

The R21 checker originally reported `11/17`; its failures were checker defects:
the vanishing unknown was declared nonzero, the local row-2 solve left `AA,BB`
symbolic, the survivor evaluation replaced a function by zero inside its
derivative, and the identity control integrated the wrong function. Those
defects are repaired in `research/r21-coupled-ab/check_coupled.py`.

## Independent row evaluation

Write `zeta=y-alpha`,

\[
 C=c_1\zeta+c_2\zeta^2+O(\zeta^3),\quad c_1\ne0,
\]

and write `q_0=p_1(alpha)`, `q_1=p_1'(alpha)`. Row 1, after putting

\[
 d_1=rq_1-\beta s C^{s-r}p_1,
\]

has the exact factor

\[
 C^{r-1}\{\delta C d_1'-(s\delta-1)C'd_1\}=0.
\]

At a simple root its lowest nonzero `zeta` coefficient forces
`d_1(alpha)=0`; since `s>r`, this is `r q_1(alpha)=0`. Thus the row-1
polynomial branch has `q_1(alpha)=0` for every `p_1`, including the residue
survivor `p_1=lambda C'`.

For `(r,s)=(2,3)`, substitute `AA=2 delta`, `BB=3 delta` directly into the
raw row-2 formula and use the row-1 polynomial solution

\[
 q_1=\frac{3\beta}{2}C p_1.
\]

If `q_2` is regular at `alpha`, the constant term of row 2 is

\[
 \frac{3\beta}{2}(2\delta-1)c_1 q_0^2. \tag{1}
\]

Because `beta != 0`, `c_1 != 0`, and `delta>=1`, equation (1) forces

\[
 p_1(\alpha)=q_0=0. \tag{2}
\]

The checker also includes a Laurent diagnostic, with `q_2=Q_{-1}/zeta+O(1)`.
The same row then forces

\[
 Q_{-1}=\frac{3\beta q_0^2}{8c_1},
\]

independently of `delta`. This is not an allowed solution for polynomial `Q`;
it identifies exactly the pole that would be needed to cancel (1).

Finally, combining (2) with `Delta(alpha)=0` gives

\[
 0=2c_2q_0-c_1p_1'(\alpha)=-c_1p_1'(\alpha),
 \qquad p_1'(\alpha)=0. \tag{3}
\]

Thus the coupled row genuinely upgrades the R20 relation on this scoped
`(2,3)` simple-root branch: it gives double vanishing of `p_1` at every such
root. The upgrade is still only a local finite-row consequence.

## Boundary controls and limits

The repaired checker passes `22/22` exact checks, including direct regression
of rows 1 and 2 against the established native formulas, the `A=B` residue
specialization, the identity map, the rational bracket-one control (whose `Q`
has a genuine pole), and the `r=1` vacuity control. The `(r,s)=(2,5)` diagnostic
passes with no forced pole, so the mechanism is specifically tied to the range
`r<s<2r`; it cannot be advertised for all unequal exponents.

No endpoint or higher-row propagation is proved here. No universal divisibility,
global root count, or JC2 closure is claimed. The next legitimate step is an
independent review and, only if it survives, a separately scoped attempt to
propagate the double-vanishing condition through complete rows.

## Novelty audit against R17 half-divisibility

This local implication is not a duplicate of `R17_RNS_HALF_DIVISIBILITY`.
That theorem uses the native x-edge expansion

\[
 P=\sum_i x^{ru-i}p_i(y),\qquad p_0(y)=a(y)^r,
\]

and proves `a(y)^r | p_1(y)^2`; for `r=2` it gives `a(y)|p_1(y)`.
The present objects are instead the coefficients in the primitive oblique
Laurent chart

\[
 x=t^{A_0}z^{m_0},\qquad y=t^{-B_0}z^{n_0},qquad
 P=t^{-r\delta}\bigl(C(z)^r+p_1^{\rm obl}(z)t+\cdots\bigr).
\]

For the selected `A_0=1,B_0=2` chart, `m_0=1,n_0=-1`, so an original
monomial `x^h y^k` becomes `t^{h-2k+r\delta}z^{h-k}` after factoring the
edge. The literal closed RNS rectangle permits negative `t` and `z` exponents
in general; note 03 explicitly retains Laurent coefficients and requires the
inverse support test. Therefore neither `C(z)` is identified with the native
`a(y)` nor `p_1^{obl}(z)` with the native x-row `p_1(y)` by any established
adapter. The native half-divisibility theorem cannot be transported through
this non-polynomial toric presentation: its proof uses polynomial native rows
and the native all-row endpoint, while the oblique forcing carries the density
factor `t^{K+A_0-B_0}z^{m_0+n_0-1}`.

Accordingly, the conclusion here is genuinely stronger as a *different local
oblique coefficient constraint*: in the `(2,3)` oblique sector it forces
`p_1^{obl}(alpha)=0` and then its residue relation forces the derivative to
vanish. It does not strengthen the native statement at the same root, and it
does not imply any global divisibility of the original native `p_1(y)`.
