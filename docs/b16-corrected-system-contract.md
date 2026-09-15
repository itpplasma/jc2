# Corrected GGV/B16 mathematical contract

15 September 2026. Worker: GPT-6 Astra Pro. Base main:
`62278980268ee769e6295d32f57037064457132f`.
**AUTHOR PROOF** of the new algebraic repairs below; independent review pending.
The uniform rigidity theorem and B16 remain **OPEN**. This is a mathematical
interface specification, not a replacement for the sole dashboard PLAN.md.

## Working packet

TERMINAL CLAIM: a faithful, branch-complete contract for every arrow used to
pass between corrected normalized GGV solutions, the family residue locus,
reconstruction, contact conditions and the residual ideal. This is NOT a
claim that the uniform residue theorem has been proved.
ESTABLISHED: the reviewed dictionary [D], corrected ODE [O], Route B [B],
contact note [C2], and miner [M], all at the pinned base above.
FIRST GAP: uniform b-rigidity; local or reconstructed necessary conditions
must not silently replace the full polynomial identity.
FALSIFIER: an identity failing direct expansion, a omitted zero stratum, or
a complete normalized polynomial solution in degree d>=3 with b!=0.
FORBIDDEN INFERENCES: mu0=0 implies b=0; either meaning of c substituted for
the other; A divides V without the high rows; an independently assembled R
used as the reconstructed R; a root translation treated as a symmetry;
fixed computations promoted to all d; an unreviewed claim promoted here.
CHECK: `research/general-pq-carry-20260911/check_r7_b16_corrected_contract.py`.
Predictions were fixed before the tests: low jets, reconstruction residues,
full defect identity, and the explicit controls below. Initial run: 29 PASS,
0 FAIL, 0.635 seconds. No repository-wide gate or independent review claimed.

## 1. Namespaces are part of the mathematics

Throughout this contract put

    m = mu3 = q(0),  b = mu2 = A'(0),  eta = [y^2]A = A''(0)/2.

The Route B notes [B,C2] write **c=eta**, whereas the miner [M] and its
R6 continuation write **c=m**. These are different variables with different
weights: wt(eta)=2d-2 and wt(m)=d. Consequently Route B's c=0 stratum is
eta=0, whereas the miner's I_d+(b,c) slice is b=m=0. In particular the
miner's monomial-slice theorem must NOT be applied to b=eta=0: the explicit
family q=y^3+m, A=-q^2/4 has b=eta=0 and arbitrary m.
Use M_ch=2j+1,N_ch=3j+1 for chart exponents; neither is the scalar m.
Use xi for the leading-root parameter called x in [D,M], and c_src for the
unrelated coefficient of the birational source chart.

## 2. Canonical normalized solution locus

Over C, for an integer d>=3, take q,A in C[y], q monic of degree d,
and mu0,mu1,m,b in C. Require all five conditions

    q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, m*A''(0)=-6*mu1.

Define B0=m*q/4-b*y/6 (B0 is NOT the chart polynomial B), and

    E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+b*y*q^2-3mu1*y^2*q+6mu0*y^3.

A solution means **every coefficient of E is zero**. This is not the
literal printed Theorem 2 solution set with its erroneous third condition.
With eta=[y^2]A the corrected condition is mu1=-m*eta/3, without division
by m. Direct low-jet extraction gives [y^2]E=-m(m*eta+3mu1) and
[y^3]E=6mu0-2b*eta, so mu0=b*eta/3 on every solution. The y^2 equation
alone must not replace the corrected condition when m=0.

The rigidity statement C_d is: every such solution has b=0, at both leading
roots. It implies mu0=0, not conversely by algebra alone. Neither eta=0 nor
m=0 is removed. When b!=0, the exhaustive Route B split is eta=0 versus
b*eta!=0, each further split by m=0 versus m!=0.

For d>=3, comparison of the highest powers of y gives deg A=2d. A degree
r>2d would leave (6-4r)A_r^2 uncancelled; r<2d leaves 3q^4/8 uncancelled.
Writing a=[y^(2d)]A gives

    (6-8d)a^2-3a+3/8=0.

Both roots are nonzero and must be retained. The equation is an implication
from the full system, not a replacement for it.

## 3. Polynomial reconstruction, with its kernel constants

