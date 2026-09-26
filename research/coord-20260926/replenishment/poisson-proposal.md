# Poisson pivots: exact endpoint mechanisms, not support enlargement

DISCOVER/FALSIFY; author proofs, independent review required. No shared state
changed. Consumer: POISSON_CANDIDATE_ADMISSION. Ring and decoder are the
project B2 ring and phi2. Every response/tool call stays below 300 lines/8k
 tokens. This packet uses only project-provided definitions and calculations.

## 1. Uniform nonresonant-top exclusion

Let F=sum_{i<=m}q^i f_i(w) be any finite element of B2, m>0,
L=f_m, deg L>=2. If gcd(m, all root multiplicities of L)=1, F has no finite
polynomial Poisson mate. All lower coefficients are arbitrary.

Proof: for G with highest weight n, the highest bracket row is
m L g_n'-n L' g_n=0 unless n=-m-1. Its nonzero polynomial solutions are
c L^{n/m}; the gcd hypothesis forces m|n, and polynomiality forces n>=0.
Subtract the corresponding c F^{n/m} (with the scalar adjusted to L),
strictly decreasing the highest weight. The n=0 case subtracts a constant.
At n=-m-1 the constant row is m L g'+(m+1)L'g=1. For nonzero polynomial g
its left side has degree deg L+deg g-1>=1, with nonzero leading coefficient
m deg g+(m+1)deg L. A smaller n cannot produce the constant row. Integer
 descent terminates. This proves the claim.

Exact exception: d=gcd(m, root multiplicities of L)>1 admits top weights
n in (m/d)Z. Powers of F remove only the residue class n=0 mod m. In
particular L=A^m admits every n. A constant or linear L also falls outside
this proof. These are actual hypotheses, not admitted examples.

## 2. Square resonance: a new pole test and complete sparse no-go

Consider F=H/q^2+q K+q^2 A^2, H=lambda*w^3*(w-1), A=w-v,
lambda!=0, deg K<=2. This is native: H/q^2=lambda*r*w^2.
The whole family has no finite polynomial mate. This result does not assume
shared centers of K,A,H'.

### 2a. Approximate-root pole test: A must divide K

Take the formal square root S=F^{1/2}=Aq(1+K/(A^2q)+H/(A^2q^4))^{1/2}
in C(w)((q^-1)). Its bracket with F is zero. Subtract polynomial powers
of F from a putative G to remove even highest weights. If only negative
weights remain, the exceptional n=-3 row is impossible by the same degree
calculation as above. Thus the surviving largest weight n is positive odd.
Successively cancel homogeneous top rows by c_i S^i through weight zero.
Their coefficients c_i are complex constants: the homogeneous equation
2A^2g'-i(2AA')g=0 gives g=c_i A^i. Hence the q^0 coefficient of G equals
that of sum_{i=0}^n c_i S^i, c_n!=0, with even i removable using F powers.

For odd i, a term contributing to q^0 has j K-factors and h H-factors,
j+4h=i, and contains A^{-i+6h}. If K(v)!=0, the h=0 term is the unique
pole of order i at w=v; its coefficient is
binom(i/2,i) K(v)^i !=0. The largest odd n therefore gives a pole of order
n that no smaller i can cancel. G has polynomial Laurent coefficients,
a contradiction. Thus K(v)=0. This argument is finite at every inspected
coefficient and uses no analytic convergence or mate-support cutoff.

### 2b. The remaining critical-point certificate

Write K=A B, B=aw+b. If v=0 or b=0, (q,w,r)=(0,0,0) is critical:
F|_{w=0,q=0}=0 and the q-linear coefficient K(0) vanishes.
Assume vb!=0.

For v=1, on w=1,q!=0 we have F_q=0 and
F_w=lambda/q^2+q(a+b). If a+b!=0 choose q^3=-lambda/(a+b).
The remaining v=1,a+b=0 case has a!=0 and is handled below.

