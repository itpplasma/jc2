# The two-cuspidal quartic: the marked affine group is (B_4)

**Status (20 September 2026).** This is an exact Zariski--van Kampen/Tietze
calculation for the displayed affine model, with an algebraic normal-form
adapter for the stated proper ((3,4)) parametrization class. It is not an
inference from the list of singularity types. The optional checker
`check_cuspidal_quartic_group.g` reproduces the fixed-generator Tietze chain
and the braid-product identity.

## Claim and scope

Put

\[
 p(t)=t^3-3t,\qquad q(t)=t^4-2t^2,
\]

and

\[
 F(p,q)=p^4+(6q-2)p^2-q(q-3)^2.
\]

For the affine complement, with the meridian basis specified below,

\[
 \pi_1(\mathbb C^2\setminus V(F))
 =\langle a,b,c\mid aba=bab, bcb=cbc, ac=ca\rangle=B_4.
\]

This is the full affine complement group, not an Orevkov quotient and not a
projective-complement group. The marked isomorphism sends the three selected
fiber meridians to (a,b,c) literally (no hidden generator change in the
Tietze reduction).

The normal-form adapter below applies when a curve really has a proper
polynomial parametrization of coordinate degrees (3,4), with two distinct
ordinary cusp parameters (simple common roots of the two coordinate
derivatives). It does not by itself cover a broader phrase such as “all
two-cuspidal quartics” without those parametrization hypotheses. For an
affine-equivalent sample, the abstract group is consequently (B_4); an
exact identification with that sample's *exported* meridians additionally
requires transporting its chosen fiber basis through the affine map.

## Algebraic model and adapter

The resultant is

\[
 \operatorname{Res}_t(u-p(t),v-q(t))=-F(u,v).
\]

The cusp parameters are (t=1,-1), mapping to ((-2,-1),(2,-1)). The
only other parameter collision follows from

\[
\begin{aligned}
 p(t)-p(u)&=(t-u)(t^2+tu+u^2-3),\\
 q(t)-q(u)&=(t-u)(t+u)(t^2+u^2-2).
\end{aligned}
\]

For (t\ne u), these equations give (u=-t) and (t^2=3); the alternative
(t^2+u^2=2) forces (tu=1) and then (t=u=\pm1). Thus the remaining
singularity is the transverse node ((p,q)=(0,3)), from
(t=\pm\sqrt3). At (t=\pm1),

\[
 p''q'''-q''p'''=96\ne0,
\]

so both cusps are ordinary.

For the adapter, two distinct simple common roots of (p',q') can be sent to
(\pm1) by an affine change of parameter. After scaling and translating the
target (p), this gives (p=t^3-3t). Since (q) has degree four,

\[
 q'=(t^2-1)(4At+B),\qquad
 q=A t^4+\frac B3t^3-2At^2-Bt+C.
\]

After scaling (q), translating it, and applying the allowed shear
(q\leftarrow q-(B/(3A))p), this is (q=t^4-2t^2). Hence this is an
explicit affine-coordinate adapter, not a fingerprint-based identification.

## Actual braid transport

The projection to the (p)-axis has degree three in (q). Its exact
discriminant is

\[
 \operatorname{Disc}_q(F)=-27p^2(p^2-4)^3,
\]

so the critical values are (-2,0,2), with local cusp/node/cusp types. The
certified Sage braid-monodromy run (Sage 10.9, `braid_monodromy(F)`) returned,
in the Voronoi geometric-basis order matching these three cells,

\[
\begin{aligned}
 \beta_{-2}&=(s_0s_1)^2s_0^3(s_1^{-1}s_0^{-1})^2,\\
 \beta_{0}&=s_0(s_1s_0s_1s_0^{-2})^2s_0^{-1},\\
 \beta_{2}&=s_0^3.
\end{aligned}
\]

These are the missing transport conjugations, not merely local singularity
labels. In (B_3), (s_1s_0s_1s_0^{-2}=s_1^{-1}s_0s_1), so

