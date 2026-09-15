# Corrected GGV/B16 mathematical contract

15 September 2026. Worker: GPT-6 Astra Pro. Base main:
`62278980268ee769e6295d32f57037064457132f`.
Branch: `worker/r7-b16-corrected-system-contract-gpt-6-astra-pro-20260915`.
**AUTHOR PROOF** of the new algebraic repairs; independent review pending.
The uniform rigidity theorem and B16 remain **OPEN**. This mathematical
interface does not replace the sole dashboard PLAN.md.

## Deliverables and working packet

The canonical interface is `docs/b16-corrected-system-contract.yaml`:
154 source-linked records covering the scalar, chart and module namespaces,
initial conditions, equations, normalization rules and 18 dependency arrows.
The complete readable dependency audit, review and branch ledger is
`docs/b16-corrected-system-audit.md`. The present document proves the core
identities and explains the two uniform repairs.

TERMINAL CLAIM: a faithful contract for the corrected normalized GGV system,
the family residue locus, reconstruction, contacts and residual ideal.
ESTABLISHED: reviewed inputs [D,O,B,C2,M] at the pinned base, supplemented
by the new proofs below and the s1/s3 companions at AUTHOR PROOF scope.
FIRST GAP: arbitrary-support b-rigidity for every d>=3 and both roots.
FALSIFIER: an identity failing direct expansion, an omitted zero stratum,
or a full solution with b!=0 in a family asserted impossible here.
FORBIDDEN: swapping the two meanings of c; replacing b=0 by mu0=0;
A divides V without the high rows; independently assembled R substituted
for reconstructed R; translation of the marked origin; loss of a residual
row or leading root; finite tests or unreviewed proofs promoted to closure.
CHECK: the four standalone `check_r7_b16_*` scripts listed in section 7.
Observed final local replay: 115 PASS, 0 FAIL. No repository-wide gate,
independent referee report, or proof-assistant certification is claimed.

## 1. Namespaces are part of the mathematics

Put

    m = mu3 = q(0),  b = mu2 = A'(0),  eta = [y^2]A = A''(0)/2.

Route B [B,C2] writes **c=eta**, whereas the miner [M] and its R6
continuation write **c=m**. These variables have different weights:
wt(eta)=2d-2 and wt(m)=d. Consequently Route B's c=0 means eta=0,
whereas the miner's I_d+(b,c) slice means b=m=0. The monomial-slice
theorem must NOT be applied to b=eta=0: the full cubic family
q=y^3+m, A=-q^2/4 has b=eta=0 with arbitrary m.

Use M_ch=2j+1,N_ch=3j+1 for the chart exponents, xi for the leading-root
parameter called x in [D,M], and c_src for the unrelated birational-source
coefficient. The module's coefficient gamma_d is the miner's eta_d, not
the scalar jet eta. All aliases and exact consumers are in the YAML.

## 2. Canonical normalized solution locus

Over C, for an integer d>=3, take q,A in C[y], with q monic of degree d,
and scalars mu0,mu1,m,b. Require all five initial conditions:

    q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, m*A''(0)=-6*mu1.

Define B0=m*q/4-b*y/6, and

    E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+b*y*q^2-3mu1*y^2*q+6mu0*y^3.

A solution means **every coefficient of E is zero**. This is the corrected
system, not the literal printed Theorem 2 with its erroneous third initial
condition. With eta=[y^2]A, the corrected condition gives mu1=-m*eta/3,
without dividing by m. Direct low-jet extraction gives

    [y^2]E=-m(m*eta+3mu1),  [y^3]E=6mu0-2b*eta,

so mu0=b*eta/3. The y^2 row alone cannot replace the corrected condition
when m=0. The target C_d is: **every such solution has b=0**. This implies
mu0=0, not conversely by algebra alone. When b!=0, the complete split is
eta=0 versus b*eta!=0, each with both m=0 and m!=0 retained.

Highest-degree comparison gives deg A=2d: a degree r>2d would leave
(6-4r)A_r^2 uncancelled, while r<2d leaves 3q^4/8 uncancelled.
Thus a=[y^(2d)]A satisfies

    f_d(a)=(6-8d)a^2-3a+3/8=0.

Both nonzero roots are retained. The top equation is a consequence of the
full system, not a replacement for it. Setting theta=1/2-1/(8a) gives
theta^2=d/3; both signs are real although the other coefficients need not be.

## 3. Polynomial reconstruction and its kernel constants

