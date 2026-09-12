# Resonant monomial control for the balanced square/bracket lift

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This is a hostile control for the non-tangent common-factor survivor in
`first-order-balanced-deformation-cokernel.md`. It tests the next bracket row
without promoting a normalized auxiliary solution to a plane Keller pair.

## 1. Exact normalized family

Use the recorded normalized bracket

    B=(xN_x-(2delta-rho)N)Q_w
      -N_w(xQ_x-(3delta-2rho)Q)
      -2((xH_x-delta H)R_w
         -H_w(xR_x-(4delta-3rho)R)).

Set `rho=2h`, `z=x^h`, and work in `C[gamma,x,w]/(gamma^3-36)`. The
specialization

    H=w^5+(gamma/2)w^2 z,
    N=(gamma^2/6)w^4+2w z,
    Q=gamma w^3+(gamma^2/6)z,
    R=w^2                                                     (1)

satisfies the exact identities

    N^2-HQ=z^2 R,
    B=(gamma^2/3)(3delta-5h)z^2.                              (2)

Thus the full normalized square and bracket identities both hold when

    3delta=5h.                                                (3)

For positive integral `h,delta`, this is `h=3k`, `delta=5k`.

## 2. General exact no-higher-correction row

The same square-compatible affine-`z` construction works for arbitrary nonzero
`T,S,E` with `gcd(T,S)=1` and `D=T^2 S E^2`. Since the normalized bracket is
bilinear, the `z^0` and `z^1` rows vanish and the exact remaining term is
`B=z^2 K`, where

    K=(gamma^2/3)S^4E * (
      (3delta-5h)SE T' - hTE S' + (delta-2h)TS E').          (4)

Thus `K=0` is equivalent to the valuation equations

    (3delta-5h)ord_pi(T) - h ord_pi(S)
      +(delta-2h)ord_pi(E)=0                                 (5)

for every irreducible `pi`. Under `deg(T)>0` and `gcd(T,S)=1`, the complete
polynomial classification is:

* if `delta<5h/3` or `delta>=2h`, no solution exists;
* if `3delta=5h`, then `S,E` are constants and `T` is arbitrary;
* if `5h/3<delta<2h`, then `S` is constant and, with
  `a0=3delta-5h`, `q0=2h-delta`, `g0=gcd(a0,q0)`,

      T=t0 P^(q0/g0),
      E=e0 P^(a0/g0),                                      (6)

  for a nonconstant polynomial `P` and nonzero constants `t0,e0`.

Every classified case has `B=0` identically. Hence it supplies no required
nonzero Keller scalar. In the strict case, and also at resonance after writing
`h=3k`, undoing the weights reduces the tuple to one variable
`V=P(w)/x^(g0)` (respectively `V=T(w)/x^k`), so the reconstructed pair is
degenerate as well. This is an exact control for the affine-`z`, fixed-`R`
ansatz, not a classification of moving-remainder or higher-correction lifts.

The only way this exact `z^2` row can instead be a nonzero scalar in `w` is

    S,E in C^*,  deg(T)=1,  3delta != 5h,                    (7)

in which case `K=(gamma^2/3)(3delta-5h)T'`. Indeed `S^4E` already divides
`K`; if it is nonconstant, `K` cannot be a nonzero constant. With `S,E`
constant, the displayed formula is a nonzero multiple of `T'`, which is
constant exactly for linear `T`. Thus the affine fixed-`R` ansatz has one
monomial scalar-producing slice; whether that slice can meet both endpoint
covers and the original plane descent is a separate question.

The scalar convolution occurs at relative order
`k=5delta-3rho=5delta-6h` because this ansatz has `rho=2h`. The `z^2` row can
therefore be the scalar row only if

    2h=5delta-6h.                                          (8)

Combining this with (7) gives `h=5m`, `delta=8m`. But the scalar slice has
`deg(G)=5`, while every endpoint with `g=deg(G)` obeys
`delta=d(beta-alpha)<beta*d=g`; here `delta>=8`. Hence the fixed-`R`, affine
first-correction ansatz cannot supply the required nonzero scalar producer in
the endpoint normalization. This uses only the scalar-order and endpoint
inequality; moving remainders and higher corrections remain outside it.

## 3. Next-row obstruction away from resonance

Keep `R=w^2` exactly and allow a second square-row correction. Since the
first correction has `u^2-av=r`, the homogeneous second square row has the
complete polynomial form

    H_2=w A_2,
    N_2=(3/gamma)A_2+w L_2,
    Q_2=(gamma^2/3)L_2,                                      (9)

with `A_2,L_2 in C[w]`. The coefficient of `x^(2h)` in the bracket is

    delta w^3 A_2' + 2(20h-11delta)w^2 A_2
      -gamma delta w^4 L_2'
      +gamma(21delta-40h)w^3 L_2
      -(gamma^2/3)(5h-3delta).                               (10)

Every correction-dependent term is divisible by `w^2`. Therefore this
polynomial row cannot vanish unless (3) holds. At resonance, the zero second
correction is allowed, and (1) already has no terms beyond `x^(2h)` in either
identity; hence its normalized bracket vanishes at every order.

This only controls the displayed monomial stratum with `R` fixed. It does not
classify second corrections with a moving remainder, or the general
`T,S,E` family.

## 3A. Moving-remainder extension at the scalar row

For the scalar slice `T=w`, `S=E=1`, allow the homogeneous second square row
and a moving remainder at the same order:

    H_2=w A_2,
    N_2=(3/gamma)A_2+w L_2,
    Q_2=(gamma^2/3)L_2,
    R_2=B_2,

with `A_2,L_2,B_2 in C[w]`. At this displayed square-row truncation `B_2` is
free; it first enters the full square identity at order `x^(4h)`. Direct
expansion of the same normalized bracket gives its `x^(2h)` coefficient as

    delta w^3 A_2' + 2(20h-11delta)w^2 A_2
      -gamma delta w^4 L_2'
      +gamma(21delta-40h)w^3 L_2
      +2delta w^5 B_2'
      +40(2h-delta)w^4 B_2
      -(gamma^2/3)(5h-3delta).                         (10A)

The new `B_2` terms are divisible by `w^4`; all correction terms remain
divisible by `w^2`. Therefore a nonzero constant scalar at this row still
cannot be cancelled by a moving remainder: the constant obstruction vanishes
only at `3delta=5h`. This is a necessary next-row obstruction, not a completed
moving-remainder lift; higher rows and moving remainders in the general
`T,S,E` family remain open.

## 3B. General moving-remainder ideal obstruction at `z^2`

Retain the common-factor family of section 2 and allow arbitrary homogeneous
second square corrections

    a_2=T A_2,
    u_2=(3/gamma)S A_2+T L_2,
    v_2=(gamma^2/3)S L_2,

with arbitrary `A_2,L_2 in C[w]`, together with an arbitrary moving remainder
`R=r+z^2 B_2+...`. These are the complete polynomial solutions of the
homogeneous `z^2` square row; `B_2` is free there. Let `B_2^br` denote the
coefficient of `z^2` in the normalized bracket, to distinguish it from the
remainder coefficient `B_2`.

Direct expansion with `rho=2h` gives

    B_2^br = K
      -(2delta-2h)n v_2' +(4h-2delta)u_2 q'
      +(3delta-4h)u_2' q -(6h-3delta)n'v_2
      +2delta G B_2' -2(2h-delta)a_2 r'
      +4(4h-2delta)G'B_2 -2(4delta-6h)a_2'r,       (10B)

where `K` is the exact affine-family term in (4):

    K=(gamma^2/3)S^4E * (
      (3delta-5h)SE T' - hTE S' +(delta-2h)TS E').

Every term in (10B) lies in the principal ideal `E*C[w]`: `u,v` contribute
the factor `E`, while `n,q,G,r` have factor `E^2` and their derivatives still
have factor `E`; the same holds for `K`. Hence, if `E` is nonconstant, this
entire `z^2` row cannot be a nonzero scalar in `C[w]`, even with arbitrary
`A_2,L_2` and moving `B_2`. This is an exact ideal obstruction, not a
classification of later rows. The unit case `E in C^*`, later scalar order,
higher corrections, endpoint matching and plane descent remain open.

## 4. Why this is not a JC2 construction

At resonance write `h=3k`, `delta=5k`, and `v=w/x^k`. Undoing the normalized
weights gives

    (H~,N~,Q~,R~)
      =(v^5+(gamma/2)v^2,
        (gamma^2/6)v^4+2v,
        gamma v^3+(gamma^2/6),
         v^2).                                                 (11)

All four entries depend on the single variable `v`. The reconstructed pair

    A~=H~^2+N~,
    B~=H~^3+(3/2)H~N~+(3/8)Q~

therefore has identically zero Jacobian. It cannot satisfy the four
polynomial inverse identities.

There is also an endpoint arithmetic obstruction in the primitive zero-endpoint
setup: here the zero-endpoint leading row is `H(0,w)=w^5`, a proper power. If
that setup is imposed with `g=beta*d=5`, primitivity forces `d=1,beta=5` and
`delta=d(beta-alpha) in {1,2,3,4}`, incompatible with (3) for positive
integral `h`. This is scoped to that endpoint hypothesis; it does not close
the general retained common-factor family or the unrestricted JC2 target.

The exact replay is `check_second_bracket_resonance_control.py`.

## 5. Constant-defect resonant family

The retained zero stratum has another exact family, distinct from the
`D=T^2 S E^2` survivor. Let `T(w)` be any nonzero polynomial, let `h` be a
positive even integer, and put `delta=3h/2`, `z=x^h`. With `gamma^3=36`, set

    H=T^3+(gamma/3)T z,
    N=(gamma^2/6)T^2+z,
    Q=gamma T,
    R=1.                                                  (12)

Then direct expansion gives

    N^2-HQ=z^2 R,

and the full normalized bracket is zero. The first correction is
`(a,u,v,b)=((gamma/3)T,1,0,0)`, which is non-tangent whenever `T` is
nonconstant because the tangent criterion requires `T^2|a`. This family
therefore survives the complete square identity and every normalized bracket
row on the resonant `3h=2delta` slice. It has zero scalar carrier and is a
one-variable/degenerate control after the relevant weight undoing; no JC2
construction follows. Replay: `check_second_bracket_resonance_control.py`.
