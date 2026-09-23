# A fractional polar pole closes an infinite mixed F family

23 September 2026. AUTHOR-PROOF; fresh independent review required.
Source base `1a5f2e1be86ea01ae17d5fbd68f51a48a1358064`.

## Exact implication and boundary

On the smooth surface

    S: z²=1+4x²w,             z=2v-1,

fix any integer `k>=3`, put `m=3k`, and set

    A=x^m+x^(m-1)w+w²+x,     F=A+h(z),     h in C[z].       (1)

**Theorem.** Every such `F` has an actual critical point on `S`.
Consequently no such `F` has a regular nonzero-constant Poisson mate
in the F-surface ring.

The two retained restrictions are `w²+h(1)` and `w²+h(-1)` and hence
are nonlinear. The family is genuinely mixed in `x,w`, has
`deg_x A=m>2 deg_w A+2=6`, and includes the middle-degree band left
open by the reviewed mixed-rectangle theorem. At `deg h=2k`, its
leading polar terms **do** resonate. The new information is a fixed
half-integer residual pole that no lower polynomial profile can cancel.
This is a surface-output exclusion, not a normalization of arbitrary
bracket pairs or a plane JC2 conclusion. The actual surface relation,
the two retained lines, and one-dimensional complete polar curves
supply the decisive dimension-two property; nothing here applies to
the three-dimensional Keller control.

## The complete polar

Let `d=deg h`, with `d=-infinity` when `h=0`. On `x!=0`,
`(x,z)` are regular coordinates and
`w=(z²-1)/(4x²)`. The critical equations are

    D=x A_x-2w A_w=0,
    F_z=h'(z)+R=0,       R=z A_w/(2x²).                   (2)

Here

    D=m x^m+(m-3)x^(m-1)w-4w²+x.                      (3)

Its `x^m` and `w²` coefficients are nonzero constants. As in the
reviewed mixed-rectangle polar theorem, every reduced component of
`D=0` and of its finite double cover `z²=1+4x²w` has nonconstant
`x,w`, is finite over either coordinate, and has an infinite place.
At every infinite place both `x,w` have poles. Since (3) is quadratic
in `w`, every place above `x=infinity` follows one of the two distinct
formal branches below; they account for all infinite places.

At a finite omitted place `x=0`, equation (3) gives `w=0,z=±1`.
There `dF=dx`, so no retained critical point occurs. Moreover,
`A_x(0,0)=1`, and `D(x,0)=m x^m+x` is not identically zero. Thus `w`
is not identically zero on a polar component, and the polar identity

    R=z A_x/(4xw)                                          (4)

shows a pole at every finite omitted place. The term `h'(z)` is
regular there and cannot cancel it.

## The two branches at infinity

Write `a=m-3`, `K=m/a`, and `C=4K²/a`. Solving the quadratic (3)
over `C((x^-1))` gives

    w_+ = (a/4)x^(m-1)+ lower powers of x,
    w_- = -Kx+C x^(3-m)+O(x^(2-m)).                    (5)

The leading terms are simple, so these formal branches and their
quadratic `z` lifts account for every infinity place, including if
the polar curve is reducible.

On `w_+`, `z²~a x^(m+1)` and `A_w=x^(m-1)+2w~(m-1)x^(m-1)/2`.
Thus `R` has pole exponent `(3m-5)/2` in `x`. For `d>=1`, `h'(z)`
has exponent `(d-1)(m+1)/2`. Equality would require
`d=4-8/(m+1)`, strictly between three and four because `m>=9`;
no integer degree satisfies it. The larger term survives, so `F_z`
has a pole. For `d<=0`, `h'=0` and `R` itself has a pole.

On `w_-`, `z²~-4K x³`, `A_w/(2x²)~x^(m-3)/2`, and `R` has pole
exponent `m-3/2`. The exponent of `h'(z)` is `3(d-1)/2`.
They are unequal unless `d=2m/3=2k`, so `F_z` has a pole for all
other positive degrees. For `d<=0`, `h'=0` and `R` has a pole.
This leaves the genuine leading resonance.

