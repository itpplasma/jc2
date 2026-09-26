# Uniform second-layer normal form and exact rank strata

26 September 2026. **AUTHOR-LEVEL; independent review required.**
Mode/result: genuine narrowing of W16_INTEGRALITY, not a profile exclusion.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The reviewed two-cubic arbitrary-A1 primitive dominates another rank study on
that profile. The new delta is its extension to **every delta-one leading
profile**, an exact simultaneous R2/J2 polynomial-solvability test, and the
rank formula below. In particular A1=0 and first-row resonance values are
forcing strata, not rank drops of this linear operator. All cancellations
are retained, including the reviewed quintic-simple cancellation stratum.

## Scope and normal form

Work over C in the unchanged selected carrier
`I=C[t,st,s^2*t,s^3*t+s]`, with the same finite P,Q,W arrays and every R/J/H
row of the reviewed strict-membership system. Keep kappa nonzero. This lemma
characterizes only their necessary second layer; it never changes s or
constructs a source pair. Put

```
p=dh, q=dk, L=hk-h-k, w=dL+2, D=d(h+k)-2>2,
h,k>=2, gcd(h,k)=1,
a=A0=alpha*r^h, b=B0=beta*r^k, g=G0=gamma*r^L*S,
S^d=r^2, r,S monic, alpha*beta*gamma != 0,
beta^h=lambda*alpha^k, tau=k/h, rho=w/p,
x=A1, y=A2, j=G1, Z=j/g-rho*x/a.
```

Here the polynomial S and g are the actual J0 leading data; r=1 is allowed.
All coefficient polynomials use the marked coordinate. Assume R1 and J1,
so B1=tau*b*x/a is polynomial and the exact nonzero J1 forcing is retained.
For **arbitrary polynomial y**, every rational solution of corrected J2 is

```
G2 = F(y)+C*r^L,                 C in C,
F(y)=rho*(g/a)*y + (w-1)/p*(x*j/a)
                    - w*(w+p-2)/(2*p^2)*(g*x^2/a^2).       (1)
```

Equivalently F/g is
`rho*y/a + (w-1)/p*(x/a)*Z + rho*(rho-1)/2*(x/a)^2`.
There is no assumed rational primitive, residue condition, or division by
A1, Z, a resonance constant, or rho-1. Since r^L is polynomial, adding C
cannot cancel a finite pole of F. Thus polynomial J2 solvability for fixed y
is exactly `F(y) in C[s]`.

**Proof.** Write u=a'/a. J0 gives g'/g=rho*u. R1/J1 and
`q(h-1)=p+w-2` give the J2 forcing as
`((p+w-2)/p)*(x/a)*E1`, where
`E1=(w-1)*a'*j-p*a*j'+w*x'*g-(p-1)*x*g'`.
Insert (1) in the raw z^2 coefficient of
`A_s*(wG-zG_z)-(pA-zA_z)*G_s`: expansion gives exactly that forcing.
Subtracting this particular solution leaves
`(w-2)*a'*H-p*a*H'=0`, or `H'/H=L*r'/r` when H is nonzero.
Thus `(H/r^L)'=0` and H=C*r^L, including H=0. This proves completeness.
The executable independently extracts both coefficients before simplifying
with g'/g=rho*u; its abstract identity leaves p,w,a,x,y,j arbitrary.

## Polynomial invariant over the parameter ring

Equation (1) is equivalently the single cleared relation

```
2*p^2*a^2*G2 - 2*p*w*a*g*A2 - 2*p*(w-1)*a*A1*G1
 + w*(w+p-2)*g*A1^2 = 2*p^2*C*a^2*r^L.             (2)
```

This relation is polynomial in all profile and first-row parameters. Together
with R1/J1 it is equivalent to J2 with the auxiliary scalar C, at every
admissible complex specialization. It requires no generic maximal minor.
Keep `alpha,beta,gamma,kappa` inverted (and any root differences defining a
distinct-root stratum). A polynomial-ideal implementation may instead add
`v*alpha*beta*gamma*kappa-1=0`, also including the defining nonzero root
differences in that product. Do not divide by a root difference on its zero
locus: if a collision remains admissible it is treated with its actual S and
multiplicities. No scheme-theoretic elimination or reducedness claim is made.

## Complete simultaneous R2/J2 polynomial gate

R2 forces
`B2=tau*(b/a)*y+tau*(tau-1)/2*(b*x^2/a^2)`.
Define

```
TB=-tau*(tau-1)/2*b*x^2,
TG=w*(w+p-2)/(2*p^2)*g*x^2-(w-1)/p*a*x*j,
db=gcd(a,b), dg=gcd(a,g), Mb=a/db, Mg=a/dg.
```

Gcds/moduli are taken up to nonzero scalar. Existence of polynomial
`A2,B2,G2` is equivalent to these three exact tests:

1. `a*db divides TB` and `a*dg divides TG`.
2. Form residues `yb mod Mb` and `yg mod Mg` by solving
   `tau*(b/db)*yb = TB/(a*db) mod Mb` and
   `rho*(g/dg)*yg = TG/(a*dg) mod Mg`.
   Each multiplier is a unit modulo its modulus; modulus 1 imposes nothing.
