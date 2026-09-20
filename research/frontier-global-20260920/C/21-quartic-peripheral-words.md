# Canonical quartic: exact marked peripheral transport

**Status (20 September 2026).**  This is a bounded exact transport calculation
for the canonical affine model, with the normal/framing convention stated
below.  It is not a centralizer inference from commuting words, and it does
not enumerate covers.

## Claim and marking

Put

\[
 p(t)=t^3-3t,\qquad q(t)=t^4-2t^2,
\]

and

\[
 F(p,q)=p^4+(6q-2)p^2-q(q-3)^2.
\]

Use the quartic root model

\[
 H(z;p,q)=z^4-6z^2-4pz+3q.
\]

Its discriminant is `-2^8*3^3 F(p,q)`, and on the normalization

\[
 H(z;p(t),q(t))=(z-t)^2(z^2+2tz+3t^2-6).                 \tag{1}
\]

Thus the double root is the branch whose positive split meridian is called
`a`; the other two roots collide at `t=+/-sqrt(3)`.  The cusps are at
`t=+/-1`.  The C/14 calculation gives the full **affine** group, with no
projective relation, as `G ~= B_4`.  In the root-braid marking write

\[
 B_4=\langle a,b,c\mid aba=bab,\ bcb=cbc,\ ac=ca\rangle,
 \qquad u:=ba^2b.                                    \tag{2}
\]

The result of the transport is

\[
 \boxed{\Gamma=\langle a,c,u\rangle},\qquad u=ba^2b.  \tag{3}
\]

Here `Gamma` is the image of the oriented normal-circle bundle over the
normalization with the four finite singular parameters deleted, together
with the projective end loop recorded below.  The standard Artin
half-twist centralizer lemma separately identifies the right side of (3)
with `C_{B_4}(a)`.  That lemma is not used to manufacture any generator in
(3): all three generators are recovered from explicitly transported loops.

## Source-to-root adapter

The map `(p,q) |-> {roots of H(z;p,q)}` sends the affine complement to the
unordered four-root configuration space and hence induces a homomorphism to
`B_4`.  It is source-faithful for this model as follows.  At the C/14 regular
fiber

\[
 p_0=\frac92-\frac92i,
\]

take the three meridians of the `q`-roots, based at the same anchor
`q=q(t_0)+\varepsilon` used for the peripheral paths, with the small positive
square paths used by the checker.  Exact interval continuation of the four
roots gives, in the common root frame,

\[
 (a,\ b,\ bcb^{-1}).                                  \tag{4}
\]

These contain `a`, `b`, and `c` (the last as `b^{-1}(bcb^{-1})b`), so the induced map
from the C/14 affine group onto the root `B_4` is surjective.  Combining this
with the exact C/14 presentation and the standard Hopfianity of `B_4`
(equivalently, its residual finiteness) identifies the root frame with the
full marked group, not merely with an Orevkov quotient.  If one elects not to
import that standard group lemma, (4) still certifies the root-braid image;
the only remaining adapter gap is injectivity of this surjection.

The source-to-equation bridge is important: `H` is a polynomial family whose
discriminant is exactly `F=0`, and (4) checks onto-ness on actual generic
fiber meridians.  The conclusion is not obtained from the cusp/node list or
from centrality of the resulting words.

## Common paths and normal framing

Let `t_0` be the exact `QQbar` root of

\[
 t^3-3t=p_0
\]

with negative real part less than `-1` and negative imaginary part.  Set
`rho=1/25` and

\[
 \varepsilon=(100+37i)/10^7.
\]

For each `s` in `{1,-1,sqrt(3),-sqrt(3)}`, use the same basepath convention:
the straight segment from `t_0` to `s-i rho`, then the positively oriented
square

\[
s-i\rho\to s+\rho\to s+i\rho\to s-\rho
 \to s-i\rho,
\]

then the reverse straight segment to `t_0`.  Push it off the curve by the
single transverse section

