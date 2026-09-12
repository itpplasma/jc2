# First-order balanced deformation cokernel

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This isolates the first-order obstruction left after the saturated balanced
leading family. It records the full square row, the bracket row, and the exact
test for whether a leading-pair tangent direction can remove the correction.

## 1. Saturated data and arbitrary first correction

Let `delta>0`, `h>=1`, and use

    G=D T^3,
    r=D S^3,
    q=gamma D T S^2,
    n=(gamma^2/6)D T^2 S,
    gamma^3=36,
    gcd(T,S)=1.                                            (1)

Write the first correction as

    H=G+x^h a+O(x^(h+1)),
    R=r+x^h b+O(x^(h+1)),
    U=n+x^h u+O(x^(h+1)),
    Q=q+x^h v+O(x^(h+1)).                                 (2)

In the normalization

    U^2-HQ=x^(2h)R,

the order-`x^h` square row is

    **2 n u=a q+G v.**                                    (3)

The leading `r` enters the square equation at order `x^(2h)`; the correction
`b` enters only at order `x^(3h)`. Neither belongs in (3). The order-`x^h`
normalized bracket row is

    0=(3h-2delta)u q'-(2delta-2h)n v'
      +(3delta-4h)u'q-(5h-3delta)n'v
      -2(h-delta)a r'+2delta G b'
      -2(4delta-6h)a'r+2(7h-4delta)G'b.                  (4)

Primes are derivatives in the base coefficient variable. Equation (4) is the
full first-order bracket condition; square compatibility alone is insufficient.

## 2. Complete square-row syzygy coordinates

After substituting (1), cancelling the nonzero factor `D T`, and using
`gcd(T,S)=1`, equation (3) becomes

    (gamma^2/3)T S u=gamma S^2 a+T^2 v.                  (5)

Its complete polynomial solution is

    a=T A,
    u=(3/gamma)S A+T L,
    v=(gamma^2/3)S L,                                    (6)

for arbitrary `A,L` in `C[w]`; `b` is free at this order. To see this, reduce
(5) modulo `T` first to get `T|a`, then reduce the divided equation modulo `T`
to get `u-(3/gamma)SA` divisible by `T`. Substitution gives the formula for
`v`. No division by `D`, `T`, or `S` occurs in the polynomial argument.

Thus the bracket equation (4), after (6), is the only first-order condition
left on the two square-row syzygy parameters `A,L` and the free remainder
correction `b`.

After expanding (4) in these coordinates and reducing `gamma^3=36`, that
remaining equation is the following polynomial identity:

    0=(7h-4delta)T S^3 A D'
      +gamma(4delta-7h)T^2 S^2 L D'
      +2(7h-4delta)T^3 b D'
      +7(3h-2delta)D S^3 A T'
      +gamma(13delta-21h)D T S^2 L T'
      +3delta D T S^2 A S'
      +delta D T S^3 A'
      +6(7h-4delta)D T^2 b T'
      -2delta gamma D T^2 S L S'
      -delta gamma D T^2 S^2 L'
      +2delta D T^3 b'.                                  (7)

This is the reduced first-order transport equation. It retains derivatives of
the syzygy parameters and of the free remainder correction; no factor is
divided out.

## 3. Valuation cascade

Put

    k=7h-4delta,
    c=3h-2delta.

For an irreducible `pi|T`, assume `pi` divides neither `D` nor `S`, and write
`e=ord_pi(T)`, `a=ord_pi(A)`, `ell=ord_pi(L)`, and `m=ord_pi(b)`. The three
possible lowest valuation levels in (7) are

    e+a-1,
    2e+ell-1,
    3e+m-1,

with indicial coefficients

    7c*e+delta*a,
    gamma*((13delta-21h)*e-delta*ell),
    2*(3k*e+delta*m),                                    (8)

respectively. A uniquely minimal level cannot occur with a nonzero displayed
coefficient. In particular, if `T` is squarefree and `gcd(T,D S)=1`, then

    c!=0  ==>  T divides A.                             (9)

Writing `A=T B`, a second reduction modulo `T` gives

    21h!=13delta  ==>  T divides S B-gamma L.            (10)

For an irreducible `pi|S`, assume `pi` divides neither `D` nor `T`, and write
`e=ord_pi(S)`. The lowest levels are

    3e+a-1,
    2e+ell-1,
    m-1,

with indicial coefficients nonzero multiples of `3e+a`, `2e+ell`, and `m`.
Therefore

    m>=min(3e+a,2e+ell).                                  (11)

Consequently, once `S|b` is known, the bracket equation itself gives
`S^2|b`. The remaining support-containment step is not automatic.

Reduction of (7) modulo `S` always gives

    S divides delta D T b'+k(TD'+3DT')b.                  (12)

If `deg S>deg D+deg T+deg b-1`, the right side must vanish. For `b!=0` this
integrates to

    b^delta D^k T^(3k) in C^*,