Assume v!=0,1. Define
R=6w^2-(5+4v)w+3v,
C=A H'+2H=lambda*w^2 R.
The equations E=q^3 F_q=0, N=q^2 F_w=0 satisfy
A N-E=C+a q^3 A^2.
If a=0, choose a root of R. It is outside {0,1,v}, because
R(0)=3v, R(1)=1-v, R(v)=2v(v-1). At that root solve
2A^2 q^4+A b q^3-2H=0. Its leading and constant coefficients are nonzero,
so a nonzero complex root exists; E=0 then implies N=0.

If a!=0, put S0=2a A w(w-1)+B R and
Z(w)=a S0^3-8lambda A w^2 R^4.
It has degree 11 and Z(0)=a(3bv)^3!=0. At a root of R, S0 is nonzero,
so Z has no such root. If S0=0 at a root of Z, then A=0. At w=v,
Z(v)=a B(v)^3 R(v)^3. If B(v)=0, B=a A, and w=v is a SIMPLE root of Z,
because Z/A evaluated there is -8lambda*v^2 R(v)^4!=0. Thus degree 11
ensures a root w* outside {0,v} with R(w*)S0(w*)!=0.
Set q*=-S0(w*)/(2A(w*)R(w*)). Then Z=0 gives
q*^3=-lambda*w*^2 R(w*)/(a A(w*)^2), and substitution gives E=N=0.
This is an actual native critical point, q*!=0.

For v=1,a+b=0, the same Z factors as
(w-1)^5 [a^4(w-1)(8w-3)^3-648lambda*w^2(2w-1)^4].
The bracketed polynomial has degree six and is nonzero at 0,1,1/2.
Any root therefore gives the same valid q*, with all denominators nonzero.

Every torus critical point constructed has w*!=0, so it lifts through the
project decoder and also kills every plane polynomial mate of the decoded F.
The boundary-critical branch establishes native no-mate; no decoder lift of
the boundary origin is asserted.

## 3. Uniform one-positive-generator critical-point theorem

Let a,b>=1, H,A nonzero polynomials, H divisible by
T^ceil(a/2), and P a nonconstant one-variable polynomial. Then
F=q^-a H(w)+P(q^b A(w)) has a native critical point on q!=0.
This excludes arbitrarily many positive layers when they are powers of one
positive monomial; it is stronger than merely adding another two-layer test.

Write U=q^b A. Eliminate P' from F_q,F_w. Necessary w equation is
b A H'+a H A'=0. Let z_i be the distinct roots of HA, multiplicities h_i,k_i.
After removing the evident root factors, its residual polynomial is
Lambda=sum_i (b h_i+a k_i) product_{j!=i}(w-z_j).
Its degree is s-1>=1 (H has roots 0,1), its leading coefficient is positive,
and Lambda(z_i)!=0. Choose a root w* outside HA. The remaining equation is
b q^{a+b} A(w*) P'(q^b A(w*))=a H(w*).
The left side is a nonconstant polynomial in q with zero constant term.
Therefore a nonzero solution exists. Both partials vanish there.
Constants in P are harmless. No root multiplicity or mate-degree cutoff occurs.

## 4. Two concrete next tests (not admissions)

The three proofs above are falsifiers. Neither family below is claimed to
survive a full torus-critical test. Their point is a new exact mechanism.

A. Completed-square defect, with independent zero row:
F=lambda*r*w^2 + [q(w-v)+(aw+b)]^2 + C(w),
where lambda*b*v!=0, v!=1, C has degree<=3, and C is NOT constant.
At q=0,w=0, the q derivative is -2bv!=0. At q=0,w=1,
the r derivative is lambda!=0. Thus both whole boundary lines are regular.
Top square resonance survives lemma 1. The q^0 pole argument in lemma 2
has already been repaired by K=2(w-v)(aw+b); the independent zero row
changes the next discriminant. The one-positive-generator theorem does not
apply unless a=0 and C is constant (that exact excluded corner is omitted).
Critical equations: U=qA+B,
E=-2H+2q^3 A U,
N=H'+q^2[2U(q+a)+C'],
A N-E=A H'+2H+q^2 A(2a U+C').
These give the exact resultant/saturation target, with native boundary checked.
Strong falsifier: exhibit a uniform critical-point certificate or show the
coefficient rows force C into the excluded one-generator class. Search no mate
before determining this critical-free parameter locus exactly.

