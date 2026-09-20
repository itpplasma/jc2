# Source-faithful van Kampen and Hurwitz controls

20 September 2026. **EXACT-COMPUTATION-SCOPED; independent Luna review
pending.** This packet supplies two literal polynomial-plane records. It is
an adapter control for Y3 (filling) and Y4 (branch transport), not a record
for a hypothetical Keller counterexample.

## Automorphism control

Take

\[
 F_A(x,y)=(u,v)=(x+y,y),\qquad J(F_A)=1,
\]

and use the target line (D_A=(u=0)). Both target and source complements
have one meridian:

\[
 \Gamma_A=\langle a\rangle\simeq\mathbf Z,
 \qquad H_A=F_{A*}\pi_1(\mathbf A^2-(x+y=0))=\langle a\rangle.
\]

The source meridian maps to (a), the one-sheet Hurwitz action is trivial,
and filling the retained meridian gives (H_{\mathrm{fill},A}=1). With the
standard projective ordering, the source infinity relation is
(a\lambda_\infty=1), so the source infinity word is (a^{-1}).

This is a positive Keller control: it shows that a complete source record can
have trivial filling even when a target complement meridian is present.

## Non-Keller quasi-finite control

Take

\[
 F_N(x,y)=(u,v)=(x^2,y^2+x),
 \qquad J(F_N)=4xy.
\]

The map is finite of generic degree four. Its target branch divisor is

\[
 D_N=(u=0)\cup(u-v^2=0),
\]

and the literal pullback is

\[
 F_N^*\bigl(u(u-v^2)\bigr)=-x^2y^2(2x+y^2).
\]

Thus the source complement removes the three literal curves
(x=0), (y=0), and (c=2x+y^2=0). Projecting to (v), the two finite
target punctures (0,v^2) braid by (σ^4) around (v=0), giving the
source-faithful presentation

\[
 \Gamma_N=\langle a,b\mid (ab)^2=(ba)^2\rangle.
\]

For the four roots of (x^2=u, y^2=v-x), the literal sheet action is

\[
 \rho(a)=(12)(34),\qquad \rho(b)=(13),
\]

which is transitive and satisfies the displayed relation. Schreier
representatives (1,a,b,ba) give the based source subgroup (H_N) with
generators

\[
 \alpha=a^2,\quad \beta=aba^{-1},\quad \gamma=b^2,
 \quad \delta=ba^2b^{-1},\quad
 \epsilon=bab a^{-1}b^{-1},
\]

and relators

\[
 \beta\alpha\delta^{-1}\epsilon^{-1},\quad
 \alpha\epsilon\alpha^{-1}\beta^{-1},\quad
 \epsilon\delta\gamma\alpha^{-1}\beta^{-1}\gamma^{-1},\quad
 \delta\gamma\beta\gamma^{-1}\delta^{-1}\epsilon^{-1}.
\]

The literal source meridians are

\[
 \mu_x\mapsto\alpha,\qquad \mu_y\mapsto\gamma,qquad
 \mu_c\mapsto\beta.
\]

The target infinity word is

\[
 \lambda_T=(ab^2)^{-1}.
\]

Since (ho(\lambda_T)=\rho(a)), it has no one-turn closed lift on sheet
one. The source infinity word is

\[
 \lambda_X=(\mu_x\mu_y\mu_c^2)^{-1}
 \mapsto(\alpha\gamma\beta^2)^{-1}.
\]

Finally,

\[
 H_{\mathrm{fill},N}
 =H_N/\langle\!\langle\alpha,\beta,\gamma\rangle\!\rangle=1.
\]

Indeed the second relator gives (epsilon=1), the first then gives
(delta=1), and the remaining relators are trivial. This is a literal
source record, including the based subgroup, filling meridians, sheet
transport, and infinity words.

## Scope and first unsupported bridge

The checker verifies the polynomial identities, finite-map/branch data,
permutation relation and transitivity, Schreier relator reduction, filling,
and infinity-word tests. The controls do not supply a retained/missing
normalization record for an actual nonproper Keller source. The first open
implication remains

\[
 \text{arbitrary hypothetical Keller source}
 \longrightarrow
 \text{a source-faithful }(\Gamma,H,H_{\rm fill})
 \text{ and globally transported retained words}.
\]

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/167-y3-y4-source-faithful-controls/check_source_faithful_controls.py
```

Expected output: `PASS_EXACT_SOURCE_FAITHFUL_VK_HURWITZ_CONTROLS`.
