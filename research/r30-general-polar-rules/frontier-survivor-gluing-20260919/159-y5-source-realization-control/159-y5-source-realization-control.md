# Y5/Y1 source-realization adapter and nonbounding control

20 September 2026. **AUTHOR-PROOF / EXACT-CONTROL-SCOPED; independent Luna
review pending.** This packet attacks the source-realization gap in SC-4 from
the actual finite normalization. It proves the source-labelled compactification
and closed-lift part for an actual polynomial Keller pair, then gives a new
quasi-finite non-Keller control showing that these facts do not force the
nonbounding full-source class or extension required by the SC-4 lemma.

It does not edit PLAN, the proof graph, or the frozen registry, and it does not
claim a JC2 result.

## Claim and inputs

Let

\[
F=(P,Q):U=\mathbb A^2=\operatorname{Spec}B\longrightarrow
Y_0=\mathbb A^2=\operatorname{Spec}R,
\qquad R=\mathbb C[P,Q]\subset B=\mathbb C[x,y],
\]

be a hypothetical polynomial Keller pair. Put $L=\operatorname{Frac}(B)$,
$K=\operatorname{Frac}(R)$, and let $A$ be the integral closure of $R$
in $L$. The reviewed finite-normalization input in `docs/proof.md` gives:

1. $A$ is finite over $R$, $X=\operatorname{Spec}A$ is the actual finite
   normalization, and $\pi:X\to Y_0$ is finite;
2. $U\hookrightarrow X$ is an open immersion, with $Z=X\setminus U$;
3. $D=\pi(Z)$ is the actual nonproper-value locus;
4. over a compact target set disjoint from $D$, the original map is the
   restriction of the proper finite map \(\pi\).

These inputs supply a canonical source-labelled compactification. They do not
make $F$ proper over a tube meeting $D$, because

\[
F^{-1}(T)=\pi^{-1}(T)\cap U
\]

can omit boundary points of the compact set \(\pi^{-1}(T)\).

## What is forced for a target tube

Let \(\sigma\subset D\) be a compact real one-cycle in the smooth locus and
let \(T\) be the closed rank-two-real normal disk tube to (D), restricted
over \(\sigma\), with \(\tau=\partial T\subset Y_0\setminus D\). Thus (T)
is a real three-chain and \(\tau\) is the real two-cycle used by the SC-4
adapter. Since \(\pi\) is
finite, \(\pi^{-1}(\tau)\) is compact. Since \(\tau\cap D=\varnothing\), it
does not meet \(Z\), so

\[
\pi^{-1}(\tau)\subset U.
\]

The branch locus of \(\pi\) is contained in \(D\), because the original
Keller map is etale on \(U\). Hence \(\pi^{-1}(\tau)\to\tau\) is finite
etale; its connected components are finite positive-degree covers.

Its connected components are therefore genuine closed source two-cycles,
labelled by the actual finite normalization, and their positive covering
degrees push forward to the target cycle. This establishes the
source-labelled/closed-lift portion of the SC-4 adapter for an actual source.

It does **not** establish a proper map \(U\to T\): the central fiber over
\(\sigma\) can contain points of \(Z\), and escaping source sequences can
approach them while their target values approach \(\sigma\).

It also does not establish a nonbounding source class. In fact, for the actual
source \(U=\mathbb A^2\),

\[
H_2(U;\mathbb C)=0,
\]

so every compact source two-cycle \(\pi^{-1}(\tau)\) is null-homologous in
the filled source. A target class with nonzero tube period cannot extend to a
closed full-source class whose pullback pairs with that cycle: such an
extension would contradict the vanishing of \(H_2(U)\). Thus the missing
extension/nonbounding hypothesis is not a consequence of finite normalization;
it is the additional substantive input needed by the conditional SC-4 lemma.

## New exact control: a nodal nonproper-value curve

Use the intermediate polynomial map

\[
u=x,\qquad v=xy^2+y,
\]

and then

\[
p=v^2-1,\qquad q=v(v^2-1)+u.
\]

The resulting source map \(F_0=(p,q)\) is dominant and quasi-finite but not
Keller:

\[
J(F_0)=-2v(2xy+1),
\qquad v=xy^2+y.
\]

Set \(z=2xy+1\). The smooth finite normalization is the surface

\[
X_0=\operatorname{Spec}\mathbb C[p,q,v,z]/
\bigl(v^2-p-1,\ z^2-1-4qv+4p(p+1)\bigr),
\]

with $u=q-vp$. The source embeds as the open subset

\[
U_0=X_0\setminus E,\qquad E=\{u=0,z=-1\}\simeq\mathbb A^1_v.
\]

Indeed, for $u\ne0$,

\[
x=u,\qquad y=\frac{z-1}{2u},
\]

and the two displayed normalization equations recover $v$. At $u=0$,
the source has $z=1$, while the omitted component has $z=-1$. The map
\(X_0\to\mathbb A^2_{p,q}\) is finite because $v$ and $z$ satisfy monic
equations.

The omitted boundary maps to the nodal cubic

\[
D_0:\quad q^2=p^2(p+1),
\]

under the normalization parameter

\[
p=t^2-1,\qquad q=t(t^2-1).
\]

The two values $t=1,-1$ map to the node $(p,q)=(0,0)$, and all other
parameter values are smooth points of $D_0$. The rational target two-form

\[
\eta=\frac{dp\wedge dq}{q^2-p^2(p+1)}
\]

has residue on the normalization

\[
\rho=\frac{dp}{\partial_q(q^2-p^2(p+1))}
   =\frac{dt}{t^2-1}.
\]

A small loop around $t=1$, avoiding $t=-1$, has
\(\int\rho=\pi i\ne0\). Hence its normal target tube has a nonzero local
period. Nevertheless the finite preimage of the tube boundary lies in
\(U_0\), and every such source cycle is zero in $H_2(\mathbb A^2)$. The
pullback of \(\eta\) therefore cannot extend as a closed full-source class
with the required nonzero pairing.

For this non-Keller control, choose the loop and its normal tube sufficiently
small that the tube boundary also avoids the extra branch image of the finite
normalization. The \(v=0\) branch has \(p=-1\), while the \(z=0\) branch has

\[
p=v^2-1,\qquad q=v(v^2-1)-\frac1{4v};
\]

at the two node parameters \(v=1,-1\) its \(q\)-values are \(-1/4,1/4\),
away from the selected loop near \((p,q)=(0,0)\). Thus the chosen boundary
has a finite unramified preimage, making the source cycles used in this
control literal closed oriented two-cycles. This extra avoidance is not
needed in the Keller part, where the branch locus is already contained in
\(D\).

This is not one of the earlier synthetic SC-4 controls: it is an explicit
quasi-finite polynomial map with an actual smooth finite normalization, an
open source plane, a nodal nonproper-value curve, and a nonzero target tube
residue. It is deliberately non-Keller, so it is a control against the
inference from source realization alone, not a JC2 counterexample.

## Exact checker and scope

`check_y5_source_realization_control.py` verifies the original polynomial
formulas, Jacobian, finite normalization equations, open-chart inverse,
boundary parametrization, nodal singular locus, escaping source family, and
the nonzero normalized residue at (t=1). It records the logical conclusion
that source-labelled closed lifts are available while a nonbounding/
full-source extension is not forced.

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/159-y5-source-realization-control/check_y5_source_realization_control.py
```

Expected status:

```text
PASS_EXACT_Y5_SOURCE_REALIZATION_CONTROL_WITH_SCOPE
```

## First unsupported bridge

The source-labelled finite normalization and compactified properness are
available for an actual Keller pair. The first unsupported implication is

```text
target tube period + finite-normalization closed lifts
  -> an extended closed full-source class that is nonzero in H_2(A2).
```

For the actual plane source the target of this implication is impossible as a
homology class; what must instead be proved is a boundary/relative-cohomology
identity, residue obstruction, or other source-faithful mechanism that prevents
the pulled-back target class from dying when the omitted boundary is filled.

No independent review of this new packet has yet been performed. No PLAN,
proof-graph, or frozen-registry edit is requested by this task.