B. First fractional-root residue of order three:
F=lambda*r*w^2 + q^3 A^3 + q^2 A^2 B + q A C + E(w),
A=w-v, B=aw+b, deg C<=2, deg E<=3, lambda!=0, v*C(0)!=0.
Boundary derivative at w=0 is -v*C(0)!=0 and at w=1 is lambda in r.
Top d=3 leaves TWO nontrivial classes n=1,2 mod 3, unlike square resonance.
The divisibility pattern is deliberate: the formal cubic root has no forced
q^0 pole from its three positive rows. This is not a changed support bound;
it changes the ramification index and number of residue classes. Constant
B,C,E is the one-positive-generator corner and is excluded up front.
Exact bracket rows follow from f_-2=H,f_0=E,f_1=AC,f_2=A^2B,f_3=A^3:
sum_i [i f_i g'_(ell-i-1)-(ell-i-1) f_i' g_(ell-i-1)]=[ell=0].
Every g_j must obey T^max(0,ceil(-j/2))|g_j.
Falsifier: the two fractional classes jointly force the positive rows into
P(qA), or the saturated critical ideal is never empty on the stated stratum.

## 5. Seven-worker package A: completed-square defect admission

All jobs have consumer POISSON_CANDIDATE_ADMISSION and the exact family 4A.
They return evidence only. They must not each run the same bounded mate search.

1. `square-defect-critical-strata`: eliminate E,N with saturation by q;
   classify the parameter locus with NO torus critical point, retaining all
   resultant leading-coefficient and exceptional-root strata. Falsifier:
   every boundary-regular parameter has a torus critical point. Output exact
   certificate or a concrete surviving parameter, not numerical sampling.
2. `square-defect-root-residues`: compute the formal square root at q=infinity
   through the first inhomogeneous row and prove which principal parts at
   A=0 cannot cancel among odd powers. Falsifier: those conditions force
   C constant and a=0, or another explicitly excluded profile. Must permit
   arbitrary mate leading odd weight; no fixed degree cap.
3. `square-defect-bottom-coupling`: combine bottom H=lambda*w^3(w-1), the
   exact rational-time solution 2T, and native divisibility at BOTH w=0,1
   for the negative coefficient recursion. Falsifier: finite termination
   forces an impossible endpoint order. Preserve the independent C row.
4. `square-defect-fiber-differential`: on generic F=t calculate the exact
   time differential eta=dw/(q^2 F_q) in its function field. Determine a
   nonzero residue, or a nontrivial exactness obstruction, on a normalized
   generic fiber. Falsifier: eta cannot equal dG for any rational G. A
   residue-free result alone is explicitly not exactness or admission.
5. `square-defect-orbit-control`: test whether the independent C row can be
   absorbed by the recorded q-fixed shear/reflection into the balanced,
   two-layer, or one-positive-generator classes. Falsifier: exhibit the
   exact polynomial shear and check every Laurent row. No claim about
   all native automorphisms without a proof of completeness.
6. `square-defect-support-bound`: try to derive a uniform finite mate-support
   bound after subtracting F powers, using the odd residue class and native
   endpoints. Falsifier: give a precise surviving unbounded approximate-root
   chain showing that the proposed bound does not follow. A bounded search
   is authorized only after this bound or as a named counterexample test.
7. `square-resonance-independent-review`: reconstruct sections 1 and 2 from
   scratch; attack formal q^0 extraction, odd/even reduction, all v=0,1/a=0/
   b=0 corners, and the degree-11 bad-root count. Falsifier: first exact bad
   bridge or a missed parameter stratum. This review is a prerequisite for
   using the no-go as authoritative, not a second construction attempt.

