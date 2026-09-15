# R7-3: squarefree slope traces and the many-point sector

**AUTHOR PROOF, unreviewed**, for the numbered results at their stated
scope. The terminal complex bc != 0 exclusion is **OPEN**.

```
TERMINAL CLAIM: no complete corrected normalized GGV solution with
  bc!=0, every d>=3, both leading roots, m=0 and m!=0; in particular
  exclude the remaining squarefree / low-multiplicity many-point sector.
ESTABLISHED: [R] Lemmas 1-2; [D] Lemmas 1-2, Theorem 3; [B] Theorem 3,
  all at their reviewed scopes; [A] Theorem 4. None closes this sector.
FIRST GAP: a restriction from the full equation incompatible with the
  general complex squarefree factor. The natural slope trace below is
  identically the already imposed leading row, not a nonzero constant.
FALSIFIER: a full normalized E=0 solution with bc!=0. A control omitting
  a named equation falsifies only an inference that omitted it.
FORBIDDEN INFERENCES: nondegenerate trace means positive trace; trace
  zero implies element zero; differentiate a quotient equality; divide
  by f' at a simple point; fixed b exponent; finite d implies all d;
  discard a leading root or either m stratum; rational Groebner bases.
CHECK: check_r7_bc_squarefree.py; 55 s hard cap, independent original
  square and multiplication-matrix oracles, exact symbolic identities.
```

## 0. Inputs and notation

Branch `worker/r7-bc-squarefree-gpt-6-astra-pro-20260915`, base main
`97193c23f83783e4d8905b27a8456b67fd128b71`. Read through the connector:
AGENTS.md, packets/preamble.md, target, PLAN, the following notes and
reviews. Only this note and its checker are worker deliverables.
References are relative to `research/general-pq-carry-20260911/`:

[R] `r3-resj-uniform-astra-20260914.md`, sections 1-2; review
`controller-uniform/reviews/r3-resj-uniform-astra-b-opus.md`, items 1-3.
[D] `r5-artin-different-astra-20260914.md`, sections 1-3; review
`controller-uniform/reviews/r5-artin-different-astra-opus.md`, items 1-6.
[B] `r6-bc-nonzero-gpt-6-astra-pro-20260915.md`, sections 1-3; review
`controller-uniform/reviews/r6-bc-nonzero-astra-opus.md`, items 1-9.
[A] `r3-resj-uniform-gpt-6-astra-pro-A-20260914.md`, Theorem 4.

The round-7 T1 data prohibit a fixed-exponent certificate. No such
certificate is proposed. T2's variable-power file was not yet present
when fetched; no unreported data are inferred. T3's d=48 control
prohibits replacing the full residual by local data and polynomial A.
The present statements do not promote any modular or fixed-d decision.

