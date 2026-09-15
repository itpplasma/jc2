# R6-2: quartic-branch rigidity in the bc != 0 sector

**AUTHOR PROOF, unreviewed**, for the numbered results below. The terminal
bc != 0 exclusion is **OPEN**. Hypotheses for that target: characteristic
zero, q monic of degree d >= 3, deg A = 2d, q(0)=m, q'(0)=0,
A(0)=-m^2/4, A'(0)=b, [y^2]A=c, bc != 0, and the complete corrected
normalized GGV equation (1) below. Both leading roots and both m strata
are retained. Weaker hypotheses of individual lemmas are stated explicitly.

```text
TERMINAL CLAIM: no such full polynomial solution, every d >= 3.
ESTABLISHED: [R] Lemmas 1-2 and [RV]; [D] Lemmas 1-2 and Theorem 3,
  with [DV]; [A] Theorems 2,4; [T] section 4.
FIRST GAP: produce a restriction incompatible with all full solutions,
  not just with a high-multiplicity or restricted-support stratum.
FALSIFIER: a full E=0 solution with bc!=0. A solution of fewer equations
  only falsifies a proposed shortcut, not the terminal claim.
FORBIDDEN INFERENCES: different length gives a contradiction; slope
  follows from the two divisibilities alone; a Galois automorphism fixes
  all other complex parameters; all leading roots are irrational;
  A|V implies E=0 without high rows; finite degrees imply all degrees.
CHECK: check_r6_bc_nonzero.py; direct square-equation oracles and exact
  symbolic identities. No Groebner computation.
```

## 0. Frozen inputs

Base: main e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8. Branch:
`worker/r6-bc-nonzero-gpt-6-astra-pro-20260915`.
AGENTS.md, packets/preamble.md, docs/target.md and PLAN.md were read.
Only this note and its checker are changed; the controller integrates.

References, relative to this directory:
- [R] r3-resj-uniform-astra-20260914.md, Lemmas 1-2.
- [RV] controller-uniform/reviews/r3-resj-uniform-astra-b-opus.md.
- [D] r5-artin-different-astra-20260914.md, sections 1-3.
- [DV] controller-uniform/reviews/r5-artin-different-astra-opus.md.
- [A] r3-resj-uniform-gpt-6-astra-pro-A-20260914.md, sections 2,5.
- [T] t9-route-b-sector-cas-20260914.md, section 4.
The fixed-d decisions in [T] are controls, not a uniform proof.

Write
```
L = 3q^2-3mq+2by, M_A = 4yA'-6A+L,
V = 3q^4/8-3mq^3/4+3byq^2/2+mc*y^2*q+2bc*y^3,
E = V-A*M_A.                                                (1)
```
For comparison with the original square use B=mq/4-by/6,
mu1=-mc/3 and mu0=bc/3 in [R] (1). The checker uses that square
independently, rather than assuming (1).

## 1. The two-root Galois guard

**Lemma 1 (AUTHOR PROOF).** The two roots of
```
F_d(a) = (6-8d)a^2-3a+3/8
```
are exchanged by a Q-automorphism precisely when d is NOT 3r^2 for an
integer r>=1. At d=3r^2 both roots are distinct rational numbers
1/(4(1-2r)) and 1/(4(1+2r)). In particular the claim in approach (c)
that the two roots are Galois conjugate for every d is false.

Proof. The discriminant is 12d. It is a rational square exactly when
3d is an integer square, which is equivalent to d=3r^2. Alternatively
theta=1/2-1/(8a) gives theta^2=d/3 and a=1/(4(1-2theta)).
No denominator vanishes for integer d>=3. An irreducible quadratic
has the asserted nontrivial automorphism; distinct rational numbers
are fixed separately by every Q-automorphism. QED.

When F_d is irreducible a conjugation can be extended to the field of
all coefficients (and to C), but acts on q,A,m,b,c as well. It does
NOT in general produce the other-root solution with the same specified
complex parameters. A conjugation-invariant quantity is not by itself
an inconsistent quantity.

A unit-ideal certificate using the FULL quadratic F_d as a generator
does decide both roots, including d=3r^2: evaluate the identity at each
root. Thus the correction does not invalidate such fixed-d certificates;
it invalidates an explanation of their coverage by universal conjugacy.

Control: q=y^d, A=a*y^(2d), m=b=c=0 solves E=0 at BOTH roots for every d.
It is outside bc!=0 and is not a counterexample. It prevents an argument
that the leading identity plus conjugacy alone is contradictory.


## 2. A uniform third-order quartic-branch operator

