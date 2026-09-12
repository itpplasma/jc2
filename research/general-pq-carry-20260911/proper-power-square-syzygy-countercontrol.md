# Proper-power square syzygy is not a first-jet theorem

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This is a reusable hostile control for the proper-power and zero-resultant
strata of the saturated square core. It separates two statements that are
often conflated: the square equation does not force the half-remainder
first-jet correction, but the exact intermediate bracket rejects the displayed
family. It is not a Keller pair and does not classify the remaining higher
jets.

## 1. Exact square family at arbitrary depth

Let `W(w)` be any nonconstant polynomial, let `c` be a constant, and choose
`gamma` with `gamma^3=36`. For every integer `m>=1`, put `Y=x^m` and define

    H=W,
    R=W^4,
    n=(gamma^2/6)*W^2,
    q=gamma*W^3,
    s=W^2+cW,
    q1=(gamma^2/3)*(W^3+cW^2),
    q2=2cW^2+c^2W,

    U=n+Y*s,
    Qbar=q+Y*q1+Y^2*q2.

Then, exactly modulo `gamma^3=36`,

    U^2=H*Qbar+Y^2*R.                                  (1)

With `rho=2m`, the hatted form is

    Nhat=x^rho U,
    Qhat=x^(2rho) Qbar,
    Rhat=x^(3rho) R,

and satisfies `Nhat^2=H*Qhat+Rhat`. The first correction is not the
half-remainder square root when `c!=0`:

    s-W^2=cW != 0.                                     (2)

The square equation therefore cannot be used by itself to assert the
TE-type first-jet alignment. This example lies on a maximally degenerate
zero-resultant component, since `R=H^4` and `Res_w(H,R)=0`.

## 2. The bracket repairs this particular obstruction

Use the normalized balanced bracket from the one-step transport calculation,
with `delta=2m` and `rho=2m`:

    B=(x U_x-(2delta-rho)U) Qbar_w
      -U_w (x Qbar_x-(3delta-2rho)Qbar)
      -2((x H_x-delta H)R_w
         -H_w(x R_x-(4delta-3rho)R)).                   (3)

The scalar row is at `k=5delta-3rho=4m`, so the displayed first row is
strictly intermediate. Direct expansion gives

    [x^m]B=-gamma*m*W^3*(5c+7W)*W'.                     (4)

This is nonzero for every nonconstant `W` and every constant `c`: in
characteristic zero, `W'` is nonzero, and the factor `5c+7W` cannot vanish
identically. Thus the entire displayed proper-power square-only family is
rejected before scalar order once the first bracket is imposed.

The exact replay checks (1)--(4) symbolically for arbitrary `W`, replays
depths `m=1,...,6`, and checks the zero resultant and nonzero row on a
concrete polynomial. Run:

    check_proper_power_square_syzygy_countercontrol.py

## 3. Exact boundary

The control proves neither a universal first-bracket theorem nor a theorem
for extra `H`/`R` jets, nonsquare first remainders, simultaneous corrections,
other timings, nonprimitive retained columns, the opposite endpoint, or
original-plane polynomial descent. The surviving first gap remains universal
intermediate-bracket transport on all saturated and proper-power strata,
followed by two-ended/source-root/descent coupling.