Write m=mu3, b=mu2, c=[y^2]A. In the full target q is monic of degree
d>=3, deg A=2d, q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, bc!=0.
Set
```
L=3q^2-3mq+2by, M=4yA'-6A+L,
V=3q^4/8-3mq^3/4+3byq^2/2+mc y^2q+2bc y^3, E=V-AM,
F_d(a)=(6-8d)a^2-3a+3/8, a=lc(A),
epsilon=0 (m!=0), epsilon=1 (m=0), D=A/y^epsilon, N=2d-epsilon.
```
Both roots of F_d are retained, including the rational pair at d=3r^2.
For A|V, [R] gives the primitive algebra R=C[y]/(D)=C[t]/(p), p=a_*,
```
G=2m-4bt-(8mc/3)t^2-(16bc/3)t^3, f=tG, H=q(f)-G,
p|H, p|D(f), gcd(p,tG)=1.
```
This representation needs no high rows. The full equation adds
3G^2 H'=8A'(f)(4f A'(f)+L(f)) mod p.

## 1. The natural etale slope trace is exactly the leading row

**Lemma 1 (AUTHOR PROOF).** Assume the normalized jets, degrees, bc!=0,
A|V, and squarefree D. Do NOT assume E=0 or F_d(a)=0. In R define
```
h = (V'-A'(4yA'+L))/(y A'^2).
```
All denominators are units in R. Equivalently in C[t]/(p),
```
h = 3G^2 H'/(8f A'(f)^2) - 4 - L(f)/(f A'(f)).             (1)
```
Then the multiplication trace is
```
Tr_R(h)=F_d(a)/a^2.                                      (2)
```
In particular the natural trace demanded by the slope identity is ZERO
at BOTH allowed leading roots. It does not supply the proposed
contradiction. Neither f' nor (y/q)' is inverted in (1).

Proof. Let alpha run over the N distinct roots of D. Squarefreeness
and alpha!=0 give A'(alpha)!=0. In a split etale algebra multiplication
is diagonal in the evaluation basis, so trace is the sum of values.
The identity for V' under (y,q)=(f,G) is [R], Lemma 2 and proves (1).
Because V(alpha)=0, the residue of V/(y A^2) at alpha is
V'(alpha)/(alpha A'(alpha)^2). The residue of L/(y A) is
L(alpha)/(alpha A'(alpha)). Their coefficients of 1/y at infinity
are 3/(8a^2) and 3/a respectively. Their residues at the marked origin
are respectively (-6,0) if m!=0 and (0,2) if m=0: substitute the
normalized jets. In particular the origin is NOT counted among the
roots of D in the second case. The residue theorem therefore gives
```
Tr(h)=3/(8a^2)-r_V-3/a+r_L-4(2d-epsilon)
     =3/(8a^2)-3/a+6-8d=F_d(a)/a^2.
```
This proves (2) for all d, not by a scan. QED.

There are further automatic, low inverse moments. If F_d(a)=0 as well,
```
Tr_R(y^(-r) h)=0, 0<=r<=3-2epsilon.                      (3)
```
Indeed U=V/A-M is polynomial. The original square has E=0 mod y^4
under the jets, so U=y^(4-epsilon)S; the leading row gives deg U<=2d-1,
hence deg S<=N-5+2epsilon. Mod D, h=U/(y A')=
y^(3-2epsilon)S/D'. For the indicated r the numerator is polynomial
of degree <=N-2. For any such polynomial T, sum T(alpha)/D'(alpha)=0
by the partial fractions of T/D. This proves (3).

Nondegeneracy of the trace PAIRING is not injectivity of the scalar
trace. On C[y]/((y-1)(y-2)), the unit 2y-3 has values (-1,1), trace
zero, and square 1; the trace pairing is nondegenerate. Equations
(2)-(3) do not rule out some OTHER trace construction using more rows.

The checker also constructs auxiliary V=A(M+U), U=y^(4-epsilon), at
d=3, both leading roots and both m strata, with A=a y^6+y+y^2-m^2/4.
D is squarefree, the top and four low jets match the prescribed quartic
V, every trace in (3) vanishes, and h!=0. The auxiliary V has different
middle coefficients: it is explicitly NOT a normalized GGV solution.
This tests exactly the mistake of using only the trace/residue data.

## First gap

For complex squarefree D, prove that the complete normalized quartic
V=A(4yA'-6A+L) is impossible. Lemma 1 rules out only the proposed
nonzero value of the natural slope trace. It does not rule out D.

## Controls and checkpoint

First run: 45 PASS, 0 FAIL, 0.694 s. Predictions in the checker were
recorded before execution; none failed. The original square, origin
residues and trace matrices are computed independently of (2).
No f'-division deletes simple critical points; both m strata and both
leading roots are tested. No real/positive-definite hypothesis is used.
The chart-side completion, finite-row, (32,48), extreme-row and
Abhyankar controls are not mapped to the ODE here; no claim admits
an unverified image of them. No perfect-power or polynomial-descent
inference is made. The repository gate and independent referee review
remain with the controller; no status promotion is claimed.
