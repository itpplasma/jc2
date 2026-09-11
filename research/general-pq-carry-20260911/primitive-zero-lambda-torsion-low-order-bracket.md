# Universal low-order bracket obstruction for finite Cantor torsion classes

11 September 2026. AUTHOR PROOF; independent review pending. This is a reusable
lemma for the primitive lambda=0 square core. It applies to every finite Cantor
torsion class of a linear spectral remainder and is not restricted to beta=5.
Original unrestricted JC2 remains OPEN.

## 1. Setup

Keep the primitive lambda=0 square system

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,

and assume the fixed linear spectral remainder

    R=c t^beta+c0,
    c,c0 in C*,
    beta>=3.

Put

    u=lc_t(N),
    U=Q/u^2,
    N=K U+V,
    deg V<deg U.

Suppose one Cantor reduction has the finite torsion form

    R-V^2=lambda t^e U,                                  (1)

with

    1<=e<beta,
    lambda in C(z)^*.

Write

    V=v0+v1 t+v2 t^2+... .                               (2)

## 2. The low coefficients of V vanish up to the torsion index

Because the right side of (1) is divisible by t^e and R has no positive
monomial of t-degree below beta, comparison modulo t^e gives

    V^2 == c0 mod t^e.                                   (3)

The constant coefficient yields

    v0^2=c0,

so v0 is a nonzero complex constant after choosing one of the two square roots.
Since char C=0 and v0!=0, the coefficients of t,t^2,...,t^(e-1) in (3) vanish
triangularly:

    **v1=...=v_(e-1)=0.**                                (4)

Indeed, at the first index j with 1<=j<e the t^j coefficient of V^2 is
2 v0 v_j because every v_i with 0<i<j has already vanished.

## 3. The e-th coefficient controls U(0)

At t-degree e the same triangular argument gives

    [t^e](R-V^2)=-2 v0 v_e,                              (5)

because e<beta and all mixed terms involving v_i with 0<i<e vanish.  Comparing
with (1),

    **lambda U(0)=-2 v0 v_e.**                           (6)

Thus

    U(0)=0  iff  v_e=0.                                  (7)

## 4. The scalar bracket forbids v_e=0

Assume for contradiction v_e=0. Then (6) gives U(0)=0 and hence

    Q(z,0)=u(z)^2 U(z,0)=0                               (8)

identically in z. Therefore also Q_z(z,0)=0.

From N=K U+V, equations (4),(7) give

    N(z,0)=V(z,0)=v0 in C*,                              (9)

so N_z(z,0)=0. Finally

    R_t(0)=0                                             (10)

because beta>=3. Therefore at t=0

    [N,Q](z,0)=0,
    [H,R](z,0)=H_z(z,0)R_t(0)=0.                         (11)

This contradicts

    [N,Q]-2[H,R]=(8/3)J,
    J!=0.

Hence every actual torsion branch satisfies

    **v_e!=0, and therefore U(0)!=0.**                    (12)

No coefficient was inverted except the hypotheses lambda!=0 and v0!=0 already
forced by the torsion/squarefree setup. In particular no zero stratum is lost.

## 5. Immediate frontier consequences

For beta=5,s=12,deg R=5,Cantor e=2,

    V=v3 t^3+v2 t^2+v0

because v1=0, and (12) gives

    **v2!=0.**

The degree comparison in the existing Cantor classification already gives
v3!=0. Thus the live e=2 case has the safe nonzero normalization data

    v2*v3!=0.                                            (13)

For beta=7,s=13,deg R=7:

- e=2 forces v1=0 and v2!=0;
- e=3 forces v1=v2=0 and v3!=0.

These are permanent zero-stratum guardrails for the weighted reductions of the
remaining finite torsion classes.

## 6. Scope

This lemma does not by itself exclude a nonzero torsion class. It removes the
lowest coefficient-zero stratum uniformly and supplies exactly the safe
nonvanishing needed for invariant weighted coordinates in the next finite
eliminations. It should be used before any saturation or division by v_e.
