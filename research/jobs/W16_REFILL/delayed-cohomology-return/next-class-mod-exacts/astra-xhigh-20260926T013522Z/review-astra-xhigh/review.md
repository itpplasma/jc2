# Independent review of the frozen all-order tower candidate

VERDICT: **PASS**

REVIEWED SCOPE: The fixed-P identity, all-order inverse coefficient formula,
equivalence of the exactness tower with existence of a formal constant-J mate
in C(s)((z)), descent and the full homogeneous kernel, conditional triangular
transport of delayed rows, and the displayed all-d rational control. The
source consequence is necessary only. No polynomial source is constructed.

FIRST BAD BRIDGE: **None within this scope.** Formal solvability does not imply
polynomial termination or membership in I; the candidate explicitly leaves
that implication open at (8). No mathematical replacement is required.

## Frozen inputs and review method

- Reviewer: independent Astra xhigh review, as explicitly requested; no agents.
- Frozen directory: `/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-tower-input`.
- Recorded base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
- `result.md` SHA-256: `911ef81813b35e81f7d0e71ce618825204f4ebe9152327a209933c51cb9524ff`.
- `verify.py` SHA-256: `395347b28a4c83e74f5beddfe836e0861dcd24ab4e411b797d780c9b71f29e0d`.
- `freeze.json` SHA-256: `dd8ec20b5c53c61aef399f4ef12af76d77456021db7e475f677f9b4a4a48b5de`.
- Recorded source output: `/home/ert/proj/jc2/research/jobs/W16_REFILL/delayed-cohomology-return/next-class-mod-exacts/astra-xhigh-20260926T013522Z`.

Both candidate/oracle hashes were independently recomputed and match the
manifest. Only the frozen versions were used for the mathematical audit.
Read root/research AGENTS, the mathematical contract's source-transfer and
exact-computation rules, the evidence rule, and the proof-audit skill. The
assigned capsule was obtained through `proof_context.py job
W16_REFILL/delayed-cohomology-return/next-class-mod-exacts`; current status was
not used as mathematical evidence. No candidate or shared state was edited;
no Git write command was run. No protected host was touched.

## 1. Fixed-P identity and the coefficient tower

Put Fbase=C(s), K=Fbase(T), T^p=A0, and choose the normalized formal root
A^(1/p)=T(1+O(z)). Constants such as alpha have roots in C. Consequently
K=C(s,R^(1/d)); it is a cyclic extension of degree e dividing d, hence p,q.
The substitution xi=z/A^(1/p) is an invertible formal coordinate change
over K. No convergence is required. The derivation on K is d/ds, and all
differentials below are over C.

Write t=T^(-1)xi^(-1)+t0+sum_{j>=1} L_j xi^j. Direct differentiation gives

    (Q_s)|P = Q_s - (P_s/P_t)Q_t = -kappa/P_t,
    P_t t_xi = -p xi^(-p-1).

P_t is invertible in the Laurent field, since its leading term is
p A0 t^(p-1), with p>0. For F=xi^q Q(s,t(s,xi)), these identities give

    F_s = (kappa/p) xi^(p+q+1) t_xi.

Thus N=p+q-1 is the first forced exponent: f_N'=-kappa/(pT),
f_(N+1)'=0, and f_(p+q+j)'=(kappa/p)jL_j for j>=1. All earlier
coefficients have zero derivative. The signs and the missing t0 row are
correct. If one allows arbitrary formal mates, finitely many negative
indices of F are possible; their equations are homogeneous as well.

Formal residue invariance proves the coefficient formula without a cutoff:

    L_j = Res_z z^(-j-2) A^(j/p)(1-z A_z/(pA)) dz.

Let c_j=[z^(j+1)]A^(j/p). Since (A^(j/p))'=(j/p)A^(j/p)A_z/A,
the derivative contribution is -(j+1)c_j/j. Hence L_j=-c_j/j.
In particular the necessary differentials are ds/T and c_j ds for every
j>=1, because kappa/p and j are nonzero. These are exactness conditions
in the entire function field K, not residue conditions at selected places.

For j=1, expansion gives exactly

    L1=T((p-1)(A1/A0)^2/(2p^2)-A2/(pA0)).

For j=mp, A^(j/p)=A^m and deg_z(A^m)<=mp=j, so c_j=0. This uses
the original polynomial endpoint deg_z A<=p, and is valid for every m>=1.