\[
 \beta_{-2}=((s_0s_1)^2)s_0^3((s_0s_1)^2)^{-1},\qquad
 \beta_0=(s_0s_1^{-1})s_0^2(s_0s_1^{-1})^{-1},
\]

and beta_2 = s_0^3. Directly in B_3,

\[
 \beta_{-2}\beta_0\beta_2=(s_0s_1)^4,
\]

the degree-four braid at infinity. The raw words and their conjugations are
reproducible with

```text
sage -c 'R.<p,q>=QQ[]; F=p^4+(6*q-2)*p^2-q*(q-3)^2; \
 from sage.schemes.curves.zariski_vankampen import braid_monodromy; \
 print(braid_monodromy(F)[0])'
```

Sage's `fundamental_group_from_braid_mon` uses the relations

\[
 \beta_j x_i\beta_j^{-1}x_i^{-1}=1
\]

on the fiber meridians and then performs exact free-group/Tietze reductions.
The relevant implementation is `braid2rels` and
`fundamental_group_from_braid_mon` in the [Sage source](https://github.com/sagemath/sage/blob/10.9/src/sage/schemes/curves/zariski_vankampen.py#L1483-L1691); the public [Zariski--van Kampen reference](https://doc.sagemath.org/html/en/reference/curves/sage/schemes/curves/zariski_vankampen.html) records that the output is a presentation of the affine complement when `projective=False`.

## Marked raw presentation and reversible reduction

Let (x_0,x_1,x_2) be the positively oriented meridians around the three
roots in the generic (q)-fiber over Sage's geometric basepoint
(p_0=9/2-(9/2)i), ordered by its geometric-basis routine, and write
(a=x_0,b=x_1,c=x_2). The unsimplified exact output is

\[
G_{\rm raw}=\langle a,b,c\mid R_1,R_2,R_3\rangle,
\]

where

```text
R1 = c^-1 b^-1 a b c b^-1 a b c^-1 b^-1 a^-1 b
R2 = c^-1 b^-1 a^-1 b a b c b^-1 a^-1 b^-1 a b
R3 = b a b a^-1 b^-1 a^-1
```

The following is an explicit fixed-generator Tietze certificate. Each row is
the complete relator set after one `TzGo` pass, up to ordering; all three
generators are protected, and every step is reversible.

```text
P0: R3, R1, R2
P1: c^-1 a c a^-1,
    R3,
    c^-1 a b a^-1 c b^-1 a b c^-1 b^-1 a^-1 b
P2: c^-1 a c a^-1,
    R3,
    a c^-1 b a^-1 c a b a^-1 c^-1 b^-1 a^-1 b
P3: c^-1 a c a^-1,
    b c b c^-1 b^-1 c^-1,
    R3
```

The first, second, and third final relators are respectively (ac=ca),
(bcb=cbc), and (bab=aba). `TzImagesOldGens(P)` returns `[a,b,c]`, so
the marked map is the identity on these meridians. GAP's exact statement that
Tietze transformations trace an isomorphism and its generator-image facility
are in [Reference, Chapter 48](https://docs.gap-system.org/doc/ref/chap48.html#X85E703997A0212EE).

## Applicability and gaps

* For the canonical model, the full marked affine result is established by
  the exact braid words, raw Zariski--van Kampen presentation, and the
  fixed-generator Tietze chain above. The GAP replay is
  `gap -q research/frontier-global-20260920/C/check_cuspidal_quartic_group.g`.
* The normal-form calculation makes the same abstract (B_4) conclusion for
  every curve satisfying the explicit proper ((3,4)), two-simple-cusp
  parametrization hypotheses. This is stronger than saying that four samples
  have the same bounded quotient/fingerprint.
* The note does not identify an arbitrary exported sample's meridian triple
  with the canonical triple without writing its affine coordinate map and the
  induced fiber transport. It also does not claim a theorem for arbitrary
  quartics with two cusps lacking the stated parametrization adapter.
* No general affine-Lefschetz assertion for the centered quartic
  discriminant slice is used; such an assertion would be an additional
  theorem, not a substitute for the displayed marked braid calculation.