Given the five initial conditions, solve

    2(p2-y*p2')=m+q-3yq',
    p1=(A+q*p2-3q^2/4)/y,
    3y*q0'=b-2p2*q'-p1+q*p2'+2y*p1',
    2y*p0'=2p2*q0'+p1*q'-q*p1'-mu1.

The coefficient of y in p2 is free; p2(0)=m, and for i>=2 its coefficient
is (3i-1)q_i/(2(i-1)). The missing i=1 equation is exactly q'(0)=0.
The p1 numerator vanishes at zero by A(0); the q0' numerator by A'(0)=b.
The final numerator at zero equals -m*A''(0)/6-mu1. Thus the CORRECTED
condition, with no q''(0) term, is exactly polynomiality at this step.
Integration of q0',p0' retains two independent constants. No division by
m,b,eta or a free coefficient is made. Divisions by y have polynomial
numerators vanishing at zero; divisions by integers use characteristic zero.

For P=X^3*y+X^2*p2+X*p1+p0 and Q=X^2*y+X*q+q0, direct differentiation
then gives the X^4,X^3,X^2,X rows y,m,b,mu1, and the exact remaining defect

    E=-6y^3(p1*q0'-q*p0'-mu0).

Therefore E=0 is equivalent to the last bracket row, not to a Keller
Jacobian: this reconstructed bracket is X^4*y+mX^3+bX^2+mu1X+mu0.
The printed condition would additionally impose m*q''(0)=0 when combined
with the corrected one; no such condition was used in the reconstruction.

## 4. A repaired, full-scope contact identity

Put

    L=3q^2-3mq+2by, M=4yA'-6A+L,
    V=3q^4/8-3mq^3/4+3byq^2/2+m*eta*y^2*q+2b*eta*y^3,
    C=q^2-2mq+4by.

Expansion of the original square, after mu1=-m*eta/3 and mu0=b*eta/3,
gives E=V-AM. Elimination from the reconstruction in section 3 gives

    q0'=(-12A+8yA'+3q^2+6yqq'-6mq+4by)/(12y^2).

Define the rational functions T=q'/q-2y*q0'/q^2 and R=1-2yT. Substitution
cancels the q' terms and proves, WITHOUT assuming E=0,

    R=2M/(3q^2),
    E=eta*y^2*(mq+2by)-(3/8)*q^2*(4AR-C).                 (*)

Indeed V=(3/8)q^2*C+eta*y^2*(mq+2by), so the second formula follows
from the first and E=V-AM. These are identities in C(y); multiplying by
q^2 clears every denominator. Since q is monic, q is not the zero
polynomial. No simple-root assumption, and no division by m,b,eta, occurs.

Consequences. On eta=0, **with T reconstructed as above**, 4AR=C is
equivalent to E=0. Outside eta=0 the omitted term in (*) must be restored.
For a T assembled independently from principal parts, A=C/(4R) is not a
sufficient test: one must additionally impose R=2M/(3q^2). This precisely
identifies the missing equation rather than declaring every rational
reconstruction insufficient. Also R is not identically zero in a full
eta=0 solution: 4AR=C and the monic leading term of C rule this out.

A|V is equivalent to E=0 only on a locus where deg E<deg A (for example,
the full high-row/initial-condition matching locus of [B], section 2).
There M is the unique Euclidean quotient. Without that degree inequality,
q=y^3,A=y^6,m=b=eta=mu1=mu0=0 gives A|V but E!=0. Multiplicities, not
merely values at distinct roots, are required in every use of A|V.

## 5. Edge and symmetry controls

The complete normalized degree-zero family is q=m and
A=-m^2/4+b*y, mu1=mu0=0, with arbitrary b. To prove completeness, if
r=deg A>=2 then (6-4r)A_r^2 is the unique highest coefficient of E;
thus deg A<=1, and the initial conditions and low jets give the displayed
family. It solves E identically. The monic witness q=1,A=y-1/4,b=1
refutes a degree-free b-rigidity assertion. A calculation restricted to
constant A misses this family, though its conclusion mu0=0 remains true.
Degree one is incompatible with monicity and q'(0)=0.

The legitimate monicity change for a leading coefficient h!=0 is
(A,q,mu0,mu1,b,m) -> (A/h^2,q/h,mu0/h^4,mu1/h^3,b/h^2,m/h);
E scales by h^-4. It is not a translation of the marked origin.
For example the full homogeneous solution q=y^3,A=-y^6/4 becomes
q=(y+1)^3 after translation, with q'(0)=3: the normalized locus is not
preserved. Translating a local root to a local parameter is allowed only
if the original marked y is replaced everywhere by alpha+t.
Both leading roots at d=3, a=-1/4 and a=1/12, solve the homogeneous
system; their being two roots does not prove a coordinate symmetry.

## Sources and review boundary

All repository references are relative to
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

## First gap

This checkpoint repairs identities and scopes. It does not establish
uniform C_d, or turn a necessary contact representation into a solution.
The full dependency and residual-presentation audit is being added to the
companion YAML on this worker branch; no completed audit is claimed yet.

## Controls

The checker differentiates the actual reconstructed P,Q independently of
the scalar formulas, retains the linear gauge and integration constants,
tests both degree-three roots, and reproduces the Abhyankar bracket.
Completion, finite-row, (32,48), extreme-row and Keller automorphism
controls concern upstream chart admission; no new admission implication is
asserted here. The constant-degree and A|V controls above are explicitly
outside the full degree-d>=3 solution locus and do not refute C_d.
