# Zariski–Main curve map: factorization and scoped no-go

**Disposition: NARROWED.** The original Keller map induces a quasi-finite
étale map on the preimage of the smooth part of \(\Gamma_3\). Zariski–Main
gives a finite completion after deleting an exact finite set of source
points. This controls retained source branches away from that set, but does
not enumerate the same-point incidence at missing primes or any off-line
cubic zero. The route therefore leaves the actual \(B\)-incidence target open.

## Carrier and exact curve-map factorization

Fix the admitted original polynomial pair
\(F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2_{P,Q}\), with \(J(F)=1\), its
retained open in the finite normalizer, and its actual irreducible third
component \(\Gamma_3\). Put
\[
 C=\Gamma_3^{\rm sm},\qquad E=F^{-1}(C),\qquad f=F|_E:E\longrightarrow C.
\]

The Jacobian condition makes \(F\) étale, hence \(f\) is étale and
quasi-finite. Every one-dimensional irreducible component \(E_\alpha\) maps
dominantly to \(C\): a curve mapped to a point would give a positive
dimensional fibre of the quasi-finite map. Since \(E_\alpha\) and \(C\) are
smooth curves, \(E_\alpha\) is normal. Let \(K_\alpha=\mathbb C(E_\alpha)\)
and let
\[
 \bar E_\alpha=\operatorname{Norm}_{K_\alpha}(C)
 =\operatorname{Spec}_C\bigl(\overline{\mathcal O_C}^{\,K_\alpha}\bigr).
\]

The normalization is finite over the smooth affine curve \(C\). The
quasi-finite birational map \(E_\alpha\to\bar E_\alpha\) is an open
immersion, giving the exact factorization
\[
 E_\alpha\ \lhook\joinrel\longrightarrow\ \bar E_\alpha
 \xrightarrow{\ \bar f_\alpha\ } C,
 \qquad \bar f_\alpha\text{ finite}.
\]

Its omitted source set and omitted target values are
\[
 \Sigma_\alpha=\bar E_\alpha\setminus E_\alpha,\qquad
 S_\alpha=\bar f_\alpha(\Sigma_\alpha),\qquad
 S=\bigcup_\alpha S_\alpha.
\]
Each \(\Sigma_\alpha\) is finite, so \(S\) is finite. These definitions are
the exact sets for the fixed source. The capsule supplies no explicit \(F\),
so their members cannot be numerically enumerated here. On
\(C^\circ=C\setminus S\), the whole finite completion is present in the
source. Set \(\bar E=\bigsqcup_\alpha\bar E_\alpha\) and
\(\bar f=\bigsqcup_\alpha\bar f_\alpha\); then
\[
 \bar f^{-1}(C^\circ)=E|_{C^\circ}\longrightarrow C^\circ
\]
is finite étale. Any branching of the finite completion and every failure
of properness of the restricted source map lie over \(S\); \(S\) is exactly
the nonproper-value set of \(f\). In particular this does not assume
\(E\to C\) is finite on all of \(C\).

Write \(Y_C=Y\times_{\mathbb A^2_{P,Q}}C\). It is finite, hence proper,
over \(C\). The map \(E_\alpha\to Y_C\) extends uniquely from
\(\bar E_\alpha\) by the valuative criterion. For the chosen proper common
resolution \(\mathcal X\to Y\), its base change over \(C\) is also proper,
so the based map extends there as well. Thus a completion point
\(z\in\bar E_\alpha\) has a specified image over its target value. To
obtain a branch label \((j,\gamma)\), this image must be the same
normalizer-resolution point used by the branch relation. Equality of
target values alone does not give that label.

## Infinity and the points omitted from the curve map

Let \(\widehat C\) be the smooth projective completion of \(C\) and put
\(D_C=\widehat C\setminus C\). This finite set includes infinity and the
normalization preimages of any affine singular points removed in forming
\(\Gamma_3^{\rm sm}\). Normalize \(\widehat C\) in each \(K_\alpha\),
obtaining a finite map \(\widehat f_\alpha:\widehat E_\alpha\to\widehat C\)
of degree \(d_\alpha=[K_\alpha:\mathbb C(C)]\). Its full boundary
is
\[
 \widehat E_\alpha\setminus E_\alpha
 =\widehat\Sigma_\alpha\ \sqcup\ \widehat f_\alpha^{-1}(D_C),
\]
where \(\widehat\Sigma_\alpha\) is the image of \(\Sigma_\alpha\) in
\(\widehat E_\alpha\). Projective Riemann–Hurwitz includes every point in
this boundary:
\[
 2g(\widehat E_\alpha)-2
 =d_\alpha\bigl(2g(\widehat C)-2\bigr)
   +\sum_{z\in\widehat E_\alpha}(e_z-1).
\]
No infinity, singular-value, or omitted-point term is dropped. The finite
étale statement on \(C^\circ\) supplies no bound on these boundary terms.

