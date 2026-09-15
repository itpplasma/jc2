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
The fixed-d decisions in [T] are never extrapolated. The one-point
corollary below explicitly consumes d=3..6 after a separate all-d bound.
A modular d=8 result is never promoted here to a characteristic-zero proof.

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


## 3. A new m != 0 multiplicity budget and uniform exclusions

**Theorem 3 (AUTHOR PROOF).** Assume m!=0, bc!=0, the normalized jets,
deg q=d>=3, deg A=2d, and only A|V, not the slope or the full high rows.
Let e_i be the multiplicities of all roots of A. Put v=m^2*c/b^2.
Then
```
sum_i max(e_i-3,0) <= d+3,             v!=24,
sum_i max(e_i-3,0) <= d+2,             v=24.                 (6)
```
Equivalently sum_i min(e_i,3)>=d-3 (respectively d-2).
Both leading roots are retained; (6) does not need either leading identity.

Proof. Choose sigma^2=c, rho=b/c and eta=b/sigma; all are nonzero.
Make the reversible scaling
```
y=rho*Y, q(y)=eta*Q(Y), A(y)=eta^2*Abar(Y), m=eta*M.
```
Then the new b,c equal 1, M^2=v, deg Q=d, deg Abar=2d, and Q has
nonzero leading coefficient h=rho^d/eta. Equation E scales by eta^4,
as does V; hence Abar divides W(Y,Q). The leading ratio
lc(Abar)/lc(Q)^2 is the old a, so scaling does not select a root.
This is a dilation only, not a translation of the marked origin.

At a root alpha of Abar, both alpha and Q(alpha) are nonzero:
Abar(0)=-M^2/4!=0, while W(alpha,0)=(16/3)*alpha^3!=0.
As in [R] Lemma 2 and [D] Lemma 1, in C[Y]/(Abar) the element
tau=Y/Q generates, with Q=G(tau), Y=f(tau). At a root of multiplicity
e>=2, reduce this inverse relation modulo the square of the maximal
ideal. It gives f'(tau(alpha))*tau'(alpha)=1. This uses the local
generator relation, NOT differentiation of an ambient quotient equality.

Consequently W_Z(alpha,Q(alpha))=G(tau(alpha))^2*f'(tau(alpha))!=0.
The formal implicit-function recursion supplies a unique branch Z with
that value. W(Y,Q)=(Q-Z)*unit locally; hence ord_alpha(Q-Z)>=e.
Lemma 2 now gives
```
ord_alpha L3[Q-M/2] = ord_alpha L3[Q-Z] >= max(e-3,0)
```
when e>=4. For e<=3 the required order is just zero and no derivative
is divided out. The coefficients Pj are polynomials even at zeros of
Delta or K. Multiply the factors at distinct alpha and use (5), whose
nonzero leading coefficients give exactly the degree ceilings in (6).
This proves (6) for all d and every coefficient stratum. QED.

In particular, if A has s distinct roots, then
```
d<=3s+3 (v!=24),          d<=3s+2 (v=24).                  (7)
```
Thus ONE-point support is impossible already for d>=7, independently
of the leading root, using only A|V; at v=24 it is impossible for d>=6.
Together with the existing full-system d=3..6 decisions [T], this
excludes one-point support for full m!=0 solutions at EVERY d>=3.
The last sentence consumes those fixed-degree inputs; it does not
claim to re-prove them or to exclude any other support pattern.

For m=0 keep the stronger, reviewed [D] Theorem 3 unchanged. With
D=A/y, k0=ord_0 q>=2 and its nonzero-root multiplicities e_i, it says
```
sum_i max(e_i-2,0)<=d+1-k0,
sum_i min(e_i,2)>=d+k0-2.                                 (8)
```
No division by m or extension of the third-order A-budget to A/y is made.
The checker re-derives the second-order branch identity and its two
indicial coefficients as a regression of this imported result.

### Exact finite consequence for TWO-point support (controller request)

