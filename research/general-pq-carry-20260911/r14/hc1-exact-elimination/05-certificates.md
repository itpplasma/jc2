# HC1 exact certificates

## Certificate C1: fixed sparse-P exclusion

Let `E_ab` be the coefficient of `x^a y^b` in `J(P,Q)-1` for the fixed-P
family in `04-char0-reconstruction.md`. The imported X1 certificate gives
the following two literal syzygies:

    E_30,112 - (24/19)lambda E_15,56
      + (3264/703)lambda*mu E_8,36
      - (22272/703)lambda*mu^2 E_1,16
      + (384/19)lambda^2 E_0,0
        = -(384/19)lambda^2;

    E_28,80 - (68/61)mu E_21,60
      + (3264/2501)mu^2 E_14,40
      + (328/25)lambda E_13,24
      - (4352/2501)mu^3 E_7,20
      + (233088/1525)lambda*mu E_6,4
      + (34816/2501)mu^4 E_0,0
        = -(34816/2501)mu^4.

Thus `lambda^2` and `mu^4` belong to the literal coefficient ideal without
any parameter saturation. Over C, `lambda=mu=0`; then `P=x` and `Q=y+g(x)`.
The inverse is explicitly `(r,s) -> (r,s-g(r))`, so no two distinct source
points collide. This is an exact characteristic-zero certificate for the
fixed sparse-P family, with all bounded Q coefficients retained.

The cofactor checker covers all 2,125 Q-columns and all 4,341 Jacobian rows.
The replay payload is
`results/remote-scluster/exact-scluster/results/x1-dual-independent.json`.
The underlying certificate file has SHA-256
`2fac794f8e0f0b54379d8dc49becfc3d94aa082ca10f57b1f529ff4649141708`.
This remains `AUTHOR PROOF` / exact replay, not unrestricted JC2 closure.

## Certificate C2: fixed-A obstruction

For `A=4*(Y-1)*(Y+2)^2/27`, `A_Y=4*Y*(Y+2)/9` is a nonunit. Since
`J(A,Q)=A_Y Q_T`, no polynomial Q can have nonzero constant Jacobian with
A fixed. This proof covers every finite support cap simultaneously and does
not use numerical roots, modular arithmetic, or division by a potentially
zero parameter. The machine-readable replay is
`results/remote-scluster/exact-scluster/results/x2-fixed-A.json`.

## Hostile controls

The fresh exact run also verifies that the NC3c/X2 rational contacts are not
native polynomial maps, that the polynomialized X2 pair has nonconstant
Jacobian, and that a genuine polynomial automorphism has no supplied
distinct collision. Thus none of these controls is accepted as a Keller
counterexample. The zero-parameter X1 stratum is retained rather than
discarded by saturation.

There is no `1 = sum A_i f_i` certificate for the complete H6 system here:
that system was not supplied by X1, and manufacturing one from the raw
rectangle would change the mathematical scope. The two certificates above
are therefore deliberately labelled by their exact scopes.
