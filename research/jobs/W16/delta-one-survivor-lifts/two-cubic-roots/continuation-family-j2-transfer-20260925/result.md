# Two cubic roots: exact first-jet J2 criterion and a uniform survivor

25 September 2026. Uniform narrowing for the selected `q_chart=1,n=3,beta=s`
carrier, profile `h=2,k=5`, every even `d=2n>=4`, arbitrary distinct marked
roots `a,b`, and `kappa!=0`. The fixed-jet pole obstruction is controlled
exactly by the two root orders of `A1`. The marked first-layer caps allow jets
meeting both conditions; an explicit family also
solves the same-array `R1,R2,J1,J2` coefficient rows. This is not a full
power/Jacobian/membership array.

## Normalization and first rows

Put `R=(s-a)^3(s-b)^3`, `m=(a+b)/2`, `Delta=b-a`, and normalize the nonzero
leading constants as

```text
A0=alpha*R^(2n), B0=beta*R^(5n), G0=gamma*R^(3n+1),
p=4n, q=10n, w=6n+2, D=14n-2, beta^2=lambda*alpha^5.
```

No change of marked coordinate is made. Define
`eta=-kappa*beta/(2*n*alpha*gamma)`, which is nonzero. The first power row and
the first Jacobian row give, respectively,

```text
B1=(5/2)*(beta/alpha)*R^(3n)*A1,
Z=G1/G0-(w/p)*A1/A0,
2*R*Z'+R'*Z=2*eta,
Z=-4*eta*(s-m)/(Delta^2*(s-a)^2*(s-b)^2).
```

The rational solution for `Z` is unique: the homogeneous solution is a
constant times `R^(-1/2)`, which cannot give polynomial `G1` because `R` has
odd order three at both marked roots. Thus each polynomial `A1` fixes `B1,G1`.

The top `P` cap is equivalent to
`deg(A1)=12n-2` and `lc(A1)=p*alpha`. The other top caps follow from the exact
identities

```text
U_Q=(5/2)*(beta/alpha)*R^(3n)*U_P,
U_W=s^2*G0*Z+(w/p)*(G0/A0)*U_P,
U_P=s^2*A1-p*A0,
```

so `deg(U_Q)<=30n-1` and `deg(U_W)<=18n+5` whenever `deg(U_P)<=12n-1`.

## Exact local J2 criterion

For any polynomial `A2`, the correctly indexed second Jacobian row is

```text
(w-2)A0'G2-p*A0*G2'
+(w-1)A1'G1-(p-1)A1*G1'
+w*A2'G0-(p-2)A2*G0'=2*kappa*B1.
```

Set `G2=R^(3n)*V`. The first and last terms involving `G2,A2` reduce this to

```text
V'=F0+(w*gamma/(4*n*alpha))*(A2/R^(2n-1))',
F0=((w-1)A1'G1-(p-1)A1*G1'-2*kappa*B1)/(4*n*alpha*R^(5n)).
```

Put `T=gamma*Z/R^(2n-1)`. Direct expansion of `G1`, using the ODE and the
displayed value of `eta`, gives the exact identities

```text
[ (w-1)A1'G1-(p-1)A1G1'-2*kappa*B1 ]/R^(5n)
  =(w-1)*(A1*T)'
   +(w/p)*(n+1)*gamma/alpha * (A1^2/R^(4n-1))',
w*A2'G0-(p-2)*A2*G0'
  =w*gamma*R^(5n)*(A2/R^(2n-1))'.
```

Thus the `A2` contribution is an exact derivative, and more strongly the
first-jet part is an exact derivative for every polynomial `A1`:

```text
F0 = derivative of
     (w-1)/(4*n*alpha) * A1*gamma*Z/R^(2n-1)
     +(w/p)*(n+1)*gamma/(4*n*alpha^2) * A1^2/R^(4n-1).
```

Write `nu_r=ord_r(A1)` for `r=a,b`, and
`M=ceil((3n-3)/2)`. The local pole-order requirement for a polynomial `G2`
is exactly

```text
nu_a>=M and nu_b>=M.
```

Indeed, if `nu_r<M`, then `G1` has order `3n+3+nu_r`, and the leading term of
`(w-1)A1'G1-(p-1)A1G1'` has exact order
`2*nu_r+3n+2 < 6n-1`. Its coefficient is nonzero: after removing the two
leading local coefficients it is
`(n+1)*(2*nu_r-12n+3)`. The `A2` term has order at least `9n+2`, while `B1`
has order `9n+nu_r`; neither can cancel it. Since `R^(5n)` has root order
`15n`, this makes `V'` have a pole of order greater than `9n+1`, impossible
when `G2` is polynomial. Conversely, when `nu_r>=M`, every numerator term
has order at least `6n-1`, so the pole order is at most `9n+1`.

Thus, for every polynomial `A1`, all local residues vanish. The two order
bounds are necessary and sufficient for a polynomial `G2` in `J2` (for any
polynomial `A2`). The bound controls the primitive pole orders, and the exact
derivatives give a rational primitive. The `A2` term adds the polynomial
`(w*gamma/(4*n*alpha))*R^(n+1)*A2` to `G2`.

## Uniform top-cap and J2 survivor

Choose a monic polynomial `H` of degree `12n-2-2M` with `H(a)H(b)!=0`
(such polynomials exist for every `a!=b`). Define

```text
A1=p*alpha*(s-a)^M*(s-b)^M*H.
```

Then `deg(A1)=12n-2`, `lc(A1)=p*alpha`, and its orders at `a,b` are exactly
`M`. The associated `B1,G1` therefore satisfy `R1,J1`, all three marked top
caps, and the exact local `J2` criterion.

For an explicit same-layer extension, take `A2=0` and

```text
B2=(15/8)*(lambda*alpha^3/beta)*R^n*A1^2.
```

This solves `R2`. A polynomial solution of `J2` is `G2=R^(3n)*V`, where

```text
V=(6n+1)/(4n*alpha) * A1*gamma*Z/R^(2n-1)
  +(w/p)*(n+1)*gamma/(4n*alpha^2) * A1^2/R^(4n-1)
```

Differentiation and `2*R*Z'+R'*Z=2*eta` give the displayed `J2` row exactly.
At either root, the two terms of `V` have pole orders at most
`6n-1-M` and `12n-3-2M<=9n`; multiplication by `R^(3n)` clears all poles.
This is a same-array `R1,R2,J1,J2` survivor with the first-layer membership
caps in the original coordinate `s`.

## Scope and closest controls

The reviewed fixed jet has `A1=8*floor(R^4/s^2)` at `n=2,a=2,b=5`, hence
`ord_a(A1)=ord_b(A1)=0<M=2`; its reviewed order-eight term is exactly the
first case excluded by this criterion. The new family changes that first jet
and gives a polynomial `G2`, so the fixed-jet obstruction does not transfer
uniformly. The earlier `A2=0` next-membership failure used the different fixed
first jet and does not test this family.

The first remaining gap is the high power row `R_(D+2)` tying this constructed
`G2` to the same complete power array, together with literal rows
`H^P_(p-2),H^Q_(q-2)` and all later rows. No full R/J/H array, chart admission,
source transfer, W16, or JC2 conclusion is claimed.

The verifier checks two exact representatives and independently recomputes
`R1,R2,J1,J2`, polynomiality, root orders, and the marked caps. The formulas
and pole-order/exact-derivative proof above provide the uniform
characteristic-zero argument for all stated parameters.