## What it gives at a retained line point

Let \(L_*=(P=x_*)\), and take \(z\in E_\alpha\) above
\(p\in C\cap L_*\). At its source point \(x\in\mathbb A^2_{x,y}\),
étaleness makes \(F\) a local analytic isomorphism. There is exactly one
local component of \(F^{-1}(\Gamma_3)\) and exactly one local component of
the smooth affine fibre \(P=x_*\) through \(x\). Their local intersection
multiplicity is the target contact:
\[
 \operatorname{ord}_z(P-x_*)=I_p(\Gamma_3,L_*).
\]

Consequently, for the corresponding retained normalizer prime, there is
exactly one original affine-fibre germ through this source point. On the
chosen common resolution its strict transform may or may not still meet
\(\widehat B\) at the final lifted point: if a tangency is separated during
resolution, exceptional terms carry that contact instead. No
nonexceptional missing vertical component meets the source point. The full
row obeys
\[
 I_p(\Gamma_3,L_*)=s_b
 =\sum_{(j,\gamma)\in\mathcal C_B(b)}
       I_b(\widehat B,\widehat C_{j,\gamma})
   +\sum_E\epsilon_E I_b(\widehat B,E),
\]
where the last sum retains every exceptional term at that lift and the
nonexceptional vertical sum is zero. Any label present must be the unique
original fibre germ. This is a conditional retained-source constraint,
not a statement about all primes over \(\Gamma_3\).

## Precise no-go for the missing-prime incidence target

For a missing prime \(B\) in the assigned ledger, its generic point is
outside the original source, so it is not a component of \(E=F^{-1}(C)\).
Zariski–Main completes only the retained curve components \(E_\alpha\). A
missing \(B\) can meet the based completion at an omitted point of some
\(\Sigma_\alpha\), but the factorization does not force such a meeting or
determine its local contact. Even when a completion point and \(b\in B\) lie
over the same \(p\in C\), the based maps into the normalizer and common
resolution must still be compared before assigning
\((j,\gamma)\in\mathcal C_B(b)\). The finite cover records target values
and sheets, not equality of their normalizer points.

Thus this avenue gives no new restriction on the incidence vector at an
arbitrary missing-prime point, and does not rule out the reviewed pattern
\(\mathcal C_B(b)=\varnothing\) with positive vertical/exceptional
correction. The degree-nine Kummer control realizes exactly that formal
pattern and remains non-Keller. Nor does the curve map see a zero of
\(g_i(P_B,Q_B)\) with \(P_B\ne x_*\); it supplies no allocation or bound for
the complete \(T_{iB}\), for any sign of \(a_B\). Infinity remains an
additional boundary term as above.

The accepted line identities remain the available controls: the branch
relation decomposes every \(s_b\) into same-point fibre contacts and the
full vertical/exceptional correction; at a shared root
\(r_b=\mu_\omega\operatorname{ord}_b(Q_B-\omega)\), and the common cubic
scheme has multiplicity \(\min(s_b,r_b)\). The fibre-side order
\(\mu_\omega e_{j,\gamma}\) is separate. None is evaluated by this
factorization on a missing \(B\). The complete individual ledger
\(\delta_Bd_i=3I_{iB}+T_{iB}\) still retains every marked, retained, missing,
and exceptional term, including off-line zeros; the curve map gives no
bound on its residual.

**First remaining gap:** evaluate, on the original source's based common
normalizer resolution, which completion points meet each actual missing
prime \(B\), and record all vertical and exceptional coefficients and
contacts. A separate same-source census is still needed for individual
cubic zeros away from \(P=x_*\).

**Cheap decisive falsifier of the retained-source suffix:** compute \(S\)
and choose any \(p\in C^\circ\cap L_*\) with a source point
\(x\in F^{-1}(p)\), if one exists. If its row has no unique
original affine-fibre germ, contains a nonexceptional missing-vertical
contact, or its strict-plus-exceptional contact sum differs from
\(I_p(\Gamma_3,L_*)\), the suffix is false. This uses one local calculation;
it does not test the missing-prime conclusion.

**Consumer and scope:** ROW8C_GEOM_CONSUMPTION, m=7 only. The exact
Zariski–Main factorization and conditional retained-source statement close
no parent node. No m=9, unrestricted row-8c, or JC2 conclusion follows.