or, valuation-by-valuation,

    delta*ord_pi(b)+k*ord_pi(D)+3k*ord_pi(T)=0.           (13)

Thus `k>0` and nonconstant `D T` force `b=0`; `k=0` forces `b` constant;
`k<0` retains the integral nonnegative valuation modes. At a prime of `D`,
when `k!=0` and `gcd(D,T)=1`, reduction gives

    rad(D) divides S^3 A-gamma T S^2 L+2T^2 b.            (14)

If `D` is squarefree, `A=T B`, and
`C=(S B-gamma L)/T`, this sharpens to `D|S^2 C+2b`.

The degree condition is genuinely needed. For pairwise-coprime nonconstant
`D,T,S`, take `delta=7`, `h=1`, so `k=-21`, and set `A=L=0`,
`b=D^3T^9`. Then (7) vanishes exactly and `S` need not divide `b`. This is
only a first-order differential mode; the next-square congruence above kills
the `A=L=0` class when `T` is nonconstant and `gcd(T,S)=1`.

## 4. Leading-pair tangent directions

The infinitesimal changes induced by

    D -> D+x^h d,
    T -> T+x^h t,
    S -> S+x^h s

are

    a_tan=T^3 d+3DT^2 t,
    b_tan=S^3 d+3DS^2 s,

    u_tan=(gamma^2/6)(T^2S d+2DTS t+DT^2s),
    v_tan=gamma(TS^2d+DS^2t+2DTSs).                     (8)

Using `gamma^3=36`, these tangent corrections satisfy the square row (3).
They are the removable leading-pair directions, not an assertion that every
solution of (3)-(4) is tangent.

## 5. Exact cokernel criterion

There exist `d,t,s` with `(a,b)=(a_tan,b_tan)` if and only if

    **T^2 divides a,**
    **S^2 divides b,**
    **D divides S*(a/T^2)-T*(b/S^2).**                    (9)

Indeed, after writing `A=a/T^2` and `B=b/S^2`, equations (8) become

    A=T d+3D t,
    B=S d+3D s.

The first two divisibilities make `A,B` polynomial, and the last condition is
exactly the compatibility condition modulo `D`; the displayed formulas then
construct `d,t,s`.

This is a genuine cokernel obstruction. For example, take pairwise coprime
nonconstant `D=z`, `T=z+2`, `S=z+1`, and choose

    a=T^2,
    v=0,
    u=(3/gamma)T S,
    b=0.

Then (3) holds exactly, while (9) fails because `D` does not divide `S`.
Thus the square row does not automatically remove leading-pair directions.

The full first row does not remove them either on the resonant stratum. Take
`7h=4delta`, for example `h=4, delta=7`, and set

    a=u=v=0,
    b=1.                                                 (11)

Equation (3) vanishes. In (4) the only possible term is
`2(7h-4delta)G'b`, so the bracket row vanishes as well. But (9) fails because
`S^2` does not divide `1` when `S` is nonconstant. This is a first-row
survivor, not a full Laurent lift: the higher square rows, where the retained
`r` and then `b` enter, remain to be solved.

Thus the bracket equation may further restrict the cokernel away from the
resonance, but it does not remove the resonant obstruction. That restriction
is precisely part of the unresolved transport problem.

## 6. Next square row kills the displayed resonant survivor

The resonant first-row survivor does not extend through the next square row
when `T` is nonconstant and `gcd(T,S)=1`. Allow arbitrary coefficients of
`H,N,Q` at order `x^(2h)` and call them `H_2,N_2,Q_2`. Since the order-`x^h`
coefficients of those three series are zero, the coefficient of `x^(2h)` in

    N^2-HQ=x^(2h)R

is

    2n N_2-H_2q-G Q_2=r.                                (12)

Substitute (1), cancel the nonzero common factor `D`, and obtain

    (gamma^2/3)T^2S N_2-gamma T S^2 H_2-T^3 Q_2=S^3.     (13)

The left side is divisible by `T`, whereas the right side is not because
`gcd(T,S)=1`. Hence the displayed `a=u=v=0,b=1` first-row survivor is killed
at order `x^(2h)` for every nonconstant `T` in this coprime saturated stratum.
This is still only a local higher-row obstruction; it does not control other
first-order classes or simultaneous corrections.

## 7. General next-square congruence

For an arbitrary first-order square-row solution in the syzygy coordinates
(6), let `H_2,N_2,Q_2` denote the order-`x^(2h)` coefficients of `H,N,Q`.
The coefficient of `x^(2h)` in the square equation is

    2n N_2-H_2q-G Q_2=r-u^2+a v.                         (14)

Substitution of (1) and (6) gives

    r-u^2+a v
      =D S^3-(gamma/4)S^2 A^2
        +(gamma^2/6)T S A L-T^2L^2.                     (15)

