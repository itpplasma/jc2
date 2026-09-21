# Degree-five E6 seed: literal source geometry and ZVK replay

## Result and scope

For the literal graph-dual seed

\[
f(z)=z^5-\frac53z^4,
\qquad (a(t),b(t))=(-f'(t),tf'(t)-f(t)),
\]

the affine dual curve is exactly an invertible diagonal transport of the
`e6_cusp45` curve used by Fable's Sage export.  The curve is reduced and
irreducible, its displayed normalization is birational, and the projection
used by Sage has constant nonzero leading coefficient.  Re-executing the
literal `Curve(F).fundamental_group(simplified=False)` call reproduces the
frozen five-relator presentation byte-for-byte in the final run.

This is a source/applicability packet only.  The algebra identifying that
presentation with `B5` is separately proved in
`/tmp/astra-e6-root-kernel.md`; peripheral saturation is also separate.

## Literal dual versus the Fable parametrization

Exact differentiation gives

\[
a(t)=-5t^4+\frac{20}{3}t^3,qquad b(t)=4t^5-5t^4.
\]

The branch selected in `strata_curves.sage` is

\[
p(t)=\int t^2(t-1)dt=\frac{t^4}{4}-\frac{t^3}{3},
\quad
q(t)=\int t^3(t-1)dt=\frac{t^5}{5}-\frac{t^4}{4}.
\]

Thus, with the same normalization parameter,

\[
(a,b)=(-20p,20q).                                      \tag{1}
\]

This is an invertible affine target map, not merely an agreement of local
singularity types.

Elimination from `(p(t),q(t))` gives

\[
F={p^5\over625}+{p^4\over15360}+{p^3q\over19200}
 +{p^2q^2\over23040}+{pq^3\over768}-{q^4\over1024}
 +{q^3\over19440}.
\]

Eliminating the literal `(a(t),b(t))` and substituting (1) yields
`-512000000000*F`.  Hence the zero sets agree exactly under (1).

Sage factors `F` as one irreducible factor with exponent one.  In addition,

\[
F_p(p(t),q(t))+tF_q(p(t),q(t))=0,
\]

and

\[
F_q(p(t),q(t))=-{1\over32000}t^8(t-1)^3
 (t^4-2t^3+\tfrac49t^2+\tfrac{10}{27}t+\tfrac{25}{81})
\]

is not identically zero.  Therefore `t=-F_p/F_q` on a dense open subset;
the displayed parametrization is birational and no hidden multiple cover is
being passed to the complement calculation.

## Projection and infinity checks

The total degree of `F` is 5, while its degree in `q` is 4, with constant
leading coefficient `-1/1024`.  Thus the `p`-axis projection has no vertical
asymptote and Sage does not invoke its linear-coordinate fallback.  Its exact
critical-value resultant is

\[
\operatorname{Res}_q(F,F_q)=C\,p^8(12p+1)^3
(104976p^2+7128p+125)^2,
\]

for a nonzero rational constant `C`.  These are all finite exceptional base
values handled by the braid-monodromy call.

The degree-five homogenization restricts at infinity to `p^5/625`; hence the
projective closure has the single point `[0:1:0]` at infinity.  This does not
add an affine relation: Sage's documented `fundamental_group` routine calls
`fundamental_group_from_braid_mon(..., projective=False)` by default, and its
documentation explicitly distinguishes the one additional relation inserted
only when `projective=True`.  The constant leading coefficient verifies the
routine's stated no-vertical-asymptote hypothesis for its chosen projection.

This paragraph is an applicability check of the installed Sage 10.9 routine,
not an independent reproof of the Zariski--van Kampen theorem or of Sirocco's
certified continuation implementation.

## Exact raw-presentation replay

The minimal script repeats the precise source operations:

```
F = resultant(P-p(x),Q-q(x),x)
C = Curve(F)
G = C.fundamental_group(simplified=False)
```

It then applies the same textual generator conversion as
`strata_curves.sage`.  The final run returned four generators and five
relators and reproduced

`research/unblock-round-20260920/torsion/sage/G_e6_cusp45_full.g`

byte-for-byte.  Both computed and frozen SHA-256 values were

```
ed057fc941b0e532832d4820c036ae3f0fbc58dd9727afc3cf2573bb282e7498
```

One preceding run returned the same five free words with the last three in a
different order.  The script now also asserts equality of relator multisets;
this records the harmless possible ordering nondeterminism rather than
confusing textual order with a different presentation.  The final run happened
to agree byte-for-byte as well.

Command and receipt:

```
cd /home/ert/proj/jc2
sage /tmp/sol-e6-source-geometry.sage \
  > /tmp/sol-e6-source-geometry.log 2>&1
```

Exit status: 0.  Runtime of the ZVK call: 2.69 seconds.

```
b4cb7a1a3dc90bc4e3b7b7d5d54253417abd55cd8e14f68097b7260e597e23ef  /tmp/sol-e6-source-geometry.sage
a3e554029cf3de285e566dc0298c35d436a9baf0eaa451d813071993d575dde9  /tmp/sol-e6-source-geometry.log
```

No Sirocco warning or retry appeared in this replay log.

## Entire degree-five double-plus-simple stratum

Let a degree-five polynomial satisfy

\[
f''(z)=\kappa(z-A)^2(z-B),\qquad \kappa\ne0,quad A\ne B.
\]

Put `lambda=B-A`, `u=(z-A)/lambda`, and
`s=kappa*lambda^5/20`.  Since the seed `f0(u)=u^5-5u^4/3`
satisfies `f0''=20u^2(u-1)`, two integrations give uniquely

\[
f(A+\lambda u)=s f_0(u)+Lu+C                         \tag{2}
\]

for constants `L,C`.  If `(a0,b0)=(-f0'(u),uf0'(u)-f0(u))`
and `(a,b)=(-f'(z),zf'(z)-f(z))`, then (2) gives

\[
a={s\over\lambda}a_0-{L\over\lambda},
\qquad
b=s b_0-{sA\over\lambda}a_0+{AL\over\lambda}-C,
\]

or equivalently `b=s*b0-A*a-C`.  Its linear part has determinant
`s^2/lambda`, which is nonzero.  Thus every degree-five polynomial whose
second derivative has one double and one distinct simple root has a graph
dual affinely equivalent to this literal seed.  This is an exact stratum-wide
affine equivalence; no equisingular deformation theorem is needed.

## Frontier record

MODE / RESULT: source repair / exact symbolic adapter and exact ZVK replay.

FIRST GAP: none in the literal-dual-to-exported-presentation adapter, subject
to the installed Sage ZVK implementation's documented correctness.

NON-CLAIMS: independent proof of Sage/Sirocco, marked root-path identification,
peripheral generation, or any higher-degree degeneration theorem.
