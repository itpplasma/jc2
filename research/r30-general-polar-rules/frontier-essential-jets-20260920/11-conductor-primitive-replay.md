# Exact replay: conductor primitive and non-Keller falsifier

20 September 2026. **EXACT-COMPUTATION-SCOPED; review required.**
This packet audits the finite source-algebra formulas and the conductor
identities in the concurrent conductor/primitive candidate. It does not assert
that the displayed algebra contains a Keller pair, and it does not prove the
open implication that a Keller pair must have constant boundary restrictions.

## Frozen source algebra

Use the original polynomial ring C[x,y] and

    H=y^2-x^3-2x, K=xH-1,
    L=xK^2, U=yK^3, V=yHK, W=yH^2.

The checker verifies the six displayed surface identities with

    A=(1+K)^3+2(1+K)H^2+H^4,

and the finite-normalizer relation U^2=H K^6+L^3+2 L K^4.

It also replays the even/odd source decomposition. For
R=x^3+2x+H, [f,g]_0=f_x g_H-f_H g_x, and

    T(f,g)=g(f_x-R_x f_H)+2R[f,g]_0,

direct reduction modulo y^2-R gives J(P,Q)=E+yO for
P=a+yb and Q=c+yd, with

    E=T(a,d)-T(c,b),
    O=2[a,c]_0+d b_x-b d_x+R_x(bd_H-db_H)+2R[b,d]_0.

Several exact polynomial tuples are replayed, so this is an identity check,
not an appeal to a finite coefficient box.

## Conductor primitive

On the central curve K=0, use

    x=z^-2, y=z^-3+z, H=z^2, W=z(1+z^4).

The residue ring is contained in C[z^2,z(1+z^4)], and the four points a
with a^4=-1 identify the pairs a,-a. For

    R0=(3/5)xy-(8/5)yH, alpha=x dy-dR0,

the replay gives

    R0=3/5 z^-5-z^-1-8/5 z^3,
    alpha=(24/5) z^2 dz.

For the explicit source-polynomial control

    Pc=H+V,
    Qc=(1/4)H^2+W H^2(28+27H^2),

the restrictions are

    p=z^2,
    q=z^4/4+z^5(1+z^4)(28+27z^4).

Modulo a^4+1, the exact conductor identities are

    integral[-a,a] p q' dz = (16/5) a^3,
    p'(a)q'(-a)-q'(a)p'(-a)=16a.

The original-plane Jacobian is also replayed. It is divisible by H^2,
so J(Pc,Qc) vanishes on the source curve H=0. This confirms the intended
non-Keller scope and records the necessary warning: a local boundary-order
phrase such as 1+O(W) is not an original-plane Keller identity.

## Scope and first unsupported bridge

The replay closes only the displayed source identities, conductor actions,
and the non-Keller diagnosis. It does not prove that a pair P,Q in the
displayed source algebra with J(P,Q)=1 cannot exist, nor does it construct
the actual retained-prime ideal or all other missing components. The first
unsupported implication remains

    J(P,Q)=1 on the source algebra
      -> P|E and Q|E are both constant.

That implication is the live Y2 positive-essential gap.

## Replay

PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-essential-jets-20260920/check_conductor_primitive_replay.py

Expected status:

    PASS_EXACT_CONDUCTOR_PRIMITIVE_NONKELLER_CONTROL
