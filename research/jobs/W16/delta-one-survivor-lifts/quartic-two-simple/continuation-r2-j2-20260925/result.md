# `[4,1,1]` survivor: universal first layer and exact second-row reduction

25 September 2026. Narrowing only; no same-array R2/J2 verdict. This continuation keeps the selected `q_chart=1,n=3,beta=s` carrier, even `d>=4`, coprime `h,k>=2`, marked coordinate `s`, and `kappa!=0`.

## Generality of the frozen first layer

Let `x=s-a`, `S=sigma*x^4*(x^2-delta^2)`, `Z=eta/(2*sigma*delta^2*x^3)`, with `sigma*delta*eta!=0`, and

```text
p=dh, q=dk, L=hk-h-k, w=dL+2,
A0=alpha*x^(2p)*(x^2-delta^2)^(p/2),
B0=beta*x^(2q)*(x^2-delta^2)^(q/2),
G0=gamma*x^(2w)*(x^2-delta^2)^(w/2).
```

These are valid polynomial leading coefficients for every retained even `d>=4`: `p,q` are even and `L` is odd, so `w` is even; also `L>=1`, hence `w>=6`. With `A1=p*A0/x^2`, `B1=q*B0/x^2`, `G1=G0*(Z+w/x^2)`, direct identities give

```text
h B0^(h-1) B1 - lambda k A0^(k-1) A1 = 0,
G1/G0 - (w/p)A1/A0 = Z,
2 S Z' + S' Z = eta.
```

Thus R1 and J1 are compatible after choosing nonzero `eta` to match the nonzero Jacobian constant. The formulas are polynomial uniformly: A1 and B1 have remaining central-root orders `2p-2`, `2q-2`; G1's worst pole has order three against central order `2w`. At the two simple roots neither correction has a pole. For marked top membership, `s^2/x^2-1=O(s^-1)` and `s^2 Z=O(s^-1)` at infinity, yielding the stated degree caps `3p-1,3q-1,3w-1`. These statements hold with the original marked `s`: if `a=0`, `U_P=U_Q=0`; if `a!=0`, their degree is generically the cap. This is an algebraic verification of the packet formulas, extending their parameter reasoning beyond the single executable sample; it does not prove a full coefficient array.

## Exact next rows

Since `D=d(h+k)-2>=18`, the `z^2` common-power coefficient is zero. Expanding it gives

```text
h B0^(h-1)B2 + binom(h,2)B0^(h-2)B1^2
 - lambda*(k A0^(k-1)A2 + binom(k,2)A0^(k-2)A1^2) = 0.
```

Using `lambda*A0^k=B0^h` and the frozen A1/B1 assignments, this solves rationally as

```text
B2 = (k/h)*(B0/A0)*A2
     + B0/(h*x^4)*(lambda*binom(k,2)*p^2 - binom(h,2)*q^2).
```

Polynomiality of this expression is an additional divisibility constraint on the same unknown polynomial `A2`; it is not automatic from the first layer. The exact Jacobian coefficient `J_2` is

```text
(w-2) A0' G2 - p A0 G2'
 +(w-1) A1' G1 - (p-1) A1 G1'
 +w A2' G0 -(p-2) A2 G0'
 = h*kappa*(h-1)*B0^(h-2)*B1.
```

The right side is nonzero. Importantly, `G2` is not an independent free correction: the full power identity fixes it at coefficient `z^(D+2)=z^(d(h+k))`. That coefficient involves higher entries of the finite A and B arrays, since `d(h+k)>p,q`; therefore the isolated R2/J2 pair does not close on A2,B2,G2.

The next membership rows are also literal same-array constraints. For `j=p-2`, `H^P_j` contains exactly the coefficients `a_(p-2)=A2`, `a_(p-1)=A1`, and `a_p=A0`; it must be polynomial in `u` under the fixed chart substitution. The `j=q-2` row analogously couples B2,B1,B0. Lower rows and coefficient endpoints remain imposed by the exact carrier system.

## Result and first unresolved bridge

An independent symbolic oracle confirmed the displayed coefficient formulas for R2 and J2 at four exponent pairs (including coprime `(2,3)`, `(3,2)`, `(2,5)`, `(3,4)`). This validates coefficient extraction, not existence or exclusion. No A2 satisfying its polynomiality and both marked membership rows together with the globally determined G2 was found or ruled out. The first gap is therefore the full elimination coupling R2/J2/H_(p-2)/H_(q-2) to R_(D+2) and the remaining high coefficients, separately retaining `a=0` and `a!=0`. No endpoint solve, exact pair, or all-row obstruction is claimed.
