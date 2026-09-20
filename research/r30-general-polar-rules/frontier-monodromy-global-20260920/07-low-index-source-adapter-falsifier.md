# A literal finite-normalizer falsifier for the low-index monic-key adapter

20 September 2026. **SCOPED EXACT CONTROL; not a Keller example.**

This note attacks the first bridge of
`R30_Y2_ALL_TAIL_LOW_INDEX_MONIC_KEY`: whether one actual finite-normalizer
record forces the missing-prime chart to have coprime positive pole orders
and `e <= min(m,n)`. The answer is no for finite-normalizer/source/branch
data alone. A global Keller-specific input would still be needed.

## 1. Literal source and full finite normalizer

Work in the original polynomial source

    B = C[x,y],
    r = x^2 y^2 - x,
    w = x y^2,

and put

    S = C[r,y,w]/(w^2 - w - r y^2),   Y = Spec(S).

The displayed relation holds literally in `B`. The surface `Y` is smooth:
the simultaneous equations `y=0`, `2w-1=0`, and `w^2-w-r y^2=0` are
inconsistent. The source map `X=Spec(B) -> Y` is the open immersion with

    X = Y \ E_1,
    E_1 = (y,w-1),       E_0 = (y,w).

Here `E_1` is the missing branch and `E_0` is retained. They are disjoint
copies of `A^1_r`; setting `y=0` gives exactly `w(w-1)=0`, so no finite
branch over the target divisor below is omitted.

The inverse source coordinate is `x=w/y^2` on `D(y)` and
`x=r/(w-1)` on `D(w-1)`. The relation gives the overlap identities, and
`D(y) union D(w-1)` is exactly the complement of `E_1`.

For any integer `e >= 1`, use the literal polynomial target map

    pi_e : Y -> A^2_{R,T},       R = r,  T = y^e.       (1)

It is finite because `y` satisfies `y^e-T=0` and `w` satisfies the displayed
monic quadratic. As a `C[R,T]`-module, `S` has the basis

    { y^j, y^j w : 0 <= j < e },                        (2)

so the generic degree is `2e`. The tower has degrees `e` and `2`: the first
comes from `y^e=T`, and the second from the nonsquare discriminant
`1+4 r y^2`. Since `S` is smooth (hence normal), it is the full integral
closure of `C[R,T]` in `C(x,y)`.

The source volume record is also retained. With `s=2w-1`,

    dx wedge dy = dr wedge dy / s,

on `D(s)`, and equals `dw wedge dy / y^2` on `D(y)`; these charts cover `Y`.
This control does not use a localization in place of the literal source.

## 2. All branches and the transverse index

The original-source Jacobian of (1) is

    J(pi_e) = e (2 x y^2 - 1) y^(e-1).                  (3)

Thus the target divisor `T=0` has pullback `e E_0 + e E_1`. At `E_1`, take
the local parameter `z=y` and retain the residue parameter `r`. The two
branches of the quadratic relation have

    w_1 = 1 + r z^2 - r^2 z^4 + O(z^6),
    x_1 = z^(-2) + r - r^2 z^2 + O(z^4),                (4)

for the missing branch, and

    w_0 = -r z^2 + r^2 z^4 + O(z^6),
    x_0 = -r + r^2 z^2 + O(z^4),                        (5)

for the retained branch. Equation (3) gives index `e` along `E_1` and
index `e` along `E_0`, including the special finite values of `r`; neither
branch is relabelled or discarded.

Now make the legal polynomial source shear

    X=x,       Y=x+y.

At the missing branch, (4) gives

    v(X) = -2,       v(Y) = -2,       gcd(2,2)=2.       (6)

The leading coefficients are both one. A local square-root change of the
uniformizer can make `X=z^(-2)` exactly without changing either valuation.
Choosing `e=3` gives

    e=3 > min(2,2),                                    (7)

while the pole orders remain noncoprime. Hence this one source-faithful
finite-normalizer record violates both desired hypotheses at once.

## 3. Exact scope

The map (1) is deliberately **non-Keller**: (3) is nonconstant and vanishes
along the two source branches for `e>1`. Therefore this is not a
characteristic-zero Keller counterexample and does not refute the possibility
of a genuinely Keller-specific theorem forcing the monic-key hypotheses.

It does refute the narrower adapter claim that the following data by
themselves force `gcd(m,n)=1` and `e <= min(m,n)`:

    literal polynomial source + full finite normalizer + smooth branches
    + retained/missing labels + finite target map + exact source volume.

The surviving conditional statement is exactly the low-index monic-key
theorem: once an actual Keller record separately supplies coprime positive
orders, `c_m=0`, and `e <= min(m,n)`, its global polynomial key excludes the
record. The first missing input is a Keller-specific source-global argument
that supplies those chart hypotheses (or an alternative obstruction covering
this control).

## 4. Exact replay

The independent oracle is
`check_07_low_index_source_adapter_falsifier.py`. It checks the literal
relation, smoothness obstruction, finite rank/basis data, both branch
expansions, both transverse indices, the sheared pole orders, and the
non-Keller Jacobian.

Replay command:

    PYTHONDONTWRITEBYTECODE=1 python3 \
      research/r30-general-polar-rules/frontier-monodromy-global-20260920/\
      check_07_low_index_source_adapter_falsifier.py

The checker returned `PASS_CONTROL` under Python 3.14.6 / SymPy 1.14.0.
Checker SHA256:
`b1c2bfee54f74fca11ec077c991109a7c8a6b408c3a9da2fc015b98945ad708e`.

**FIRST GAP:** global `J=1` (or an equivalent Keller-specific condition) ⇒
the coprime, positive-pole, low-index chart hypotheses. No universal coverage
or JC2 conclusion is claimed.
