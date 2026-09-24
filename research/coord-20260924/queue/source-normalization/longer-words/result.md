# Arbitrary reduced Jung words of length at least three at D0

24 September 2026. **AUTHOR-PROOF; independent review not requested.**
Scoped valuation result for `SOURCE_AUTOMORPHISM`; no graph or queue state
is changed.

## Exact claim

Use the literal chart

```text
t=xy,  rho=x^3*y^2,  x=rho/t^2,  y=t^3/rho
```

at the generic point of `D0={t=0}`. Thus `v=ord_D0` has residue field
containing the transcendental unit `rho`, with `v(x)=-2`, `v(y)=3`, and
`v(c)=0` for every nonzero `c in C`. The ordered mark requires
`v(XY)=1`.

Let `Aut(C^2)=Aff *_S E`, with `S=Aff intersect E` and

```text
E: (x,y) -> (a*x+p(y), b*y+c),  a,b in C^*,  deg(p)>=2,
A: (x,y) -> (A*x+B*y+u, C*x+D*y+w),  AD-BC != 0,  C != 0.
```

For every reduced alternating word `W=g_1 o ... o g_n` with `n>=3`,
where every `A` syllable is outside `S` and every `E` syllable is
nonlinear, its output `(X,Y)=W(x,y)` satisfies

```text
v(X)<0,  v(Y)<0,  v(XY)<0.
```

In particular no such word preserves the ordered D0 mark. This holds for
all coefficients and translations. It extends the two reviewed
length-three exclusions to every longer reduced word in this amalgam
normal form.

## Valuation recurrence

Write an affine syllable's top-left and lower-left coefficients as `A`
and `C`. If a current pair has values `v(X)=r<v(Y)=s<0`, then applying
an outer affine syllable gives the exact recurrence

```text
(r,s) -> (r,r)   if A != 0,
(r,s) -> (s,r)   if A = 0.
```

Indeed, `C*X` uniquely gives the second coordinate value `r`. If `A!=0`,
`A*X` uniquely gives the first coordinate value `r`. If `A=0`,
invertibility forces `B!=0`, and `B*Y` uniquely gives its value `s`.
Translations have value zero and cannot cancel these poles.

Now apply an outer triangular syllable of degree `d>=2` to either affine
output. Its second coordinate has value `r`. Its leading polynomial
term in the first coordinate has value `d*r`, strictly below both the
old first-coordinate value and `r`. Lower polynomial terms and the
linear `x` term cannot cancel it. Thus

```text
(r,r) or (s,r) -> (d*r,r),   with d*r<r<0.
```

This is the reusable step: an affine syllable preserves a negative
minimum pole order, and each following nonlinear triangular syllable
strictly multiplies that pole order by its degree. No equal-value
leading-term cancellation occurs in these steps.

## Initial three-syllable block

Read the word from right to left, the order in which its factors act.
Its rightmost three syllables have one of the two reviewed patterns.

If they are `E-A-E`, the one-affine-factor packet gives, with `d` the
degree of the outer `E` syllable,

```text
(v(X),v(Y))=(-2*d,-2).
```

For the seed calculation, the inner triangular map leaves `v(x_1)=-2`
and `v(y_1)>=0`; the middle affine's lower-left coefficient is nonzero,
so `v(y_0)=-2`, while `v(x_0)>=-2`. The outer degree-`d` polynomial
then uniquely dominates in `X`, and its translated second coordinate
has value `-2`. This is already negative in both coordinates and has
`v(X)<v(Y)`. If there is another syllable, it is affine. The recurrence
above gives `(-2*d,-2*d)` or `(-2,-2*d)` according as its top-left
coefficient is nonzero or zero. If another triangular syllable follows,
of degree `e`, both cases give `(-2*d*e,-2*d)`.

If the rightmost three syllables are `A-E-A`, let `d` be the degree of
the middle `E`. The affine-triangular-affine packet gives

```text
(-2*d,-2*d)   if the outer affine top-left coefficient is nonzero,
(-2,-2*d)     if it is zero.
```

For this seed, the inner affine's lower-left coefficient gives
`v(y_1)=-2` and its first coordinate has value at least `-2`. The middle
degree-`d` triangular map gives values `(-2*d,-2)`. At the outer
affine, its lower-left coefficient makes the second value `-2*d`; its
first value is `-2*d` when the outer top-left coefficient is nonzero,
and `-2` otherwise (then invertibility forces its upper-right
coefficient nonzero). This proves both displayed cases, including all
translations.

Both pairs have negative coordinates and negative sum. If the word is
longer, its next outer syllable is triangular. In either displayed case
the second-coordinate value is `-2*d`, while the first-coordinate value
is at least `-2*d`; a degree-`e` triangular syllable therefore gives
`(-2*d*e,-2*d)`, with strict first-coordinate inequality. The common
recurrence then handles every remaining alternating syllable. If the
word ends at any intermediate affine step, the recurrence's terminal
sums are `2*r` or `r+s`, both strictly negative; if it ends after a
triangular step, the sum is `(d+1)*r<0`.

The strict inequalities use only nonzero leading coefficients,
`C!=0`, and the determinant condition (which forces `B!=0` when
`A=0`). Arbitrary constant terms and translations are covered.

## Boundary and package fields

- **Exact source and consumer:** the `SOURCE_AUTOMORPHISM` D0 test in
  `docs/proof-graph.yaml`; this result concerns only reduced Jung words
  in `Aff *_S E`.
- **Controls:** the reviewed `E-A-E` packet
  `one-affine-factor/` and reviewed `A-E-A` packet `aff-tri-aff/`, pinned
  in the adjacent `freeze.json`.
- **First remaining gap:** reduced words of syllable length one or two,
  and any transformation outside this reduced alternating family. This
  does not classify the full marked stabilizer.
- **Cheap falsifier:** an allowed reduced word of length at least three
  with an exact D0 valuation `v(XY)=1`; the strict recurrence excludes
  one at every coefficient choice.
- **Next test:** handle any needed length-one/two cases separately, then
  audit the remaining marked charts only for a D0-preserving candidate.
- **Owned output:**
  `research/coord-20260924/queue/source-normalization/longer-words/`.

No full-stabilizer normal form, all-word descent, actual Keller-source
normalization, or JC2 conclusion follows. The one-subgroup normal form
and this D0 recurrence do not establish such a descent.
