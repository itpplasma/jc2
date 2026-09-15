# R7 continuation: one simple contact and two simple-A locations are impossible

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
New theorem: the entire h=1,s=2 sector is empty, in both m strata and at
both leading roots, with arbitrary complex locations and arbitrary initial
regular/simple-A q-multiplicities. No hypothesis bounds their number.
This is NOT the arbitrary mixed-sector theorem, B16, or unrestricted JC2.
Throughout c means [y^2]A, not the miner's variable c=m.

```text
TERMINAL: exclude every full normalized c=0,b!=0 scalar GGV solution.
ESTABLISHED: C2 pole classification, reviewed R6 degree cutoff, and the
  both-strata canonical infinity reconstruction on this worker branch.
CHECKPOINT: h=1,s=2 is empty, all d, both m strata, both leading roots.
FIRST GAP: higher contact mass or h=1,s>=3 is not excluded here.
FALSIFIER: an unparametrized admissible residue-one profile, lost coefficient
  degree in modular reduction, or a zero resultant represented as nonzero.
FORBIDDEN: modular ideal emptiness without a specialization theorem; omit
  zero u or repeated q-roots at S; assume root reality; use CRT as full E.
CHECK: check_r7_ggv_one_contact_two_simple.py; 177 PASS,0 FAIL, 3.331 s.
```

## 0. Provenance, nonduplication and evidence boundary

Main was read at 4a7add6104d021c2f2f3b0e903f66d15096b56c9. The designated
branch is worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.
Its infinity, odd-map, ramification and both critical-orbit budget notes
were read. The most recent comparison showed 13 commits ahead of main,
including the two dynamical continuations. Those results are not republished
as ours and are not assumptions of the proof below. The R7 inventory and
the relevant R8 mixed-infinity/full-residual continuations were inspected.

Relative repository sources:
[C2] r3-resj-uniform-astra-c2-20260914.md, section 1 (contact classification).
[R6] r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md, Theorem 3;
review controller-uniform/reviews/r6-mixed-moment-astra-opus.md.
[I] r7-ggv-infinity-rigidity-gpt-6-astra-pro-20260915.md, Theorem 1;
also r7-ggv-infinity-descent-gpt-6-astra-pro-20260915.md, Theorem 1.
[P3] r7-ggv-pole-mass-three-gpt-6-astra-pro-20260915.md in this delivery,
which restates the forced-positive-part argument directly from the square.

The inspected R8 minimal-pole-mass theorem treats m=0,h=1,s=2k-3.
Here h=1,s=2 forces k=2 at m=0; thus s=2 is the first excess-pole-mass
case, NOT that already excluded s=1 case. R8's h=2,s=0 boundary is a
different profile. The critical-orbit inequalities leave some of the
present labels count-admissible; no dynamical estimate is consumed below.

All new files have addition-only LOCAL Git checkpoints, not a claimed
remote push. GitHub exposes reads but no write action here; Git fails DNS.
No controller file, existing note/checker, main/max ref, repository-wide
gate, independent referee result or evidence promotion is changed.

## 1. The full hypothesis and finite cutoff

Let q,A in C[y], q monic of degree d>=3, deg A=2d, b!=0, and impose
q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, [y^2]A=0, and the FULL identity

 B0=mq/4-by/6,
 E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2=0.

As usual C=q^2-2mq+4by, R=1-2yT, 4AR=C, and
T=O(y^2) at zero, T=theta/y+O(y^-2) at infinity, theta^2=d/3.
The reduced denominator is P=H^2 S. Assume h=deg H=1,s=deg S=2.
H contains the unique contact with its full multiplicity, so this contact
has q-multiplicity exactly one. S records two distinct simple-A locations;
their multiplicities in q may exceed one. All other q-roots are retained.

The reviewed FULL-system bounds give

 m!=0: d<=6h+3s-1=11;
 m=0:  d<=5h+2s-k+1<=8, k=ord_0(q)>=2.

Since deg numerator(T)=3 and ord_0(T)=2k-2 at m=0, k=2 in that stratum.
Thus d=3,...,11 is an exhaustive finite list for this profile. This proved
cutoff, not an extrapolation from finite data, gives the all-degree scope.

## 2. Complete one-parameter description of the rational profile

Scale the unique nonzero contact to y=1, with the usual monicity weights.
This multiplicative change preserves the marked origin and theta. Write

 H=y-1, S=y^2+u y+v, N=theta y^2(y+w), T=N/(H^2 S).       (1)