For a full bc!=0 solution with D=A (m!=0) or A/y (m=0) having at most
two distinct roots, (8) gives d<=4 at m=0. The existing characteristic-
zero d=3,4 decisions therefore close this two-point m=0 subcase.
At m!=0, (7) gives d<=9, or d<=8 on v=24. The existing characteristic-
zero d=3..7 decisions leave only d=8,9 for this subcase. The round-6
packet reports d=8,m!=0 modular evidence only; it is NOT promoted here
to characteristic-zero emptiness. The new degree beyond that range is 9.

At d=9 necessarily m!=0, v!=24 and A has two roots of multiplicities
e,18-e with 3<=e<=9 after exchanging their names. These seven profiles
are the complete d=9 two-point list, not arbitrary hand-picked tuples.
They can be decided by the following EXACT systems; not run here:

For each e=3,...,9, work over Q in
```
q2,...,q8,m,a,alpha,beta,c,u,
q=y^9+sum_(i=2)^8 qi*y^i+m,
A=a*(y-alpha)^e*(y-beta)^(18-e).
```
Set b=1 (allowed by the existing weighted dilation). Generators:
```
A(0)+m^2/4, A'(0)-1, [y^2]A-c,
[y^k]E for EVERY k=0,...,36, with E exactly (1),
-66a^2-3a+3/8,
u*a*m*c*alpha*beta*(alpha-beta)*(m^2*c-24)-1.               (9)
```
Retain the FULL quadratic, not one selected root. Return replayable
characteristic-zero unit-ideal certificates, or a saturated solution.
This request decides only two-point support, not the whole bc!=0 sector.

### Checker checkpoint

`python3 research/general-pq-carry-20260911/check_r6_bc_nonzero.py`:
49 PASS, 0 FAIL, 2.985 seconds locally. The identities in M and d are
symbolic; the implicit jets and profile lists are independent regression
controls. No rational Groebner basis, heavy CAS, or repository gate ran.

## First gap

The full bc!=0 zero locus remains OPEN. For squarefree A (m!=0), (6)
has left side zero; for squarefree D (m=0), (8) also has left side zero.
Both budgets therefore leave the low-multiplicity, many-support-point
sector untouched. The missing step is an incompatible restriction from
the FULL E=0 at those points, or a uniform elimination of the complete
residual rows of [A]. A|V alone was enough for Theorem 3 and is not
silently upgraded to E=0. Systems (9) have not been decided here.

The elementary Mason count also stops short: for m!=0, q(f),G,H=q(f)-G
are pairwise coprime, and Mason yields
deg rad(H)>=4d-deg rad(q(f))-deg rad(G)+1.
A squarefree H is entirely compatible with this. This does not refute
the packet's stronger proposal combining Mason with the full slope;
no such incompatibility was proved here. The elementary inequality
follows directly from the nonzero Wronskian, divisible by each factor
to its multiplicity minus one, so no imported applicability is assumed.

Prediction failure: the initial operator ansatz deg Pj<=j+2 had zero
generic kernel. The corrected ansatz has deg Pj<=j+3, giving d+3,
NOT d+2, generically. The v=24 drop and both signs of M were retained.
No other mathematical prediction differed from the checker output.

## Controls

Both leading roots, m=0, and all coefficient-zero strata remain present.
The homogeneous b=c=0 control is checked from the original square.
The degree-zero family q=m, A=-m^2/4+by (c=0) is also retained.
There is no perfect-power inference or new chart map here. The completion
f+alpha*w, finite-row, (32,48), and extreme-row controls are not mapped to
the normalized ODE; their upstream obstructions are unchanged. Abhyankar's
C=x^2*y*(y+1)^3, D=x*y*(y+1) has J=C, Jacobian-zero compositions have J=0,
and P=x+y^n,Q=y+P^k has J=1, rather than the normalized bracket. These
three bracket identities are checked directly. Local contact controls
from the independently computed implicit jet have exact L3 orders
0,0,0,1,2,3 at contacts of order 1,2,3,4,5,6 respectively. Thus replacing
e-3 by e-2 in (6) is false for the local mechanism alone. These controls
are local approximants, NOT full normalized solutions. Parameter v=24,
the marked m=0 stratum and all low multiplicities stay in their stated
cases. No repository-wide gate
or independent referee is claimed; those belong to integration.