## The resonant fractional term

Suppose `d=2k`. Let `s=z²`, and split the derivative uniquely as

    h'(z)=z P(s)+Q(s),          deg P,deg Q<=k-1.          (6)

On `w_-`, the Laurent series for `w` and `s` have **integer** powers
of `x`, while `z` has half-integer powers and leading exponent `3/2`.
Hence `Q(s)` cannot cancel any term of `z T`, where

    T=A_w/(2x²)+P(s)=x^(m-3)/2+w/x²+P(s).              (7)

Put `L=k-1`, and let `p_L` be the leading coefficient of `P`.
The coefficient of `x^(m-3)` in `T` is

    1/2+p_L(-4K)^L.                                    (8)

If it is nonzero, `zT` has a pole. If it vanishes, then
`p_L=-1/[2(-4K)^L]`. We now show a lower pole survives regardless
of all other coefficients of `P`.

Equation (5) gives

    s=s0+Delta,
    s0=1-4K x³,       Delta=4C x^(5-m)+O(x^(4-m)).      (9)

`P(s0)` has only nonnegative powers of `x³`, so no `x^-1` term.
In the Taylor expansion `P(s0+Delta)`, only the top term of
`P'(s0)Delta` can contribute at `x^-1`: its exponent is
`3(L-1)+(5-m)=-1`. Every lower coefficient contributes at most
`x^-4`, and `Delta²` contributes at most `x^(1-m)`.
The coefficient of `x^-1` in `P(s)` is therefore

    4C L p_L(-4K)^(L-1) = L C/(2K) = 2K/3.           (10)

The coefficient of `x^-1` in `w/x²` is `-K`. Thus the coefficient
of `x^-1` in `T` is `-K/3`, which is nonzero. Any nonzero higher term
already makes `zT` pole; if all higher terms cancel, this residual
term makes `zT` grow as `x^(1/2)`. The integer-power series `Q(s)`
cannot cancel either half-integer pole. Hence `F_z` also has a pole
at every `w_-` place in the resonant case.

Every omitted place of every complete normalized polar component is
now a pole of `F_z`. On each such component, this nonzero rational
function has a zero, and no zero lies at an omitted place. Its image
lies in the actual smooth chart `x!=0`; there (2) gives
`F_x=F_z=0`. Thus `F` has an actual critical point for every `h`,
completing the theorem.

## Controls and stopping scope

For `k=3`, `m=9`, the resonant leading coefficient is `-1/432`.
The deliberately tuned polynomial `h=-(z²-1)^3/432` cancels the
integer-step leading poles but leaves exactly the `-K/3=-1/2`
coefficient in (10). The simpler `F=x` has no critical point on
`S` and calibrates the ambient-minor oracle. The non-bimonic
critical-free control in the predecessor violates this theorem's
constant-extreme hypotheses and has constant retained restrictions.

`timeout 120 python3 check_ambient.py` exited zero (`check.log`). Its independent
surface-relation-plus-minors oracle finds interior critical points for
constant, nonresonant, and tuned resonant cases at `k=3,4`, and a unit
critical ideal for the coordinate control. These finite calculations
calibrate behavior, not the all-`k` proof. An initial checker trial
exited one because Singular rejected unexpanded polynomial powers in
the input; the final checker uses expanded expressions and reports
parser diagnostics as failures.

Closest reviewed sources: `research/autonomous-20260923/f-mixed-rectangle/`
and `research/autonomous-20260923/f-polar-resonance/`. The first supplies
the complete-polar endpoint method; the second identifies the possible
leading resonance. This proof settles it only for the explicit infinite
family (1), while strengthening its low-degree conclusion from
rational-mate exclusion to an actual critical point.