## 2. Sufficiency, descent, and the exact homogeneous kernel

Here is the descent argument with its characters made explicit. Let
sigma(T)=zeta T, where zeta has order e. In K((z)), sigma(xi)=zeta^(-1)xi.
Applying sigma to the inverse identity shows

    sigma(L_j)=zeta^j L_j,   sigma(t0)=t0.

An invariant Q=xi^(-q)sum f_n xi^n requires
sigma(f_n)=zeta^(n-q)f_n. The forcing at n=N has character -1, which
equals N-q modulo e. The forcing at n=p+q+j has character j, which
equals n-q modulo e. These equalities use e|p.

If g ds is exact and sigma(g)=zeta^r g, take any primitive V in K and use

    V_r=(1/e)sum_{a=0}^{e-1} zeta^(-ra) sigma^a(V).

Then V_r'=g and sigma(V_r)=zeta^r V_r. Applying this separately to
every forced coefficient constructs a formal solution with the required
characters; the formal series needs no uniform analytic convergence or
pole bound. After substituting xi(s,z), every coefficient of Q lies in
C(s). This proves sufficiency of the entire tower for a mate in C(s)((z)).
Necessity follows coefficientwise from the fixed-P identity.

For completeness, the constant field of (K,d/ds) is C: in a function field
of one variable in characteristic zero, a nonconstant element has nonzero
differential. If two mates differ by V, then (V_s)|xi=0, so V belongs to
C((xi)). Descent imposes zeta^(-m)=1 on each nonzero constant coefficient
of xi^m. Therefore the kernel is **exactly C((xi^e))**. Conversely each such
series descends and has zero Jacobian with P. This includes e=1 and all
allowed Laurent orders; no resonance has been discarded.

The equivalence proved here is for unrestricted formal mates. A specified
leading q, D, and full coefficient profile still imposes its original
conditions on the homogeneous constants. Polynomial membership is exactly
the existence of H in C((xi^e)) such that Q_particular-H lies in I. This
is (8), with sign immaterial since the kernel is a vector space. It is not
implied by coefficientwise integration.

## 3. Delayed rows and the full leading-profile qualification

Compose E=G/A^(w/p) with z(s,xi). Since hq=pk and D=pk-w,

    F^h=lambda+xi^D E,    F0=beta alpha^(-q/p) != 0.

The leading-root convention is chosen consistently with T; in particular
F0^h=lambda. Coefficient n=D+r is h F0^(h-1)f_n plus a polynomial in
earlier f_i. Differentiation adds the differential of that polynomial.
Once earlier equations have actual solutions in K, that contribution is
exact in K. The cohomology class of the new forcing is therefore exactly
h F0^(h-1) times the class of f_n' ds. With N=D+delta, the first class
is at r=delta, the next row r=delta+1 is zero, and later rows have
j=r-delta-1. This argument covers every later nonlinear return.

The logarithm has the same property after the lower rows: E0 is a nonzero
constant, and E=E0 exp(ell) with ell in xi K[[xi]]. Its coefficient map has
nonzero constant diagonal E0. This assertion would not hold with an
arbitrary nonconstant E0 before the lower equations have been imposed.

One useful explicit profile check is e|D, equivalently e|w. Indeed D<N,
the equations F^h-lambda=xi^D E force f_i=0 for 0<i<D and
f_D=E0/(hF0^(h-1)) != 0. This f_D is a constant and must have descent
character D-q. Thus e|D since e|q. This is already a consequence of the
retained lower rows, not an extra hypothesis needed to repair the formal
theorem. The tower alone must not be advertised as realizing arbitrary
prescribed delayed leading data. The candidate's scope retains those data.

## 4. Universal algebra for the rational control

For d>=4, deg R=2d and

    R'/R=(d+1)/s+(d-1)/(s-1),
    H'-(R'/(dR))H=(2ds-d)-((d+1)(s-1)+(d-1)s)=1.

Writing C=c(s)t^(1-2d), c=-kappa H/(2dR^2), direct differentiation gives

    J(P,C)=2RR'(1-2d)c-2dR^2 c'
          =kappa(H'-(R'/(dR))H)=kappa.