**Lemma 2 (AUTHOR PROOF).** No full-solution hypothesis is needed here.
For any complex M, set v=M^2 and
```
G(t)=2M-4t-(8M/3)t^2-(16/3)t^3, f(t)=tG(t).
```
Every regular branch Z(Y) of
```
W(Y,Z)=Z^4-2M Z^3+4Y Z^2+(8M/3)Y^2 Z+(16/3)Y^3=0          (2)
```
with YZ!=0 satisfies L3[Z-M/2]=0, where
L3=P3*d_Y^3+P2*d_Y^2+P1*d_Y+P0. Here are complete coefficients:
```
Delta = 256Y^3+(-9v^2+336v-384)Y^2
        +(-24v^2+660v+144)Y+4v(v^2-33v-9),
K = 4(v-24)Y^3+(288v+2808)Y^2
    +(-18v^3+639v^2-1863v-1620)Y
    +4v^4-240v^3+3456v^2+3348v+648,
P3=Delta*K, P2=(3/2)*Delta'*K-Delta*K',
P0 = 16(v^2-33v-9)(5v^3-249v^2+2574v+1728)
     +8(2v^4-417v^3+13491v^2-57294v+17496)Y
     +16(2v^3-141v^2+3933v+2916)Y^2-96(v-24)Y^3,
P1 = -4(v^2-33v-9)(5v^4-279v^3+3690v^2+378v-1296)
     -6(14v^5-1375v^4+42231v^3-388458v^2-318114v-69336)Y
     -12(2v^4-189v^3+5349v^2-25236v+27864)Y^2
     -8(4v^3-297v^2+6426v-19008)Y^3+192(v-24)Y^4.             (3)
```
Primes in (3) mean Y derivatives. No coefficient, Delta or K is
inverted, so every exceptional value of M is retained.

Proof. Equation (2) is parametrized by (Y,Z)=(f(t),G(t)); conversely
on YZ!=0 its inverse is t=Y/Z. Indeed substituting t=Y/Z in (2)
gives Z=G(t), then Y=f(t). Put U=G-M/2 and F=f'. The chain-rule
numerators of F^5*d_Y^j U for j=0,1,2,3 are, respectively,
```
B0=U F^5, B1=U' F^4, B2=(U''F-U'F')F^2,
B3=U'''F^2-U'F''F-3U''FF'+3U'(F')^2.
```
Primes here mean t derivatives. Substitution of the displayed
polynomials gives the finite identity in Q[M,t]
```
sum_(j=0)^3 Pj(f(t))*Bj(t)=0.                              (4)
```
This supplies a polynomial certificate of (3): multiplication and
coefficient comparison prove (4), without any degree scan in d.
Divide by F^5 only in the rational function field, then restrict to
a regular branch. Since f has nonzero quartic leading coefficient,
F is never the zero polynomial. QED.

For clarity about nondegeneracy, if Q has degree d>=3 and leading
coefficient h!=0, direct leading-coefficient comparison in (3) gives
```
deg L3[Q-M/2]=d+3,                       v!=24,
lc L3[Q-M/2]=32h(v-24)(2d-1)(4d-3)(4d-1);
deg L3[Q-M/2]=d+2,                       v=24,
lc L3[Q-M/2]=77760h(2d-1)(4d-3)(4d+3).                    (5)
```
Thus the operator output on such a polynomial never vanishes,
including v=24. At v=24 the respective coefficient degrees drop
from (3,4,5,6) to (2,3,4,5); dividing by v-24 would lose this case.

Independent checker oracles: rational chain differentiation from f,G;
a formal branch computed instead from the implicit polynomial W at
M=1, (Y,Z)=(-10,-10); and the leading coefficients in symbolic d.
The exploratory ansatz deg Pj<=j+2 FAILED (no nonzero generic kernel).
The first successful ansatz was deg Pj<=j+3. This failure is recorded,
rather than silently using the stronger, incorrect generic degree bound.

## First gap

The full bc!=0 zero locus has not been excluded. Lemma 2 supplies an operator,
not yet a contradiction for arbitrary polynomial Q. In particular its
application must not assume that simple contact makes L3[Q-M/2] vanish.

## Controls

Both leading roots, m=0, and all coefficient-zero strata remain present.
The homogeneous b=c=0 control is checked from the original square.
The degree-zero family q=m, A=-m^2/4+by (c=0) is also retained.
There is no perfect-power inference or new chart map here. The completion
f+alpha*w, finite-row, (32,48), and extreme-row controls are not mapped to
the normalized ODE; their upstream obstructions are unchanged. Abhyankar's
C=x^2*y*(y+1)^3, D=x*y*(y+1) has J=C, Jacobian-zero compositions have J=0,
and P=x+y^n,Q=y+P^k has J=1, rather than the normalized bracket. These
three bracket identities are checked directly. No repository-wide gate
or independent referee is claimed; those belong to integration.
