# Cyclic ordinary unions: exact infinity-transport control, v2

21 September 2026. Corrected scratch FALSIFIER. V1 is preserved at
`/tmp/sol-cyclic-union-infinity-control.md`, SHA-256
`1f59a95d1c9cbd4a7fad6e31bb86a7620904747eae70d56d44b6e4fc6bafba44`.
Its two printed discriminant values were wrong; the polynomials and all
qualitative conclusions were correct. No repository or git state is changed.

This is not a Keller control and does not concern the graph-dual theorem,
whose scope excludes degree type `(3,5)`.

## 1. Family, implicit equation, and infinity expansion

For `a in C*`, set

    p_a(t)=t^3+a t,
    q_a(t)=t^5+(5/3)a t^3+(5/9)a^2 t.                 (1)

Eliminating `t` gives the exact image equation

    5a^6 x-9a^5 y+135a^3 x^3+729x^5-729y^3=0.        (2)

The curve has degree five. Its parametrization is birational because its
function-field degree divides both coprime coordinate degrees `3` and `5`.

Put `x=p_a(t)=z^3`, choosing the branch `t/z -> 1`. Formal reversion gives

    t=z-(a/3)z^(-1)+(a^3/81)z^(-5)
        +(a^4/243)z^(-7)+O(z^(-11)),                  (3)

and substitution gives

    q_a=z^5+(5a^3/81)z^(-1)
             -(a^5/243)z^(-5)
             +(10a^6/6561)z^(-7)+O(z^(-9)).           (4)

Thus

    q_a=x^(5/3)+(5a^3/81)x^(-1/3)+O(x^(-5/3)).        (5)

The nonnegative-power Puiseux part is independent of `a`. For `a^3!=b^3`,
unshifted branches first differ at `x^(-1/3)`, whereas a nonzero relative
vertical shift introduces a constant difference.

## 2. Intrinsic ordinary profile

There are no cusps for `a!=0`, since

    p_a'=3t^2+a,
    q_a'=5(t^4+a t^2+a^2/9),

and the second parenthesis is `-a^2/9` wherever `p_a'=0`.

For `t!=u`, put `s=t+u`, `v=tu`. Equality of the `p_a` values gives

    v=s^2+a.                                           (6)

Equality of the `q_a` values then gives

    s^4+a s^2+a^2/9=0.                                (7)

Writing `Y=s^2/a`, this is `Y^2+Y+1/9=0`. Its two nonzero distinct roots,
each with two square roots, give four unordered parameter pairs. They have
`t!=u`, since `Y=-4/3` is not a root. Their image points are distinct because
the common `x` value is `-s(s^2+a)` and

    [Y(Y+1)^2]_(Y_1)-[Y(Y+1)^2]_(Y_2)
      =-(Y_1-Y_2)/9 !=0.

The tangent determinant is

    p_a'(t)q_a'(u)-p_a'(u)q_a'(t)
      =-(5/3)(t-u)(t+u)
         (2a^2+3a t^2+3a u^2+9t^2u^2).               (8)

On (6)--(7), the last factor is `2a(3s^2+2a)`, nonzero because
`Y=-2/3` is not a root. Hence the four singularities are transverse ordinary
nodes, and the birational immersion has no other affine singularities.

## 3. Rational pair and exact resultant

Take `a=1`, `b=2`, and vertically shift the second curve by `c`:

    D_(2,c):u |-> (p_2(u),q_2(u)+c).

Eliminating `u` from `p_1(t)=p_2(u)` and `q_1(t)=q_2(u)+c` gives, up to the
nonzero scalar `-1/729`,

    R_c(t)=729c^3-2187c^2t^5-3645c^2t^3-1215c^2t
      +2187ct^10+7290ct^8+8505ct^6+4050ct^4+675ct^2+288c
      +945t^9+2835t^7+2556t^5+795t^3+160t.            (9)

At `c=0`,

    R_0=t f_0(t),
    f_0=945t^8+2835t^6+2556t^4+795t^2+160.            (10)

The corrected primitive integer discriminant is

    disc_t(f_0)
      =1296190862096829959814748307610795648000000.   (11)

It is nonzero, and `f_0(0)=160`, so (10) has nine distinct affine roots.

At `c=1`, after removing the irrelevant sign and denominator,

    f_1=2187t^10+945t^9+7290t^8+2835t^7+8505t^6+369t^5
        +4050t^4-2850t^3+675t^2-1055t+1017.           (12)

Its corrected primitive integer discriminant is

    disc_t(f_1)
      =-97105890183715664114967311323128931616846952931242336990000000000.
                                                               (13)

It is nonzero, so the shifted pair has ten distinct affine intersections.
Simplicity in the normalization resultant makes each corresponding branch
intersection transverse. At the visible `c=0`, `t=u=0` intersection, the
slopes `5/9` and `10/9` independently confirm transversality.

## 4. Reproducible discriminant command

Equations (11)--(13) were recomputed from the displayed primitive integer
polynomials, with no monic rescaling:

```python
import sympy as s
t=s.symbols('t')
f0=945*t**8+2835*t**6+2556*t**4+795*t**2+160
f1=(2187*t**10+945*t**9+7290*t**8+2835*t**7+8505*t**6
    +369*t**5+4050*t**4-2850*t**3+675*t**2-1055*t+1017)
print(s.discriminant(f0,t))
print(s.discriminant(f1,t))
```

The exact outputs are (11) and (13). This convention explains why the
incorrect rational values printed in v1 matched neither the primitive nor
the monic discriminants.

## 5. Infinity multiplicity and falsifier

The two projective curves have degrees five and no common component. The
normalization resultant counts affine branch intersections with local
multiplicity. Bezout therefore gives

    I_infinity(D_1,D_(2,0))=25-9=16,
    I_infinity(D_1,D_(2,1))=25-10=15.                 (14)

At both shifts the components are distinct, each has four intrinsic ordinary
nodes, all finite mutual intersections are transverse at smooth component
points, and two components cannot have a triple-component point. Yet their
infinity intersection multiplicity changes.

Therefore a cyclic-core union transport locus cannot be defined only by
component noncoincidence and ordinary finite geometry. It must also fix the
infinity Puiseux/contact data, or directly require a constant simultaneous
SNC resolution at infinity. This does not challenge any graph-dual result.

## 6. Frontier record

MODE / RESULT: FALSIFY; v2 corrects only the two exact discriminants.

EVIDENCE: exact rational elimination, corrected integer discriminants, and
Bezout calculation (14).

FIRST GAP: none for this concrete control pending independent review.

SURVIVING CONDITIONAL SUFFIX: C/166 remains usable on a separately verified
constant-infinity marked transport stratum.

NON-CLAIMS: no Keller control, graph-dual refutation, broad cyclic-union
classification, or nonordinary-contact theorem.
