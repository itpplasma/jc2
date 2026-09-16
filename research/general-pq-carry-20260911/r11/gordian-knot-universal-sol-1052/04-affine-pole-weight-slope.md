# Exact affine pole slope of the algebraized terminal eigenfunction

2026-09-16. **AUTHOR PROOF; independent review pending.**

This consumes the finite algebraization and mixed-fibre branch construction of
R12-04 at their stated author-proof scope. It tests whether the new integral
negative-eigenfunction theorem can be closed merely by multiplying by the
original binomial divisor. The answer is no, for an exact numerical reason.

## 1. Setup

Use the terminal data

    c=H/D>0,
    g=gcd(H,D), H0=H/g, D0=D/g,
    rho=(m+n)E-1,
    R0=h^a k^b,        am+bn=1,
    psi=k^m/h^n,
    Delta=Q0^m-Lambda*P0^n.

R12-04 constructs the normalized algebraic eigenfunction `Yhat` with

    V(Yhat)=-c Yhat,
    Yhat^D0=Phi*r^-H0,
    r=P0^a Q0^b,                                        (1)

where `Phi` is the V-constant lift of

    u=R0^H0.

Put

    Kq=C(psi,R0^H0),
    dq=[C(z):Kq].                                        (2)

R12-04 proves that `dq | H0`, `dq | rho`, and that the point below
`z=infinity` in `Kq` has ramification

    e0=rho/dq                                            (3)

over `psi=Lambda`. It also proves that after base change to the original
source, this produces an affine branch prime above every irreducible component
of `Delta=0` on which `P0 Q0` is a unit.

Fix such a component and the branch prime corresponding to `z=infinity`.

## 2. Valuation in the constant cover

Normalize the valuation at `z=infinity` by `ord_infinity(z)=-1`. Since

    ord_infinity(R0)=-E,

we have

    ord_infinity(u)=-H0*E.                              (4)

The extension `C(z)/Kq` is totally ramified of index `dq` there. Therefore,
for the normalized valuation `w` on `Kq`,

    ord_w(u)=-(H0*E)/dq =:-A.                           (5)

This is an integer because `u in Kq`.

At the corresponding source component, put

    s=zeta-Lambda=Delta/P0^n.

The Keller equation makes `Delta` reduced at its generic point and `P0` is a
unit, hence `ord_Delta(s)=1`. The base-changed constant cover has

    ord_w(s)=e0=rho/dq.                                 (6)

The lifted `Phi` has the same local constant-cover valuation as `u`, so at
the selected prime of `F=L(Phi)`:

    ord_F(Phi)=-A,      ord_F(s)=e0.                    (7)

No assertion about the ORIGINAL Keller extension is made here; `F/L` is the
auxiliary algebraization extension.

## 3. Pass through the D0-th root

Along `Delta=0`, both `P0` and `Q0` are units, so `r` is a unit. Equation (1)
therefore gives

    ord_F(Phi*r^-H0)=-A.                                (8)

Let

    h0=gcd(D0,A).

At any Kummer prime of `E=L(Yhat)` above this selected prime, the ramification
index contributed by adjoining the `D0`-th root is

    eK=D0/h0.                                           (9)

(An unramified factor in the unit does not change the valuation calculation.)
Thus normalized valuations in `E` satisfy

    ord_E(s)=eK*e0=D0*rho/(h0*dq),                       (10)

and from `D0 ord_E(Yhat)=ord_E(Phi*r^-H0)`:

    ord_E(Yhat)=-A/h0=-H0*E/(h0*dq).                    (11)

Consequently the exact pole slope relative to the original reduced affine
divisor is

    -ord_E(Yhat)/ord_E(Delta)
      = H0*E/(D0*rho)
      = c*E/rho.                                        (12)

All auxiliary indices `dq,h0` cancel.

## 4. Multiplication by the binomial divisor cannot preserve negativity

The least integer power of `Delta` that can remove this particular pole is
at least

    Nmin=ceil(c*E/rho) >= 1.                            (13)

Since

    V(Delta)=mn*Delta,                                  (14)

`Delta^N Yhat` is an Euler eigenvector of weight

    -c+N*mn.                                            (15)

But

    mn*E-rho=(mn-m-n)E+1>0                             (16)

for `1<m<n`. Hence every integer `N` satisfying the pole-clearing inequality
`N>=cE/rho` also satisfies

    N*mn >= c*mn*E/rho > c.                            (17)

Therefore

    -c+N*mn > 0.                                        (18)

### Theorem 4.1 (sharp failure of the Delta-clearing shortcut)

At the affine branch prime forced by the terminal mixed fibre, no power
`Delta^N` can simultaneously

1. clear the pole of `Yhat`, and
2. leave `Delta^N Yhat` with negative Euler eigenvalue.

Thus `02-integral-negative-eigenfunction-theorem.md` cannot be turned into a
terminal contradiction merely by clearing the explicit binomial branch
divisor.

## 5. Interpretation

The failure is structural, not a weakness of an integer ceiling. The ratio
of pole order to `Delta` order is `cE/rho`, whereas the Euler weight gained
per `Delta` is `mn`; their product crosses zero because the terminal power
map has total degree `mnE` strictly larger than the mixed-fibre infinity
index `rho`.

This explains why the R12-04 algebraic controls can have a polynomial
homological equation and yet a nonintegral normalized branch. A successful
integrality argument must use more than the existence of the affine divisor:
it must exploit the COMPLETE original pair marks, a two-derivation stable
lattice, or a resonance/descent identity which cancels the pole before a full
`Delta` factor is paid.

The result does not rule out a subtler polynomial multiplier with additional
structure; such a multiplier would have to retain a constant Euler eigenvalue
to feed Theorem 4 of note 02, and no such object is produced here.

**Route decision:** PIVOT from the one-divisor monicity shortcut to the
full-frame/different and marked-resonance constructions. The integrality
obstruction remains valid as a downstream consumer.