3. `yb-yg=0 mod gcd(Mb,Mg)`.

If these pass, the generalized polynomial CRT gives one residue T modulo
`M=lcm(Mb,Mg)` and **all** solutions are

```
A2=T+M*V,                           V in C[s],
B2=B2(T)+tau*(b*M/a)*V,
G2=F(T)+rho*(g*M/a)*V+C*r^L.                     (3)
```

All displayed coefficients of V are polynomial. Proof: clearing a^2 in the
two formulas gives `tau*a*b*y=TB mod a^2` and
`rho*a*g*y=TG mod a^2`. Solvability of each congruence is precisely its
gcd divisibility test; division then gives test 2, and CRT gives test 3.
This proves necessity, sufficiency, and completeness, without discarding any
zero coefficient or possible cancellation in TG.

At a root of r of multiplicity m put
`e=h*m, f=k*m, v=(L+2/d)*m`, all integers. The two tests in step 1 are
exactly `ord(TB)>=e+min(e,f)` and `ord(TG)>=e+min(e,v)`.
These test the full sums; equality of orders never licenses deleting a term.
The local exponent of M is `max(0,e-f,e-v)`. In this same-r carrier Mb and
Mg are comparable because their exponents have the same ordering at every
root. The CRT compatibility is still retained explicitly.

More precisely, the map
`C[s]/(a) -> (C[s]/(a^2))^2`,
`y -> (tau*a*b*y, rho*a*g*y)`, has kernel `(M)/(a)` and rank

```
deg(M)=sum_roots max(0,e-f,e-v)
      =deg(r)*max(0,h-k,h-L-2/d).                 (4)
```

Thus at fixed d,h,k and deg(r), its rank is independent of A1, G1, and all
first-row resonance constants. A1=0 gives TB=TG=0 and T=0, with the same
kernel. For a constant profile a,b,g are units and M=1. These include the
potentially exceptional strata rather than inverting a chosen minor.

## Membership at infinity is an exact affine remainder

Assume the top two literal H rows of P,Q,W. Substitute (3), on the same
arrays, into

```
KP=s^4*A2-(p-1)*s^2*A1+binom(p,2)*a, deg(KP)<=3p-2,
KQ=s^4*B2-(q-1)*s^2*B1+binom(q,2)*b, deg(KQ)<=3q-2,
KW=s^4*G2-(w-1)*s^2*G1+binom(w,2)*g, deg(KW)<=3w-2.
```

These are exactly H_(p-2), H_(q-2), H_(w-2), not separate informal degree
caps. The W row is necessary for the actual W=Q^h-lambda*P^k; imposing it
at this layer does not assert that high power equality. The first two P rows
give deg(a)<=3p and deg(A1)<=3p-2, so the next one forces
deg(A2)<=3p-4. Choose deg(T)<deg(M) (T=0 if M=1). It suffices and is
necessary to take deg(V)<=3p-4-deg(M), with V=0 when this is negative;
if deg(T)>3p-4 there is no solution. Testing the displayed three degree
inequalities is therefore an exact finite affine linear system in V's
coefficients. Its consistency is `rank(matrix)=rank(augmented matrix)`,
with every rank stratum retained. C is invisible to these rows because
`deg(s^4*r^L)<=3dL+4=3w-2`. No root regularity argument replaces infinity.

## Controls, first gap, and next action

The exact oracle checks the raw universal identity; square e=0,2,3 with
arbitrary first resonance and the A1=0 case; the reviewed two-cubic bad jet
and polynomial survivor; its A2=0 membership failure; and quintic-simple
cancellation, including a mutation preserving R2 but breaking J2. The old
incorrect J2 weights fail the square control. The abstract proof above, not
these finite controls, supplies the uniform conclusion.

**First unresolved implication:** polynomial solutions (3), even after the
displayed membership rows, need not equal the same-array coefficient
`G2=[z^(D+2)](B^h-lambda*A^k)`. All intervening/later R/J rows, all lower
H rows, and both actual endpoints remain mandatory:
`B_q^h-lambda*A_p^k=G_w`,
`A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1)`, and in ordinary-t
coefficients `a_0'*b_1-a_1*b_0'=kappa`. This packet does not close them.

**Surviving conditional suffix:** once a full same-pair array meets those
equations, the reviewed reconstruction/selected-carrier conclusions apply
unchanged. No chart admission, integrality, W16 closure, or JC2 proof follows.

**Strongest next discriminator:** insert the actual shifted power coefficient
for G2 in (2), and eliminate the single scalar C while retaining (3), all
membership rows, and both endpoints. A nonzero obstruction in this saturated
full-array ideal would be new; another rootwise J2 residue or A1-rank search
cannot supply it. Transfer (1)-(4) to other W16 delta-one profiles before
running new profile solvers. The existing reviewed two-cubic and quintic
gates are required controls, not fresh exclusions.

Reproduce: `timeout 120 python3 verify.py` from this directory.
`freeze.json` records exact input/output hashes and the scoped patch digest.
