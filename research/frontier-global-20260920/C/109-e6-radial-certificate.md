# E6 peripheral radial certificate (finite obligation 1)

## Frozen input

Before adding any certification code I froze the existing path/word data:

```
fc5ba58cd488f9793956e33c1358a7f68b05569b4beea78cfba8706e09142c3a  /tmp/sol-e6-peripheral.sage
2ac84ce586995f5fdd799c734569ec59f0338abdefd05f74208de3cc080084d3  /tmp/sol-e6-peripheral.md
```

The certified script retains exactly the same base point `t0=2-2i`, shift
`eps=(100+37i)/10^14`, radius `rho=1/200`, six square meridians, their
straight based paths, and the four-segment normal circle.  Its output braid
words agree term-for-term with the frozen list in the Markdown packet.  No
path or homotopy was changed.

## Certificate

For

\[
 F(z,t,r)=f(z)-f'(t)z+tf'(t)-f(t)+r,
\]

the exact identity from the preceding packet is

\[
 \operatorname{disc}_zF=(3125/243)rK(t,r),
 \qquad K=k_0(t)+rk_1(t)+r^2k_2(t)+243r^3.
\]

The implementation evaluates `t` in 212-bit complex interval balls and uses
the factored exact expression

\[
k_0(t)=768t^8(t-1)^3(81t^4-162t^3+36t^2+30t+25).
\]

For every dyadic subinterval of every frozen path segment it proves the strict
outward-rounded inequality

\[
 |k_0(t)|>
 |\epsilon|\,|k_1(t)|+|\epsilon|^2|k_2(t)|+243|\epsilon|^3. \tag{*}
\]

Here `CIF(ta)` and `CIF(tb)` are 212-bit enclosing balls for the exact
`QQbar` endpoints, and the path parameter is a real interval with exact
dyadic endpoints.  Therefore (*) holds simultaneously for every point of the
segment and every complex `r` with `|r|<=|eps|`.  It follows by reverse
triangle that `K(t,r) != 0`.  For `0<|r|<=|eps|`, the displayed discriminant
is nonzero.  This certifies both:

- radial contraction of the fixed push-off along all six based loops; and
- the entire normal circle and its radial annulus at `t0`.

The run certified 37 directed segments (the 36 segments of the six based
square loops, plus the constant-`t0` normal disk).  Maximum dyadic subdivision
depth was 16.

Factoring `k0` before interval evaluation is essential: expanding this
degree-15 polynomial causes interval dependency on long based segments and
failed through depth 19, despite a large true margin.  This is only an
interval-expression issue; the two forms are an exact polynomial identity.

## Scale negative control

On the unchanged segment from `-i*rho` to `rho` around the E6 puncture, the
same sufficient oracle with

```
largeeps=(100+37i)/10^8
```

(order `10^-6`) fails through depth 15, as expected.  This does not prove that
every alternative order-`10^-6` homotopy is impossible; it shows that the
claimed frozen radial disk is not certified at that scale.  Independently,
the earlier continuation at that scale returned trivial local words at
`t=0,1`, so it is a useful negative scale control.

## Execution receipt

Command:

```
cd /home/ert/proj/jc2
timeout 240 sage /tmp/sol-e6-peripheral.sage \
  > /tmp/sol-e6-peripheral-certified.log 2>&1
```

Result: exit status 0.

```
537842c97f496a850a07d3bd2dbe6ba73cac5f2f7c46da4b9584dcf0347a8bdd  /tmp/sol-e6-peripheral.sage
5b9d52849447c9c81ee7212f0b209465509e4a614bc2ed743c3b358f5bad45b1  /tmp/sol-e6-peripheral-certified.log
```

The log contains 20 lines saying `Singularity detected. Abort Sirocco`.
These come from failed low-precision continuation attempts internal to
`braid_in_segment`; Sage retries at higher precision and returns normally.
They do not affect the independently executed interval proof (*), but they
mean that the braid-word computation itself still relies on Sage's successful
higher-precision fallback rather than a warning-free transcript.  The frozen
word-output block has SHA-256
`1f2358fdc800c07022ef7fe448abdd9d09b541b11c4844e4fcd2c75164aee56c`
(from `punctures` up to, but excluding, the auxiliary conjugator printout).

## Scope

This closes only the normal-framing/radial-homotopy obligation.  It makes no
claim that the displayed braids generate the full centralizer; that is a
separate algebraic input.
