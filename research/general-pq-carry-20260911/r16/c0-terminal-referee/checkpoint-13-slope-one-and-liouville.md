# Checkpoint 13 mathematical note: slope-one closure and the exact residue boundary

Date: 17 September 2026.

## 1. Native slope-one sector closes

The branch `worker/r17-slope-one-support-wedge-20260917` at `86db4e0295c25f6779b97e078db8c8600a31b9f9` proves a literal original-plane theorem, not a corrected-series extrapolation.

Write `t=1/y`, `z=xy`, `a=rd`, `b=sd`, `N=a+b` and

`P=t^-a p(t,z)`, `Q=t^-b q(t,z)`.

The original polynomial hypotheses are exactly the two native wedges `i-j<=a` for every `p` monomial and `i-j<=b` for every `q` monomial. If `p(0,z)=C(z)^r` has a nonzero root and

`E=(a p-t p_t)q_z-p_z(b q-t q_t)=-kappa t^N+O(t^(N+1))`, `kappa!=0`,

then `J(P,Q)=kappa` plus terms `x^h y^k` with `h>k`.

The polynomial identity

`dR=Q dP+A_F dy`,

where

`A_F=integral_0^x J(P,Q)(u,y)du`,

`R=integral_0^x Q(u,y)P_x(u,y)du + integral_0^y Q(0,v)P_y(0,v)dv`,

is verified by differentiation. On a genuine Keller pair it becomes `dR=QdP+kappa xdy`.

Normalize a branch of the actual fibre through a nonzero face root as `t=tau^e`, `z=Z(tau)`, `Z(0)=alpha!=0`. Then `x=tau^e Z`, `y=tau^-e`, and on `P=c`

`Res(dR)=0`, while `Res(kappa xdy)=-kappa e alpha!=0`.

This contradiction is individual-place and survives arbitrary root multiplicity. It proves the slope-one mixed sector has no polynomial Keller solution. Review label: **INDEPENDENT-PASS**.

## 2. Canonical form of the obstruction

The same calculation yields a useful all-input theorem. For every normalized branch `gamma` of a fibre of a polynomial Keller pair,

`Res_gamma(xdy)=0`.                                           (1)

Now let `Phi=(X,Y)` be any polynomial source automorphism, `J(Phi)=delta in C*`. Then

`d(XdY-delta xdy)=0`.

The polynomial de Rham complex of affine two-space is exact in degree one, so for a polynomial `S`

`XdY-delta xdy=dS`.

Hence on every normalized branch

`Res(XdY)=delta Res(xdy)`.                                  (2)

Therefore zero versus nonzero Liouville residue is invariant under every legal polynomial source automorphism. This rules out a hidden use of a source shear to manufacture the slope-one contradiction from a branch on which the canonical residue vanishes.

## 3. Exact arbitrary-slope formula

For

`x=tau^A X(tau)`, `y=tau^-B`, `X(0)!=0`,

directly

`xdy=-B X(tau) tau^(A-B-1)dtau`.

Thus

`Res(xdy)=-B [tau^(B-A)]X(tau)`.                           (3)

There are three sharply different cases.

1. `A>B`: the requested coefficient has negative index, so the residue is automatically zero. The exact-differential mechanism has no content at this order.
2. `A=B`: the coefficient is `X(0)!=0`; (1) gives an immediate contradiction. This is precisely the slope-one theorem.
3. `A<B`: (1) forces the later coefficient `[tau^(B-A)]X` to vanish. The first signed face determines `X(0)` but not this later coefficient; proving it nonzero requires additional native-row/global data.

Equation (3), together with (2), gives the precise boundary of the slope-one method. It is stronger than saying only that the proof 'does not obviously generalize': it proves that any argument using only a polynomial primitive of the constant area form has the same branch residue after legal source changes.

## 4. Terminal implication

The integrated RNS structure still supplies the shared perfect-power first face, monomial short edge, all-row recurrence, half-divisibility and nonzero endpoint. Checkpoint 13 now removes the entire primitive signed slope `A/B=1` sector.

The surviving terminal RNS theorem must address `A/B!=1`. In the `A<B` direction the exact next scalar target is `[tau^(B-A)]X`; in the `A>B` direction a different global invariant is required because the Liouville residue vanishes identically at leading order. Neither the conductor packet, P1/P2 componentwise data, nor the existing all-row recurrence presently supplies that missing implication for every RNS support.

No explicit polynomial counterexample is produced.

OPEN