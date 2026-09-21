# Degree-five E6 seed: normal peripheral computation (bounded packet)

## Status

This packet gives the exact normalization, the exact discriminant needed for
the normal-framing homotopy, and reproducible `QQbar` root-continuation words.
It does **not** yet prove that the resulting subgroup is the full half-twist
centralizer.  Two explicit finite obligations remain at the end.  Thus these
words must not yet be imported as a theorem.

The accompanying script is `/tmp/sol-e6-peripheral.sage` (Sage 10.9).  It is
adapted directly from C/21's `check_quartic_peripheral_words.sage`; it does no
finite-cover enumeration.

## Seed and normalization

Take

\[
 f(z)=z^5-\frac53z^4,
 \quad a(t)=-f'(t),\quad b(t)=tf'(t)-f(t).
\]

Then the discriminant normalization is
\(t\mapsto(a(t),b(t))\), and

\[
 f(z)+a(t)z+b(t)=(z-t)^2q_t(z),
\]
\[
q_t(z)=z^3+(2t-5/3)z^2+(3t^2-10t/3)z+4t^3-5t^2.
\]

Direct exact calculation gives

\[
\operatorname {disc}_z(q_t)=-\frac{200}{81}t^2P(t),\qquad
P(t)=81t^4-162t^3+36t^2+30t+25.
\]

Thus the smooth normalization has precisely six finite punctures: the E6
point `t=0`, the ordinary cusp `t=1`, and the four (simple) roots of `P`.
Numerically the latter are

```
-0.267035054383272 +/- 0.347739080626367 i,
 1.267035054383272 +/- 0.0144057472930335 i.
```

This also checks that the two very close right-hand punctures require radius
less than `0.0144`; the script uses `rho=1/200`.

## Exact push-off discriminant

Put `F(z,t,r)=f(z)+a(t)z+b(t)+r`.  Sage's exact polynomial discriminant is

\[
 \operatorname {disc}_zF={3125\over243}r\,K(t,r),
\]

where

```
K = 62208*t^15 - 311040*t^14 + 587520*t^13 - 495360*t^12
  + 157440*t^11 - 16128*t^10 + 34560*t^9 - 19200*t^8
  + r*(23328*t^10 - 77760*t^9 + 86400*t^8 - 31680*t^7
       - 480*t^6 - 3072*t^5 + 3840*t^4)
  + r^2*(3888*t^5 - 6480*t^4 + 2160*t^3 - 256)
  + 243*r^3.
```

At `r=0`,

\[
K(t,0)=62208t^8(t-1)^3(P(t)/81).
\]

Consequently an interval proof that `K(t,u*eps) != 0` on the finitely many
polygonal path segments, for `0<u<=1`, is exactly the missing radial-homotopy
certificate.  This is the degree-five analogue of C/21's `_radial_segment`;
no topological inference beyond this explicit inequality is required.

## Root-continuation control

Use base point `t0=2-2i`, normal shift
`eps=(100+37i)/10^14`, and positively oriented square meridians.  Sage's
`braid_in_segment`, over `QQbar`, returns the following words in
`B5=<s0,s1,s2,s3>`.  The order is `0,1`, followed by the four roots of `P` in
the numerical order displayed above:

```
t=0:
s0*s1*s2*s1^-1*s0*s1*s2*s1*s0*s1^-1*s2*s1

t=1:
s3*s2*s0*s3^-1*s2*s3*s0^-1

P root --:
s1^-1*s2^-1*s1*s3*s1^-1*s2*s1

P root -+:
s0*s1*s2*s1^-1*s3*s1*s2^-1*s1^-1*s0^-1

P root +-:
s0*s3*s2*s0^-1*s1*s0*s2^-1*s3^-1*s0^-1

P root ++:
s0*s3*s2*s1*s0*s1*s0^-1*s1^-1*s2^-1*s3^-1*s0^-1

normal circle: s2
```

Sage verifies as exact `B5` equalities that every displayed longitude
commutes with the normal half twist `s2`.  Their induced permutations are

```
(), (3 4), (2 5), (1 5), (2 5), (1 2),
```

while the normal is `(3 4)` (one-based strand labels).  In particular, after
collapsing the normal arc, the longitude permutations already generate the
full symmetric group on the other three punctures.  This is a useful control,
but it does not by itself prove equality of infinite braid subgroups.

The earlier output with `eps` of order `10^-6` made the `t=0,1` loops trivial:
that is a genuine scale control, not a contradiction.  The smoothing was then
larger than the small local loops.  At the stated `10^-12` scale both local
monodromies appear.  Sirocco prints recoverable `Singularity detected`
diagnostics before switching precision, so the transcript alone is not an
independent certification of the intended homotopy.

## Exact remaining bridge

There are now two sharply finite obligations.

1. Add the interval subdivision check `K(t,u*eps) != 0` for every segment of
   the six based loops (and the normal circle).  This certifies that the small
   nonzero push-off represents the actual normal peripheral loops.
2. Prove inside `B5` that the seven displayed words generate
   `C_B5(s2)`.  The permutation quotient is already onto.  What remains is the
   pure/mixed-braid kernel, equivalently extraction from these words of a
   standard generating set for the mixed braid group obtained by collapsing
   the `(3,4)` arc.  Equality cannot be inferred from commutation plus the
   permutation computation.

Until both are supplied, the rigorous conclusion is only the normalization
and the explicit candidate word list, not `Gamma=C_B5(s2)`.

## Reproduction

```
cd /home/ert/proj/jc2
sage /tmp/sol-e6-peripheral.sage
```

The abstract E6 complement presentation correction is not used here.  For
orientation: the original first local relation braids `d` with
`h=P^-1 a P`; the local relations imply `h=(ab)c(ab)^-1`, and since `d`
commutes with `a,b`, this is equivalent to braiding `d` with `c`.