Here v!=0, S(1)!=0, disc(S)!=0 and N(1)!=0 by the exact reduced profile.
No additional genericity is assumed; w=0 and u=0 are retained whenever
not excluded by the displayed conditions or by the full equation later.
Residue one at each S-root is equivalent, by squarefreeness, to

                       S | N-H^2 S'.                   (2)

The remainder coefficients in descending degree are

 r1=theta*u^2-theta*u*w-theta*v-u^2-2u+2v-2,
 r0=theta*u*v-theta*v*w-u*v-u-4v.

They satisfy

 v*r1-u*r0=u^2+2uv+(2-theta)v^2-2v.                     (3)

Since v!=0, put t=u/v. Equation (3) forces

 L=t^2+2t+2-theta, v=2/L, u=2t/L,
 nw=2t(theta-1)-(t+4)L, w=nw/(theta L).                 (4)

In particular L!=0 follows from vL=2, not from a generic assumption.
Conversely direct substitution in r1,r0 gives zero. All solutions of (2)
with v!=0 are therefore represented; no division by u or t occurred.
The rational function is exactly

 Pt=(y-1)^2(L y^2+2t y+2), Nt=y^2(theta L y+nw),
                         T=Nt/Pt.                      (5)

The physical noncollision conditions only remove parameter values from
(5). The contradiction below holds for every finite t, so it does not
need saturation or removal of boundary factors in a finite field.

## 3. Two forced conditions from the full connection

Set r=1-2theta. The canonical monic section from [I] is

 U'/U=3yT^2+R'/(2R), U=y^d sum_(n>=0) v_n y^-n.

Every full solution has

 q_T=sum_(n=0)^(d-1) v_n y^(d-n)-(theta/r)v_d.          (6)

For clarity the coefficient of y^d in the reconstruction fixes the constant:
if gamma=v_d then A-Ahat=-gamma*y^d/(2r)+lower, where Ahat=U^2/(4R).
Its L_T image has coefficient d*gamma/(2r) in degree d-1. The forcing
b(1+3yT)-(3/2)mqT has coefficient -(3/2)m theta there. Since d=3theta^2,
m=-(theta/r)gamma. The remaining positive coefficients follow exactly as
in [P3]. No division by m or a free q coefficient appears.

Two necessary conditions are now

                    v_(d-1)=0, q_T(1)=0.               (7)

The first is the marked derivative; the second is the actual contact root.
Neither is substituted for the full residual: both were derived FROM it.
We show that already these two necessary conditions are incompatible.

## 4. Polynomial recurrence with explicit uniform degree bounds

Let z=1/y and substitute z=Lx in tau(z)=T(1/z)/z. Then (5) gives

 tau(Lx)=(theta+nw*x)/p(x),
 p=1+(2t-2L)x+(L-4t+2)L*x^2+(2t-4)L^2*x^3+2L^3*x^4
  =(1-Lx)^2(1+2t*x+2L*x^2).                             (8)

Write rho=1-2tau(Lx). Computing with x*d/dx gives

 G=x*rho'/(2rho)+d-3tau(Lx)^2=sum_(j>=1) g_j x^j,
 W_0=1, n W_n=sum_(j=1)^n g_j W_(n-j), W_n=L^n v_n.    (9)

Every W_n is a polynomial in t over K_d=Q(theta), with denominators only
positive integers and powers of r. The constant coefficient of p is 1,
that of rho is r!=0, and G(0)=d-3theta^2=0.

**Degree lemma.** deg_t W_n<=3n. Indeed the coefficient of x^i in p has
t-degree at most 3i, and the numerator in (8) has this same weighted bound.
Formal inversion with constant unit, multiplication and x*d/dx preserve
that bound. Induction in (9) proves the assertion in characteristic zero.
It does not rely on seeing the degrees in a finite-field computation.

Clear the nonzero L denominators in (7):

 f_d(t)=W_(d-1),
 g_d(t)=sum_(n=0)^(d-1) W_n L^(d-n)-(theta/r)W_d.        (10)

Thus deg f_d<=3(d-1), deg g_d<=3d. No term in the sum in g_d has degree
above 3d-1; its final term has degree at most 3d. A full solution requires
f_d=g_d=0 at its finite complex parameter t.

## 5. Nonzero characteristic-zero resultant certificates