## 6. Seven-worker package B: cubic-residue admission

All jobs have consumer POISSON_CANDIDATE_ADMISSION and exact family 4B.

1. `cubic-critical-elimination`: form q^3 F_q and q^2 F_w from the literal
   five-row F; use elimination/saturation to characterize critical-free
   parameters. Falsifier: prove the locus empty, including resultant
   degeneracies. Boundary conditions are already explicit and must stay.
2. `cubic-residue-module`: derive simultaneous normal forms for top mate
   weights n=1,2 mod 3 under subtraction of C[F]. Identify the finite-rank
   obstruction module at A=0. Falsifier: both residue classes collapse to
   zero, or a specific syzygy cancels the claimed obstruction. Do not test
   the two classes as unrelated candidate searches.
3. `cubic-bottom-source-coupling`: couple that residue module to exact
   negative Laurent divisibility by T^ceil(-j/2). Falsifier: every nonzero
   residue class violates one native endpoint or fails finite termination.
   This is the actual-source test absent from a formal infinity series.
4. `cubic-depressed-form`: complete the formal cube by U=qA+B/3; compute
   D2=C-B^2/3 and D3=E-BC/3+2B^3/27 exactly. Determine whether any mate
   forces these defects to constants or zero. Falsifier: derive the precise
   excluded polynomial-in-one-positive-generator normal form. A rational
   shift of q is not silently a native automorphism.
5. `cubic-fiber-infinity`: normalize the generic F=t curve at its infinity
   branches and compute residues of eta=dw/(q^2 F_q), retaining ramification
   index three. Falsifier: an unavoidable nonzero residue. This checks
   generic-fiber rational exactness beyond local A=0 coefficient poles.
6. `cubic-orbit-membership`: determine which parameters are recorded shear
   images of the reviewed excluded families or the section-3 class. Give
   exact forward/inverse maps and coefficient identities. Falsifier:
   complete reducibility of the displayed parameter family. Check decoder
   membership literally, rather than treating Laurent expressions as enough.
7. `cubic-semigroup-termination`: establish an all-degree recurrence or
   valuation-semigroup obstruction simultaneously at top weight +3 and
   bottom -2. Falsifier: construct an explicit formal chain satisfying all
   proposed endpoint constraints but not terminating, which identifies the
   missing polynomiality input. No finite prefix is promoted as a theorem.

## Checks and scope

A local SymPy identity check reconstructed A*N-E, the two critical equations
from q^3/q^4, degree 11 of Z, and the exceptional v=1 factorization. It also
checked an independent exact specialization v=2,a=0,b=lambda=1,w=2/3,
where the nonzero quartic's roots give critical points. These computations
check algebra; the root-avoidance and formal pole proofs remain mathematical
claims requiring fresh independent review.

The completed-square and cubic families are proposed tests, NOT admissions.
The unproved implication is existence of any critical-free parameter and then
of a finite native mate. None of the three no-go results proves unrestricted
JC2 or excludes the full native surface. No literature theorem is imported.

## Reproduction frame

Repository base observed after derivation:
fee96b67c543684cac7a329bba8dca8c3d714fb7. This scratch artifact is outside
the worktree; freeze its exact SHA-256 for review rather than treating the
uncommitted packet as unreproducible. Inputs read: dispatched nonlinear-cross
capsule, docs/agent/rules.md, excluded-family-map, chart-asymmetric result,
and three-way-mixing result. Source ring is
B2=C[q,w,r]/(q^2r-w(w-1)), with {q,w}=q^2,{q,r}=2w-1,{w,r}=2qr.
Decoder: D=1+x^2y, phi2=(xD,D^2,2y+x^2y^2); for a native bracket-one pair,
P=(F o phi2)/2,Q=G o phi2 have J=1 and the fixed collision
phi2(1,0)=phi2(-1,-2)=(1,1,0). A candidate needs the exact pair first.
