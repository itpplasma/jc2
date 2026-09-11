# Exclusion of the beta=7, g=21, s=11, deg R=7 primitive lambda=0 stratum

11 September 2026. AUTHOR PROOF; independent review pending. This uses only the
finite square Euclid equation, the constant-remainder theorem and the existing
degree collapse. Original unrestricted JC2 remains OPEN.

## 1. Setup

Keep

    N^2=H Q+R,

with

    beta=7, d=3, g=21, s=11,
    R in C[t^7], deg R=7.

The degree-collapse theorem gives

    deg H_z <= 3s-g-deg R =5.

Hence source-root symmetry gives

    H=t^21+p14 t^14+p7 t^7
      +h5 t^5+h4 t^4+h3 t^3+h2 t^2+h1 t+h0,             (1)

where p14,p7 are complex constants.

Write

    N=u t^11+n10 t^10+...+n0,
    u!=0,
    a=n10/u.                                              (2)

Since deg N^2=22 and deg H=21, Euclidean division gives exactly

    Q=u^2(t+2a).                                         (3)

Put N=u M with M monic degree 11.

## 2. The high zero remainder rows are triangular

Because deg R=7, every coefficient of N^2-HQ in t-degrees 20,...,8 vanishes.
Solving the rows t^20,...,t^11 successively uses only division by nonzero
rational integers and gives

    M=t^11+a t^10
      -(a^2/2)t^9
      +(a^3/2)t^8
      -(5a^4/8)t^7
      +(7a^5/8)t^6
      -(21a^6/16)t^5
      +((33a^7+8p14)/16)t^4
      +(a(-429a^7+64p14)/128)t^3
      +(a^2(715a^7-32p14)/128)t^2
      +(a^3(-2431a^7+64p14)/256)t
      +(a^4(4199a^7-80p14)/256).                         (4)

No coefficient parameter is inverted.

## 3. Two incompatible high equations unless a=0

Substitute (4) into the remaining t^10 and t^9 coefficients.  Exact
simplification gives

    [t^10](N^2-HQ)/u^2
      =-7a^5(-4199a^7+64p14)/512,                        (5)

    [t^9](N^2-HQ)/u^2
      = 7a^6(-1615a^7+16p14)/256.                        (6)

Both must vanish because R has degree seven.

If a!=0, (5) and (6) force simultaneously

    p14=(4199/64)a^7,
    p14=(1615/16)a^7=(6460/64)a^7,

which is impossible. Therefore

    **a=0.**                                              (7)

## 4. The a=0 stratum kills the degree-seven remainder

Putting a=0 in the triangular solution (4) gives

    M=t^11+(p14/2)t^4.                                   (8)

The t^8 zero row then gives

    p7=p14^2/4.                                          (9)

Substitute (8)-(9) into the exact remainder.  Its t^7 coefficient is

    **[t^7](N^2-HQ)=0.**                                 (10)

But deg R=7 requires this coefficient to be nonzero. Contradiction.

Hence:

**The beta=7,d=3,g=21,s=11,deg R=7 nonconstant remainder stratum is empty.**

This is stronger than the earlier resultant-parity exclusion: it removes every
slope/marked-endpoint subcase of this degree-7 stratum and does not require
G(0)!=0 or Res(H,R)!=0.

A t-constant R remains in the already identified lower-degree Keller-descent
branch; no claim about lifting that descent to the original pair is added here.