Q0 is a polynomial in U, as is P, so J(P,Q0)=0. This proves the constant-J
identity for all d without extrapolating the oracle. Direct multiplication
gives the complete power difference

    W=-(3a^2/4)R^2 t^(2d) -(kappa H R/d)t^(d+1) -a^3
      -(3a kappa H/(2dR))t^(1-d)
      +(kappa^2 H^2/(4d^2R^4))t^(2-4d).

All five exponents are distinct and decreasing for d>=4. Since a!=0,
w=2d exactly. Thus h=2, k=3, p=2d, q=3d, lambda=1, D=4d and
delta=d-1>=3. The source-degree invariant gcd(d,deg R) equals d>=4;
it is not the genus of K. Degrees in s of P and Q0 are 4d and 6d,
respectively. Their degrees in t are 2d and 3d.

The complete nonzero rows of the control are as follows; all omitted rows
are zero, but these are rational-control rows rather than source arrays:

| Array | Index | Coefficient |
| --- | ---: | --- |
| A | 0 | R^2 |
| A | 2d | a |
| B | 0 | R^3 |
| B | 2d | (3a/2)R |
| B | 5d-1 | -kappa H/(2dR^2) |
| G | 0 | -(3a^2/4)R^2 |
| G | d-1 | -kappa H R/d |
| G | 2d | -a^3 |
| G | 3d-1 | -3a kappa H/(2dR) |
| G | 6d-2 | kappa^2 H^2/(4d^2R^4) |

In particular, the Jacobian correction first changes G at row delta, and
a^2=-4/3 makes G0=R^2. The delayed leading term is nonzero and has the
claimed sign. Here e=d and e|D. The induced identities
J(P,W)=2kappa Qrat and J(Qrat,W)=3kappa P^2 follow from the exact power
identity, so no additional Jacobian condition is silently lost.

Solving P=xi^(-2d) gives exactly

    t=T^(-1)xi^(-1)(1-a xi^(2d))^(1/(2d)).

Thus L_j=0 outside j=2dm-1, and at these indices
L_j=T^(-1)binom(1/(2d),m)(-a)^m. All inverse differentials are constant
multiples of ds/T, which is d(H/T). This is a universal proof of every
row's exactness. For a fixed nonconstant monic polynomial f of degree b,
the same argument solves f(U)=xi^(-db) first as a scalar Laurent series
U~xi^(-d), then takes t=T^(-1)U^(1/d). This proves the stated general
factorization for P=f(U). It does not assert first exactness for every R
or every genus; it says that the other rows add no test in this family.

## 5. All Kummer points, chart regularity, and the endpoint

There is no hidden genus or infinity qualification in the control. Define

    v=s(s-1)/T,  v^d=(s-1)/s,
    s=1/(1-v^d),  T=v^(d-1)/(1-v^d)^2,  H/T=d v.

The valuation d+1 of R at s=0 forces [K:C(s)]=d, and these equations
identify K with C(v), of genus zero. The point above s=1 is v=0, the
point above s=0 is v=infinity, and **all d points above s=infinity** are
v=omega for omega^d=1. The differential ds/T=d dv is regular at every
finite v, including every one of those d infinity points. At v=infinity
it has a double pole, with zero residue, and the global primitive d v
has a simple pole. This checks exactness on the entire complete curve.

The oracle's negative slice A1=0, A2=A0 has L1=-T/p. Independently,

    T ds=d v^(2d-2)/(1-v^d)^4 dv,
    Res_(v=omega)(T ds)=omega^(-1)(d^2-1)/(6d^3) != 0.

For example, expand T=omega^(-1)s^2(1-1/s)^((d-1)/d) at each
s=infinity to obtain this residue, including its sign. These d residues
sum to zero, but none vanishes. There are no other poles of T ds. Hence
the negative test is a genuine global obstruction, not an incomplete
one-point calculation or a transfer from another source.

In the second chart s=1/u and t=u^2(uc-1), direct substitution gives

    U=(1-u)^(d-1)(uc-1)^d,
    C=-(kappa/2)(1-u)^(3-2d)(uc-1)^(1-2d).

U is polynomial in both charts, so P and Q0 belong to I. Expanding
(uc-1)^i shows that the coefficient of c^j of a polynomial F is exactly
the membership row stated in the candidate. Thus this verifies all of
those rows for P and Q0, without a degree sample.

