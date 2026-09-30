# Independent proof audit: quadratic-normal finiteness

30 September 2026. Review assignment requested `gpt-6-luna` with reasoning
effort `max`. Serving identity was not independently queried. The quadratic
candidate and all frozen dependencies are preserved; this review makes no
W16 or JC2 promotion.

## VERDICT: PASS WITH SCOPE

**REVIEWED SCOPE:** For all `A,B in C[u,c]` with
`J_(u,c)(A,B)=k*u^m`, `k!=0`, `m>=0`, and both `u`-degrees at most two,
nonconstancy of the image of `u=0` implies finiteness of the complete ring
`C[u,c]` over the literal `R=C[A,B]`; also the stated conditional transfer
to an admitted actual-source chart.

**FIRST BAD BRIDGE:** None in the theorem or its conditional source adapter.

## Evidence

All nine file digests in `quadratic-freeze.json` and the combined worktree
patch digest recompute exactly. The lower-degree branch legitimately uses
the prior frozen affine producer, whose scoped review is also among the
frozen inputs. I reconstructed the argument below; the finite symbolic
families and verifier are corroborative only and were not used as proof.

If either component has `u`-degree at most one, the affine producer applies
(swapping target coordinates if needed); target shears or linear changes
preserve `R`, the exact power-Jacobian form up to a nonzero constant, and
nonconstancy of the critical-line image. If both degrees are two, write
their leading coefficients as `alpha(c), beta(c)`. The Jacobian has
`u`-degree at most three. For `m<3`, its cubic coefficient gives
`alpha*beta' - alpha'*beta=0`, so `(beta/alpha)'=0` in `C(c)` and
`beta=C*alpha` for a nonzero constant `C`. Replacing `B` by `B-C*A`
preserves the literal ring and Jacobian while lowering one degree to at
most one. For `m>3`, the asserted Jacobian is impossible.

For `m=3`, the same top coefficient is the nonzero constant `k/2`.
The polynomials `alpha,beta` therefore are independent. If their degrees
agree, a constant linear combination cancels the leading term; the
Wronskian stays constant and nonzero, so the resulting degrees are unequal.
For unequal degrees `a,b`, its leading term has degree `a+b-1`; constancy
forces `{a,b}={0,1}`. Thus their span is exactly `span_C{1,c}`. An
invertible constant target linear change makes them `c,1`; its determinant
scales the Jacobian to `-2*u^3`. It preserves `R` and leaves the source
line `u=0` unchanged. The normalized pair is exactly

```text
A = c*u^2 + a(c)*u + b(c),
B = u^2 + d(c)*u + f(c).
```

Directly expanding `J=-2*u^3` gives the three identities (1) in the
candidate. Setting `h=a-c*d` yields `h'=-3*d/2`, hence
`d=-2*h'/3` and `a=h-2*c*h'/3`. Substitution into the other identities
gives

```text
h*f' = (2/9)*h*h'*h'' - (2/27)*(h')^3.
```

The exceptional cases are handled completely. If `h=0`, then `a=d=0`
and `b'=c*f'`. With `v=u^2`, both outputs lie in `C[v,c]` and their
Jacobian is `-v`; the unchanged nonconstant boundary lets the affine
producer make `C[v,c]` finite over `R`. Adjoining `u` via `u^2-v=0`
then makes `C[u,c]` finite. If `h` is a nonzero constant, the identities
force `d=0`, `a=h`, `f'=0`, and `b'=0`; the line `u=0` maps to a point,
contrary to the hypothesis.

For nonconstant `h`, the equation implies `h | (h')^3`. At any root of
multiplicity `r`, divisibility requires `r <= 3(r-1)`, so every root is
multiple and `N=deg h >= 2`. Let `H` be the leading coefficient. Comparing
leading terms in the identities gives exact, nonzero leading coefficients
and degrees:

```text
deg d = N-1,       lc(d) = -(2N/3)*H
deg f = 2N-2,      lc(f) = F*H^2,
                   F = N^2*(2N-3)/(27*(N-1))
deg b = 2N-1,      lc(b) = D*H^2,
                   D = N*(2N-3)^2/(27*(2N-1))
g = b-c*f,         deg g = 2N-1,
                   lc(g) = G*H^2,
                   G = -N*(2N-3)*(4N-3)/(27*(N-1)*(2N-1)).
```

These comparisons cover arbitrary squareful `h`, including arbitrary lower
coefficients: none affect the displayed top terms. In particular `G` is
nonzero for every integer `N>=2`.

The elimination uses no division by `h`. Set `t=X-c*Y-g(c)` and
`E(X,Y,c)=t^2+d*h*t+(f-Y)*h^2`. The source identity `A-c*B-g=h*u`,
together with `B=u^2+d*u+f`, gives `E(A,B,c)=0` by multiplication, also
on zeros of `h`. Here `c` in `E` is a formal polynomial variable, evaluated
at the source coordinate only at the end. Its degree is `4N-2`, with
leading coefficient

```text
H^4 * (G^2 + (2N/3)*G + F)
= -H^4*N^3*(2N-3)^3/(729*(N-1)^2*(2N-1)^2),
```

which is a nonzero constant. Terms involving `X,Y` have degree at most
`2N`, strictly less than `4N-2` for `N>=2`. Substituting `X=A,Y=B` and
dividing by that constant gives a monic equation for the source `c` over
`R`. The displayed monic quadratic for `u` has coefficients in `R[c]`.
Transitivity makes both `c` and `u` integral over `R`; since
`C[u,c]=R[c,u]`, it is a finite `R`-module. The leading coefficient is
independent of `A,B`, which is the needed global certificate.

For actual-source transfer, the prior result's admitted chart has
`u^q=1/x` and the unchanged literal `R` embedded in the chart cover field.
Monomial descent preserves the boundary restriction at `u=0`; if the
original degrees are at most `2n`, the descended degrees are at most two,
so the affine or quadratic producer makes the chart finite. Then `u` is
integral over `R`, hence `u^q=1/x` is integral over the normal source ring
`S` while lying in `Frac(S)`, a contradiction. No cover is identified with
the original source. The degree `n` remains the generic parametrization
degree and only `n|e_chart` is available; with `e_chart=s*e_M`, no
`n|e_M` conclusion follows.

## Conditional suffix that survives

Every admitted chart caught by the named quadratic-normal class is
excluded under the source hypotheses. After any polynomial target
automorphism, a hypothetical chart must have minimum component degree at
least `2n` and maximum at least `3n`, because the degrees after descent
are multiples of `n`, and a pair with both degrees at most `2n` is now
covered. This does not show every actual chart belongs to the quadratic
class. The primitive residual with both degrees at least two and at least
one at least three after every target automorphism remains open.

## REPLACEMENT ARGUMENT

None needed. The constant-leading elimination polynomial supplies the
claimed complete finiteness certificate.

## UNNECESSARY DEPENDENCIES

The bounded symbolic checks are not needed for the proof. The frozen affine
producer is used only in the degree-at-most-one and `h=0` cases; the new
nonconstant-`h` elimination is self-contained.

## NON-CLAIMS

The theorem does not force all actual source charts to have both degrees
at most `2n`, does not solve the primitive residual, and does not prove
JC2. It gives no divisibility of the normalizer ramification `e_M` by
`n`, and makes no identification of the chart cover with the source.

## REOPENING CONDITION

Reopen this route with a source-derived selector forcing an affine or
quadratic-normal coordinate in every admitted chart, or a uniform producer
for the remaining primitive degree-at-least-two class. Retain the actual
source map, literal `R`, all missing primes, and the distinction between
`K_source` and `K_cover`.
