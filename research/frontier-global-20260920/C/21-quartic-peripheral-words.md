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
`A`; the other two roots collide at `t=+/-sqrt(3)`.  The cusps are at
`t=+/-1`.  The C/14 calculation gives the full **affine** group, with no
projective relation, as `G ~= B_4`.  Use distinct uppercase letters for the
root-braid frame (the protected C/14 tuple remains lowercase):

\[
 B_4=\langle A,B,C\mid ABA=BAB,\ BCB=CBC,\ AC=CA\rangle,
 \qquad U:=BA^2B.                                    \tag{2}
\]

The result of the transport is

\[
 \boxed{\Gamma=\langle A,C,U\rangle},\qquad U=BA^2B.  \tag{3}
\]

Here `Gamma` is the image of the oriented normal-circle bundle over the
normalization with the four finite singular parameters deleted, together
with the projective end loop recorded below.  The standard Artin
half-twist centralizer lemma separately identifies the right side of (3)
with `C_{B_4}(A)`.  That lemma is not used to manufacture any generator in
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
 (A,\ B,\ BCB^{-1}).                                  \tag{4}
\]

These contain `A`, `B`, and `C` (the last as `B^{-1}(BCB^{-1})B`), so the induced map
from the C/14 affine group onto the root `B_4` is surjective.  Combining this
with the exact C/14 presentation and the standard Hopfianity of `B_4`
(equivalently, its residual finiteness) identifies the root frame with the
full unmarked source group, not merely with an Orevkov quotient.  No literal
identification of the C/14 protected tuple `(a,b,c)` with `(A,B,BCB^{-1})`
is made: the frozen C/14 raw relators do not vanish under that substitution.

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
`q`-coordinate around `q(t_0)`, with `p=p_0` fixed.  Its image is `A`.  A
different oriented normal framing changes a horizontal word by a power of
`A`; it does not change the subgroup in (3).  All four finite paths and the
normal square use the same root ordering at `t_0`.

## Radial homotopy certificate

The finite section in (5) is homotopic through nonzero normal offsets to an
infinitesimal normal-circle section.  The exact identity used by the checker
is

```text
F(p(t),q(t)+r) = -r * (r^2 + 3*r*(t^4-2*t^2-2)
                         + 3*(t-1)^3*(t+1)^3*(t^2-3)).
```

On every directed segment of all four small squares, the large square, and
their common basepaths, the checker adaptively subdivides the rational
parameter interval using 212-bit complex intervals.  It proves

```text
|3*(t-1)^3*(t+1)^3*(t^2-3)|
    > |epsilon|^2 + 3*|epsilon|*|t^4-2*t^2-2|,
```

and also checks the fixed base point `t=t_0` for the normal square.  The
reverse triangle inequality therefore excludes the quadratic factor for
every complex `r` with `0 < |r| <= |epsilon|`.  This proves that scaling the
chosen section to a sufficiently small tubular normal circle introduces no
root collision; the local tubular identification then supplies the intended
normal meridian `A`.

## Exact transported words

The Sage interval continuation gives the following words.  The second column
is the raw root-frame word in `A,B,C`; the last column is its exact equality
in (2).

| normalization loop | raw word in `A,B,C` | exact structural form |
|---|---|---|
| cusp `t=+1` | `B*A*C*B*C^-1*B*C*A^-1*B^-1` | `A^-1*C^-1*U*C` |
| cusp `t=-1` | `B*A^2*B*A^-1` | `U*A^-1` |
| node branch `t=+sqrt(3)` | `B*A*C*B*A*B^-1*C^-1*A^-1*B^-1` | `A*C*A^-1` |
| node branch `t=-sqrt(3)` | `A*C*A^-1` | `A*C*A^-1` |
| positive normal square | `A` | `A` |

The two node forms equal `C` by `AC=CA`, but retaining `A*C*A^-1` records
the actual common basepath conjugation.  Direct B4 equality also gives

\[
 [A,w]=1\quad\text{for every displayed finite word }w,
 \qquad (AB)^3=A^2U.                                  \tag{6}
\]

Therefore the finite image is exactly (3): every word lies in
`<A,C,U>`, while

\[
 C=A^{-1}w_{\mathrm{node}}A,\qquad
 U=w_{-1}A
\]

recover `C` and `U` from the transported words.  Equation (6) explains the
framing-dependent comparison of the `t=-1` cusp word with `(AB)^3`: in this
frame `w_{-1}=U A^{-1}=A^{-3}(AB)^3`.

## The infinity representative

The checker also transports the large positive square in the affine `t`-
plane, with corners `4-4i,4+4i,-4+4i,-4-4i` and the same basepath from
`t_0`.  It returns

\[
w_{\mathrm{large}}=
B A C B A C^{-1} B C A B C A^{-1}.                     \tag{7}
\]

With the chosen paths this is exactly

\[
w_{+1}w_{-1}w_{+\sqrt3}w_{-\sqrt3}.
\]

The positively oriented loop about the projective point `t=infinity` is the
inverse of the positive large affine loop, namely

\[
w_{\infty}=
A C^{-1}B^{-1}A^{-1}C^{-1}B^{-1}C A^{-1}B^{-1}C^{-1}A^{-1}B^{-1}.
                                                                    \tag{8}
\]

The end loop is not an additional affine generator: it is the inverse of the
finite product under this explicit convention.  It contributes no generator
beyond (3), and a change of end framing again only inserts powers of `A`.

## Replay, scope, and nonclaims

The bounded checker is
`C/check_quartic_peripheral_words.sage`.  The replay command was

```text
timeout 180s sage research/frontier-global-20260920/C/check_quartic_peripheral_words.sage
```

It exited `0` under Sage `10.9` and printed the five words in the table,
the root-fiber triple `(s0,s1,s1*s2*s1^-1)`, (7), (8), and
`normal and four finite loops: exact transport checks passed`.  It also
certifies the radial homotopy bound on all 31 t-segments.  The script
uses exact `QQbar` coefficients and Sage's interval root continuation on
each affine segment; it is a finite computational certificate, not a formal
proof of the interval implementation.

This applies to the canonical model and to the explicit proper `(3,4)`
two-ordinary-cusp parametrization class only after the C/14 affine normal-form
transport.  An exported curve still needs its affine/fiber coordinate map to
identify its named meridian with this root-frame `A`.  No assertion is made for arbitrary
two-cuspidal quartics, for a projective complement group, or for a coarse
resolution/splice tree without the marked paths and strand labels.