The companion JSON supplies the exact coefficient vectors modulo good
primes for (10), together with Sylvester determinant residues. The degrees
3(d-1) and 3d are ATTAINED in every entry. The table gives (theta residue,
resultant residue) for the two roots of 3theta^2=d modulo each prime.

 d | prime | first pair | second pair
 3 | 1009  | (1,370)    | (1008,725)
 4 | 1009  | (237,568)  | (772,722)
 5 | 1009  | (347,283)  | (662,438)
 6 | 1009  | (439,670)  | (570,732)
 7 | 1009  | (217,975)  | (792,861)
 8 | 1009  | (116,170)  | (893,667)
 9 | 1009  | (149,880)  | (860,744)
10 | 1009  | (26,769)   | (983,161)
11 | 1019  | (397,571)  | (622,158)

Here is the precise characteristic-zero inference, rather than a claim
that arbitrary modular ideal emptiness suffices. For each fixed d, all
entries in (9),(10) belong to the ring generated by theta and the inverses
of r,2,...,d over Z[1/3]. Every displayed prime is greater than d, differs
from 2,3, satisfies 3theta^2=d, and has r!=0. Therefore reduction defines
a ring homomorphism on EVERY coefficient and every recurrence operation.
By the degree lemma and degree attainment modulo p, the actual polynomial
degrees over K_d are exactly those used in the Sylvester matrix. Its
characteristic-zero determinant reduces to the displayed nonzero element.
Hence Res_t(f_d,g_d) is NONZERO over K_d.

For d=4,...,11, d/3 is not a rational square. Thus K_d is a quadratic
FIELD, and a nonzero resultant remains nonzero under both characteristic-
zero embeddings theta=+sqrt(d/3) and theta=-sqrt(d/3). At d=3, theta is
separately +1 or -1; the two rational specializations are both certified
in the table. Computing both finite-field roots at the other degrees is
redundant confirmation, not an identification of finite-field roots with
ordered real signs. Arbitrary complex t is excluded by the same nonzero
resultant. No real-root assumption is made.

The checker independently constructs every Sylvester matrix (largest
63 by 63), computes its determinant by explicit modular Gaussian
elimination, and compares it with a subresultant implementation and an
ordinary Euclidean gcd. It also derives tau by an independent factorwise
inverse and U by an independent H-horizontal equation plus formal square
root. All coefficient vectors are emitted as ordinary integers.

## 6. The sector theorem and its combined consequence

**Theorem.** There is no full corrected normalized scalar GGV solution
with c=0,b!=0,d>=3,h=1,s=2, in either m stratum and at either leading root.

Proof. The full-system degree bound reduces to d=3,...,11. Equations
(1)--(5) parametrize every allowed pole profile, and the full infinity
connection forces (7). The nonzero resultants of section 5 contradict (7)
for every one of those d. All regular noncontact locations and all repeated
q-roots at S were left unspecified throughout. QED.

Combined with [P3] and ell>=3, this proves the following compact output:

 h=1 ==> s>=3 on every remaining full c=0,b!=0 solution,
                         BOTH m strata.                (11)

In the m=0 stratum the R8 theorem additionally gives s>=2k-2, so together
s>=max(3,2k-2). No all-degree claim is drawn for h>=2. In particular this
does not settle the m!=0,h=2,s=0 remainder of ell=4.

## Verification, hostile controls and first gap

The initial probe predicted no admissible common parameter. Actual result:
f_d,g_d are coprime without removing ANY saturation factors, so possible
bad-prime migration of roots onto the forbidden boundary cannot enter.
All 177 assertions in the standalone final oracle passed; runtime 3.331 s.
The exact cutoff, residue parametrization, degree lemma, and specialization
argument above supply the proofs that finite arithmetic alone could not.

The original square is checked with independent jets. The degree-zero
arbitrary-b family and both homogeneous b=0 leading branches survive
outside the hypotheses. The checker also contains f=g=p*t+1: reduction
makes their gcd a unit but loses degree, illustrating why a raw modular
gcd is insufficient and why degree preservation is checked in every row.

Known large CRT profiles satisfy different pole labels and violate the
full-system degree bounds. The inherited canonical u_1 test still rejects
the specified 48/243 profiles; this note does not call local polynomiality
or a finite prefix the full residual. The other chart hostile controls
retain [P3]'s exact scope: no new perfect-power or chart-transfer inference.

**First gap:** exclude arbitrary h>=2 or h=1,s>=3 on the complete T-only
residual locus. The residue-one presentation then has more free profile
coefficients; no uniform nonzero resultant or bound on their number has
been proved here. The arbitrary mixed-sector theorem remains OPEN.