Solve

    2(p2-y*p2')=m+q-3yq',
    p1=(A+q*p2-3q^2/4)/y,
    3y*q0'=b-2p2*q'-p1+q*p2'+2y*p1',
    2y*p0'=2p2*q0'+p1*q'-q*p1'-mu1.

The coefficient of y in p2 is free, p2(0)=m, and for i>=2 its coefficient
is (3i-1)[y^i]q/(2(i-1)). The missing i=1 equation is q'(0)=0.
The p1 numerator vanishes at zero by A(0); the q0' numerator by A'(0)=b.
The final numerator at zero is exactly -m*A''(0)/6-mu1: every q''(0)
term cancels. Thus the corrected initial condition is precisely the
polynomiality condition at this step. Both integration constants remain.
There is no division by m,b,eta or an unknown free coefficient. Divisions
by y have proved vanishing numerators; the other divisions use characteristic zero.

For P=X^3*y+X^2*p2+X*p1+p0 and Q=X^2*y+X*q+q0, direct differentiation
gives the X^4,X^3,X^2,X bracket rows y,m,b,mu1 and

    E=-6y^3(p1*q0'-q*p0'-mu0).

Hence E=0 is equivalent to the last bracket row, not to a Keller bracket:
the reconstructed bracket is X^4*y+mX^3+bX^2+mu1X+mu0. Combining the
printed initial condition with the corrected one would add m*q''(0)=0;
that extra restriction is not part of this contract.

## 4. The full-scope contact identity

Put

    L=3q^2-3mq+2by, M=4yA'-6A+L,
    V=3q^4/8-3mq^3/4+3byq^2/2+m*eta*y^2*q+2b*eta*y^3,
    C=q^2-2mq+4by.

After mu1=-m*eta/3 and mu0=b*eta/3, expansion of the original square
gives E=V-AM. Elimination from section 3 gives

    q0'=(-12A+8yA'+3q^2+6yqq'-6mq+4by)/(12y^2).

Define the RECONSTRUCTED rational functions T_rec=q'/q-2y*q0'/q^2
and R_rec=1-2y*T_rec. Substitution cancels q' and proves, without E=0,

    R_rec=2M/(3q^2),
    E=eta*y^2*(mq+2by)-(3/8)*q^2*(4A*R_rec-C).             (*)

Indeed V=(3/8)q^2*C+eta*y^2*(mq+2by), so the second identity follows
from the first and E=V-AM. Multiplication by q^2 clears denominators.
Since q is monic, it is not the zero polynomial. No root is assumed simple,
and no m,b,eta division occurs.

On eta=0, **with reconstructed R_rec**, 4A*R_rec=C is equivalent to E=0.
Outside eta=0 the additional term in (*) must remain. For a T=N/P assembled
independently from principal parts, polynomial A=C/(4(1-2yT)) is not enough:
one must additionally impose

    1-2y*N/P = R_rec = 2M/(3q^2).

This is the missing compatibility equation, equivalently Z=0 in the
reviewed mixed-profile presentation. The audit gives the full compressed
identity and a reviewed explicit CRT counterexample to omitting it.

A|V is equivalent to E=0 on the high-row locus where deg E<deg A:
there M is the unique Euclidean quotient. Without that inequality,
q=y^3,A=y^6,m=b=eta=mu1=mu0=0 has A|V but E!=0. Every use of divisibility
must keep multiplicities, not merely values at distinct roots.

## 5. Edge and symmetry controls

The full degree-zero family is q=m, A=-m^2/4+b*y, mu1=mu0=0, with
arbitrary b. If deg A=r>=2, the unique highest coefficient of E would be
(6-4r)A_r^2!=0; this proves completeness. The monic witness q=1,
A=y-1/4,b=1 refutes degree-free b-rigidity, not C_d for d>=3. Degree one
is incompatible with monicity and q'(0)=0. At d=2 the audit proves b=0
at both roots from the y^7 and y^5 rows, with scalar-unit resultants 150,60.

For a leading coefficient h!=0 the legitimate monicity change is

    (A,q,mu0,mu1,b,m)->(A/h^2,q/h,mu0/h^4,mu1/h^3,b/h^2,m/h);

E scales by h^-4. This is not a translation of the marked origin.
The full homogeneous solution q=y^3,A=-y^6/4 becomes q=(y+1)^3 under
translation, with q'(0)=3. A local parameter y=alpha+t is allowed only
with alpha+t retained everywhere in the equation. Both d=3 leading roots
-1/4 and 1/12 solve the homogeneous system; their being two roots does
not establish a coordinate symmetry. At split rational roots, both factors
must be checked separately rather than invoking nonexistent conjugacy.

The audit also gives exact counterexamples to three further implications:
finite over K[b,m] does not force b nilpotent; growing socle weight does
not force growing nilpotence exponent of a specific b; modular nonmembership
alone does not establish characteristic-zero nonmembership. None of these
controls is represented as a counterexample to the full target C_d.

## 6. Two previously unsupported uniform arguments repaired

The companions are under `research/general-pq-carry-20260911/`:
`r7-b16-contract-s3-repair-20260915.md` and
`r7-b16-contract-s1-repair-20260915.md`.

At m=eta=0,b!=0 they together exclude every cyclic three-term profile

    q=y^k(y^(2r)+p*y^r+h),  k>=2,r>=1,p,h in C,

including p=0,h=0 and repeated quadratic roots before any division. The
support grading forces the positive odd index s=(2k-1)/r, and the cyclic
pole budget leaves only s=1 or s=3. The s3 proof derives the two-orbit
residue resultant

    49w^2-22w+9=49(w-11/49)^2+320/49>0, w=theta/r real.

The s1 proof derives three necessary polynomials from the original square,
computes their two resultants of degrees 105 and 101, and proves that their
exact gcd has only scalar-unit factors on |theta|>1. The standalone checker
emits every expanded coefficient and the canonical certificate digest
`336f448a778a931c7cde9f4b5a4921b8b48faf5c7970fac9010bf5dea0e73fac`.
It is a symbolic all-parameter decision, not a finite-degree extrapolation.
For r>=3 the reviewed support theorem also handles an arbitrary added
constant m by first forcing m=eta=0 under b!=0.

These are new AUTHOR PROOFS awaiting independent review. They replace the
missing s1/s3 eliminations identified in the Route A continuation review.
The full arbitrary-support theorem is not proved by this subfamily result.
The earlier s3 checkpoint's statement that s1 was still open is superseded
by the s1 companion and this final index.

## 7. Verification and remaining theorem

From the repository root:

```sh
python research/general-pq-carry-20260911/check_r7_b16_corrected_contract.py
python research/general-pq-carry-20260911/check_r7_b16_s3_repair.py
python research/general-pq-carry-20260911/check_r7_b16_s1_repair.py --emit /tmp/b16-s1-certificate.json
python research/general-pq-carry-20260911/check_r7_b16_contract_guard.py
```

The checks give 29,15,22,49 PASS respectively, with no failures in the
final replay. The guard validates all 154 parsed records and rejects 21
deliberate scope mutations. It also checks low-degree rows, scalar norms,
split-root cases and module identities. The original-square checker
independently differentiates the reconstructed P,Q and retains all kernel
constants. These are exact checks, not an independent referee or Lean proof.
A coordinated edit of YAML and guard is possible; the seal prevents silent
accidental drift, not all deliberate alteration. Imported source/corner
proofs remain at their reviewed scopes and were not all re-proved here.

**First gap:** for every d>=3, prove b in radical(I_d), at both roots,
with arbitrary support. The exact residual window, localized-equivalence
consumer and zero strata are now fixed in the contract. Neither finite
colength data nor the new three-term theorem closes this remaining arrow.
Uniform (Res_j), C_d and B16 remain OPEN; B16 alone is not unrestricted JC2.

## Sources and controls

Repository references below are relative to
`research/general-pq-carry-20260911/` at the pinned base:
[D] `h2ii-family-resj-astra-20260914.md`, sections 1-4, and its review
`controller-uniform/reviews/h2ii-resj-astra-opusreview.md`.
[O] `ggv-b16-ode-opus-20260914.md`, sections 0-3, and
`controller-uniform/reviews/ggv-ode-opus.md`.
[B] `r3-resj-uniform-astra-20260914.md`, sections 1-3.
[C2] `r3-resj-uniform-astra-c2-20260914.md`, section 1, and
`controller-uniform/reviews/r3-resj-uniform-astra-b-c2-opus.md`.
[M] `r5-resj-miner-astra-20260914.md`, sections 1-3, and
`controller-uniform/reviews/r6-resj-miner-astra-opus.md`.
The YAML adds precise references for every chart, module and literature
consumer. The audit records recent downgrades and all inspected R6/R7 tips.

Completion, finite-row, (32,48), extreme-row and Keller-automorphism controls
concern upstream chart admission; no new universal admission implication
is asserted here. The Abhyankar bracket is replayed directly. Counterexamples
to relaxed identities and low-degree extensions are explicitly distinguished
from full degree-d>=3 solutions. No main or max file was written by this worker.