The denominator of C is a unit at every point (u,c)=(0,c0) with c0 in C,
and C(0,c0)=kappa/2. This is regularity on the whole affine boundary
line u=0 in the specified chart. It does not assert regularity at a
chosen compactification point c=infinity. The poles at u=1 and uc=1
have respective generic orders 2d-3 and 2d-1, so C is not in C[u,c].
In original coordinates,

    C=-(kappa/2)s^(-2d-1)(s-1)^(-(2d-3))t^(-(2d-1)),

which exposes poles at s=0, s=1 and t=0. In particular Qrat is not in
C[s,t]. Adding Q0 cannot remove any of these generic divisorial poles.
For orientation, the chart determinant is J_(u,c)(P,Qrat)=-kappa u,
since det(d(s,t)/d(u,c))=-u; it is not claimed to be constant there.

Finally,

    xi^d=R^(-1)t^(-d)(1+a R^(-2)t^(-2d))^(-1/2).

Every element of C((xi^d)) consequently has only t exponents divisible
by d. C's nonzero exponent 1-2d is congruent to 1 modulo d, so it cannot
be cancelled by any homogeneous correction, including an infinite one.
Since every formal mate is Qrat plus that exact kernel, no formal choice
terminates in a polynomial mate for this P. Independently, P_s and P_t
have the common factor t^(2d-1), stronger than the candidate's stated
t^(d-1); every polynomial J(P,Q) is divisible by it. This independently
proves the absence of a polynomial constant-J mate for this control.

## 6. Exact oracle and limits of the verdict

EVIDENCE: Ran the frozen executable once, using
`timeout 120s python3 /tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-tower-input/verify.py`.
It completed within the bound with exit code 0 and output:

```text
d=4: direct full J, power, chart, primitive, residue, inverse PASS
d=5: direct full J, power, chart, primitive, residue, inverse PASS
d=7: direct full J, power, chart, primitive, residue, inverse PASS
symbolic inverse through L2; wrong forcing and primitive controls PASS
```

The oracle uses exact symbolic arithmetic, checks original-coordinate J
and power identities, includes a nonzero-residue negative slice, and tests
wrong forcing and primitive controls. Its fixed d samples and L2 truncation
are corroboration only; the derivations above establish the universal
claims. The independent behavioral checks concern the mathematical
identities, not whether repository text agrees with a patch.

Nonblocking evidence wording: the supplied freeze.json records input hashes,
the base, and the source-output path. Contrary to the candidate's phrase
"input/output hashes", it contains no oracle-output hash. The actual oracle
execution and its output are recorded here; this does not affect the proof.

REPLACEMENT ARGUMENT: None required. Sections 1-5 supply the independent
derivations, including the expanded descent and endpoint arguments.

CONDITIONAL SUFFIX THAT SURVIVES: Every polynomial same-chart constant-J
pair must pass the tower. Nonlinear delayed-row rewrites add no independent
cohomology class once earlier equations hold in K. Later A-only tower
classes can still obstruct other arrays. The existing j=1 negative slice
is consistent with this theorem. Passing the tower says only that a formal
mate exists; source membership and termination remain separate.

UNNECESSARY DEPENDENCIES: The core fixed-P identity, inversion, and formal
solvability theorem need only p>0 and the finite extension generated by the
leading pth root. Coprime h,k, the power identity, strict delay, and chart
membership are needed for the stated source/profile interpretation, not
for the core identity. No literature theorem, degree cutoff, genus-zero
assumption for the general theorem, or prior review verdict is needed.

NON-CLAIMS: No rational control is a Keller source. The control violates
the polynomial endpoints and coefficient rings, even though P,Q0 are in I
and Qrat is regular on the affine missing boundary. This review proves no
chart entrance, q_chart>1 transfer, literal-ring integrality, exclusion of
all admissible non-composite arrays, W16, or JC2. Nor does formal existence
assert convergence or a rational mate for an arbitrary P.

REOPENING CONDITION: A source-level advance needs a proof or construction
for the intersection in (8), retaining the prescribed leading data and
all finite endpoints and membership rows of the same pair. Additional
cohomology rows cannot reject the displayed control: all of them already
vanish. A rule for endpoint poles modulo the exact homogeneous kernel
would address the missing implication; the present packet does not supply
such a rule for the remaining non-composite source arrays.

EXACT DELTA: No mathematical repair to the frozen candidate. Accept its
all-order formal theorem and its rational-control no-go at the stated
scope. Keep profile compatibility and polynomial lifting explicit, and
correct only the nonblocking description of the manifest's hash contents.