\[
 (p,q)=(p(t),q(t)+\varepsilon).                         \tag{5}
\]

At the base point the positive normal square is the analogous loop in the
`q`-coordinate around `q(t_0)`, with `p=p_0` fixed.  Its image is `a`.  A
different oriented normal framing changes a horizontal word by a power of
`a`; it does not change the subgroup in (3).  All four finite paths and the
normal square use the same root ordering at `t_0`.

## Exact transported words

The Sage interval continuation gives the following words.  The second column
is the raw standard-generator word; the last column is its exact equality in
(2).

| normalization loop | raw word in `a,b,c` | exact structural form |
|---|---|---|
| cusp `t=+1` | `b*a*c*b*c^-1*b*c*a^-1*b^-1` | `a^-1*c^-1*u*c` |
| cusp `t=-1` | `b*a^2*b*a^-1` | `u*a^-1` |
| node branch `t=+sqrt(3)` | `b*a*c*b*a*b^-1*c^-1*a^-1*b^-1` | `a*c*a^-1` |
| node branch `t=-sqrt(3)` | `a*c*a^-1` | `a*c*a^-1` |
| positive normal square | `a` | `a` |

The two node forms equal `c` by `ac=ca`, but retaining `a*c*a^-1` records
the actual common basepath conjugation.  Direct B4 equality also gives

\[
 [a,w]=1\quad\text{for every displayed finite word }w,
 \qquad (ab)^3=a^2u.                                  \tag{6}
\]

Therefore the finite image is exactly (3): every word lies in
`<a,c,u>`, while

\[
 c=a^{-1}w_{\mathrm{node}}a,qquad
 u=w_{-1}a
\]

recover `c` and `u` from the transported words.  Equation (6) explains the
framing-dependent comparison of the `t=-1` cusp word with `(ab)^3`: in this
frame `w_{-1}=u a^{-1}=a^{-3}(ab)^3`.

## The infinity representative

The checker also transports the large positive square in the affine `t`-
plane, with corners `4-4i,4+4i,-4+4i,-4-4i` and the same basepath from
`t_0`.  It returns

\[
w_{\mathrm{large}}=
b a c b a c^{-1} b c a b c a^{-1}.                     \tag{7}
\]

With the chosen paths this is exactly

\[
w_{+1}w_{-1}w_{+\sqrt3}w_{-\sqrt3}.
\]

The positively oriented loop about the projective point `t=infinity` is the
inverse of the positive large affine loop, namely

\[
w_{\infty}=
a c^{-1}b^{-1}a^{-1}c^{-1}b^{-1}c a^{-1}b^{-1}c^{-1}a^{-1}b^{-1}.
                                                                    \tag{8}
\]

The end loop is not an additional affine generator: it is the inverse of the
finite product under this explicit convention.  It contributes no generator
beyond (3), and a change of end framing again only inserts powers of `a`.

## Replay, scope, and nonclaims

The bounded checker is
`C/check_quartic_peripheral_words.sage`.  The replay command was

```text
timeout 180s sage research/frontier-global-20260920/C/check_quartic_peripheral_words.sage
```

It exited `0` under Sage `10.9` and printed the five words in the table,
the root-fiber triple `(s0,s1,s1*s2*s1^-1)`, (7), (8), and
`normal and four finite loops: exact transport checks passed`.  The script
uses exact `QQbar` coefficients and Sage's interval root continuation on
each affine segment; it is a finite computational certificate, not a formal
proof of the interval implementation.

This applies to the canonical model and to the explicit proper `(3,4)`
two-ordinary-cusp parametrization class only after the C/14 affine normal-form
transport.  An exported curve still needs its affine/fiber coordinate map to
identify its named meridian with this `a`.  No assertion is made for arbitrary
two-cuspidal quartics, for a projective complement group, or for a coarse
resolution/splice tree without the marked paths and strand labels.
