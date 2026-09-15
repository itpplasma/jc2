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

## First gap

The full bc!=0 zero locus has not been excluded. Lemma 1 is a guard on
the proposed Galois mechanism, not a proof of any new empty bc sector.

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