The right side is a perfect-square completion:

    r-u^2+a v
      =D S^3-(T L-(3/gamma)S A)^2.                       (16)

Put `M=T L-(3/gamma)S A`. Since the left side of (14) is divisible by `D T`,
every polynomial lift must satisfy

    **D T divides D S^3-M^2.**                            (17)

In particular `D|M^2`; for every irreducible `pi|D`,
`ord_pi(M)>=ceil(ord_pi(D)/2)`. If `D` is squarefree this strengthens to
`D|M`. These are valuation statements, not saturation: repeated factors and
zero choices of `A,L,M` remain included.

Every term on the left side of (14) is divisible by `D T`. Therefore every
polynomial lift with this first-order data must satisfy the exact necessary
congruence

    **D T divides
      D S^3-(gamma/4)S^2 A^2
        +(gamma^2/6)T S A L-T^2L^2.**                   (18)

In particular, reduction modulo `T` gives
`T | D S^3-(gamma/4)S^2A^2`; reduction modulo `D` gives the complementary
condition from the remaining three terms. These conditions retain common
factors and zero strata; they are necessary only, not a higher-row closure.

## 8. Non-tangent square/bracket survivor

The first-order bracket equation and the complete square equation still admit
a non-tangent common-factor family. Let nonzero `T,S,E` satisfy `gcd(T,S)=1`
and `deg(T)>0`, and set

    D=T^2 S E^2,
    A=(gamma/2)T S E,
    L=(1/2)S^2 E,
    b=0.                                                  (19)

Then (6) gives

    a=(gamma/2)T^2 S E,
    u=2T S^2 E,
    v=(gamma^2/6)S^3 E.                                  (20)

The square identities are

    2nu=aq+Gv,
    u^2-av=r.                                             (21)

Therefore `N=n+x^h u`, `H=G+x^h a`, `Q=q+x^h v`, and `R=r` satisfy the
square equation exactly for every `x`, with no higher square correction.

Define

    Xi=S^3 A-gamma T S^2 L+2T^2 b.                        (22)

The reduced bracket equation (7) factors identically as

    delta D T Xi'
      +((7h-4delta)T D'+7(3h-2delta)D T')Xi.             (23)

For (19), `Xi=0`, so the first bracket row vanishes for every `delta>0` and
`h>=1`. Tangent removal would require

    D divides S(a/T^2)-T(b/S^2)=(gamma/2)S^2 E,           (24)

which fails at every root of nonconstant `T`. This is an exact non-tangent
survivor through the full square identity and first bracket row, but not a
full four-identity or global Laurent construction: higher bracket rows,
scalar coupling, both-end conditions, and original-plane descent remain open.

## 9. Resonant monomial control

The common-factor survivor has a genuine higher-row hostile control on the
monomial subfamily `T=w`, `S=E=1`, `D=w^2`. Set `z=x^h` and `rho=2h`:

    H=w^5+(gamma/2)w^2 z,
    U=(gamma^2/6)w^4+2w z,
    Q=gamma w^3+(gamma^2/6)z,
    R=w^2.                                                    (25)

The exact square identity is `U^2-HQ=z^2R`. Direct expansion of the recorded
normalized bracket gives

    B=(gamma^2/3)(3delta-5h)z^2.                             (26)

Thus the exact normalized square/bracket survivor persists at every bracket
row when `3delta=5h`; for positive integral orders this is `h=3k,
delta=5k`. With `R` fixed, arbitrary homogeneous second square corrections
have the form `H_2=wA_2`, `U_2=(3/gamma)A_2+wL_2`,
`Q_2=(gamma^2/3)L_2`, and their next bracket row is

    delta w^3 A_2' + 2(20h-11delta)w^2 A_2
      -gamma delta w^4 L_2'
      +gamma(21delta-40h)w^3 L_2
      -(gamma^2/3)(5h-3delta).                               (27)

All correction-dependent terms are divisible by `w^2`, so this row kills the
monomial class off the resonance. At resonance the zero second correction is
allowed, and (25) has no higher terms, so this is an exact normalized control,
not a first-order-only survivor.

It remains non-terminal. At resonance, with `v=w/x^k`, undoing the normalized
weights makes `(H,U,Q,R)` a tuple of one-variable polynomials in `v`; the
reconstructed pair consequently has zero Jacobian. Also `H(0,w)=w^5` is a
proper power, outside the primitive zero-endpoint setup. The exact scope and
replay are in `second-bracket-resonance-control.md` and
`check_second_bracket_resonance_control.py`.

## 10. Scope

This is a first-order obstruction and consumer. It does not construct a full
Laurent branch, solve resonant higher rows, handle simultaneous higher
leading-pair corrections, or prove global polynomial descent. Exact replays:
`check_first_order_balanced_deformation_cokernel.py` and
`check_balanced_syzygy_bracket_reduction.py`.
