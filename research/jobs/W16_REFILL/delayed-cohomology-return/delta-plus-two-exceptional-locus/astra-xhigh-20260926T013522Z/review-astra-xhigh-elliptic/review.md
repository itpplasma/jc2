VERDICT: PASS

REVIEWED SCOPE: The all-d statements (1)–(7) in the frozen worker-6
`result.md`, for integer d >= 4 over C, as necessary conditions and an
equivalent reformulation retaining the complete original source hypotheses.
This includes the complete residue-exactness locus, original-row extraction
of K0 and K1, the polynomial and literal-membership cut on A1, the exact
t-degree of the SAME-source H, the stated projected controls, and the
critical scheme, critical values, and Hessian. It does not include a source
exclusion, source existence, or sufficiency of the residue and degree cuts.

FIRST BAD BRIDGE: none in that scope. The next unproved implication is that
the full finite polynomial system has no solution. The packet explicitly
leaves that implication open and does not use it.

Reviewer: fresh independent Astra xhigh, as explicitly requested. No
author/controller verdict was used as a premise. No other candidate or
concurrent packet was used as mathematical evidence.

**Immutable inputs and provenance.**

- Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
- Manifest: `/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-elliptic-input/freeze.json`.
- Manifest SHA256: `b3ec644ef758834c222611cf8daf67ec2e758f40dcbc086940bee51ccc40f78e`.
- Frozen result: manifest-directory `worker-6/result.md`.
- Result SHA256: `a10c11a01ecc4a9431674542d87df135b00680736dd64dbf32c194d0a50d9af5`.
- Frozen oracle: manifest-directory `worker-6/verify.py`.
- Oracle SHA256: `aafff8d628cbfbfbe37780db9785bd7df53b3b6372f73d994fb474eb7d0c9f9e`.
- Reviewer-reconstructed input-patch SHA256:
  `26bb86aa389675bd91ce0128468ecfb7ba67b095ab6cbc86e12a3594aea1e2f4`.

All three file hashes were independently checked. The supplied reviewer
manifest contains the base and file hashes, but no patch digest. The last
digest above closes that bookkeeping gap without reading mutable candidate
contents: both source-relative paths are absent at the stated base; concatenate
Python `difflib.unified_diff` of empty input against each frozen UTF-8 file,
using `splitlines(True)`, `n=3`, `fromfile='/dev/null'`, and
`tofile='b/'+source-relative-path`, in sorted filename order
(`result.md`, `verify.py`), then SHA256 the UTF-8 bytes. Length: 14654 bytes.
This is the two-file review-input patch, not a digest of unrelated workspace
changes or a claim about the author's separate freeze file.

Read root and research AGENTS.md, the mathematical contract's source/carrier
transfer and exact-computation provisions, and the proof-audit skill. The
following reconstruction uses only the frozen hypotheses and elementary
algebra. In particular, previous reviews cited by the author are unnecessary
for the implications audited here.

EVIDENCE:

**1. Recover the forcing and exactness requirement from the source.**

Use p=2d, delta=d-1, S=s(s-1), R=s^(d+1)(s-1)^(d-1), and the packet's
finite P=t^p A, Q=t^(3d) B, z=1/t. Since
Q^2-P^3=t^p G and J(P,Q)=kappa, the chain rule gives, identically,

    A_s(pG-zG_z) - (pA-zA_z)G_s = 2*kappa*z^delta*B.       (R1)

This derivation uses the original finite polynomials, not a substitute mate.
Let a=A^(1/p) with a(0)=T=R^(1/d), xi=z/a, and E=G/A, working formally over
K=C(s,T). The coordinate change is invertible since T is nonzero in K.
At fixed xi, (R1) becomes

    E_s = -(kappa/d)*xi^delta*M*sqrt(1+z^(4d)*E/A^2),
    M = 1/(a-z*a_z).

The square-root branch is fixed by B0=R^3. Write a=T+a1*z+a2*z^2+... . Then

    a2 = T*(A2/(2d*R^2) - (2d-1)*A1^2/(8d^2*R^4)) = -L1,
    M = 1/T + a2*xi^2 + O(xi^3).

There is no xi-linear term. The square-root correction starts at xi^(4d),
so it does not affect the three indices delta, delta+1, delta+2. Consequently

    e_delta' = -kappa/(d*T),
    e_d' = 0,
    e_(d+1)' = (kappa/d)*L1.                              (R2)

The prime here is d/ds, not d/dv. E0=1. For 0<j<delta, e_j is constant.
Under T -> zeta*T, xi -> zeta^(-1)*xi and e_j -> zeta^j*e_j; hence these
constants vanish. Since v=S/T and ds/T=d*dv, (R2) yields e_delta=-kappa*v:
its additional constant is forbidden by the nontrivial delta character.
The constant e_d=gamma is allowed. Finally, (R2) proves the necessary
exactness of L1 ds in K. This supplies the source-to-differential adapter
without relying on the cited moving-coordinate note.

**2. All Kummer places and the complete residue locus.**

The formulas

    v^d=(s-1)/s,  s=1/(1-v^d),  T=s^2*v^(d-1),  v=S/T

identify K with C(v); in particular [K:C(s)]=d. Direct differentiation gives
ds/T=d*dv. The reciprocal correction stated in the packet is correct.
Above s=1 lies v=0, above s=0 lies v=infinity, each with ramification d.
Above s=infinity are precisely the d distinct points v^d=1, unramified.
These exhaust the possible poles of omega=L1 ds for polynomial A1,A2.

The deck group multiplies omega by the nontrivial character of T. At either
fixed ramified point, residue invariance under an automorphism forces its
residue to equal zeta times itself, and thus to vanish. This remains true
for arbitrary pole order. The d infinity residues are permuted transitively
and multiplied by nonzero character factors; one vanishes iff all do.
On C(v), partial fractions prove that a rational differential has a rational
primitive iff every simple-pole coefficient vanishes. Polynomial terms and
all higher-order poles integrate rationally. Thus no period, finite endpoint,
or infinity sheet is missing from the test.

On the branch T=s^2*(1-s^(-1))^(1-1/d), the infinity residue is minus the
s^(-1) coefficient. Therefore

    omega exact <=> Phi_d(A2) = (2d-1)/(4d)*Psi_d(A1^2).    (R3)

The expansions are

    R^(1/d-2)=s^(2-4d)*(1-s^(-1))^(3-2d-1/d),
    R^(1/d-4)=s^(2-8d)*(1-s^(-1))^(5-4d-1/d).

They give exactly the two finite binomial sums in the packet, for every
polynomial input and every d>=4, without a degree cutoff. Also
Phi_d(R*s^(2d-3))=1 and Phi_d(R^2)=-(d^2-1)/(6*d^3).
Hence (R3) is a nonempty affine hyperplane in A2 for each A1. This is a
complete locus for this one rational exactness requirement, not a complete
locus of polynomial sources. A rational primitive need not give polynomial
G or terminating Q. If a character-compatible primitive is needed, projection
onto the relevant deck character supplies one without further residues.

**3. Independent original-row extraction of K0 and K1.**

Put F=G-A=sum f_j*z^j, with f0=0. The lowest nonzero coefficient of (R1)
has scalar operator

    D_j(h)=(2d-j)*(R^2)'*h - 2d*R^2*h'.

The homogeneous solutions are c*R^(2-j/d). For 0<j<d these are nonrational
unless c=0: their s=0 valuation is 2(d+1)-j-j/d, not an integer. Induction
therefore gives f_j=0 for 0<j<delta. The identity

    d*R*S' - R'*S = R

now proves D_delta(-kappa*R*S)=2*kappa*R^3. The homogeneous correction at
j=delta is again nonrational, so f_delta=K0=-kappa*R*S uniquely.
The next row is

    D_d(K1)+(d+1)*A1'*K0-(2d-1)*A1*K0'=3*kappa*R*A1.

Substitution of -kappa*(d+1)*S*A1/(2d*R) makes its left side equal
3*kappa*A1*(d*R*S'-R'*S), which is its right side. Here the homogeneous
solutions are exactly gamma*R, gamma in C. Thus

    K1=-kappa*(d+1)*S*A1/(2d*R)+gamma*R.                  (R4)

This verifies both coefficients universally in the original rows, including
the unique nonresonant coefficient and the allowed resonant constant.

**4. Polynomiality, exact degree, and literal source membership.**

Because the original P,Q are finite polynomials in the SAME ring I,

    H=Q^2-P^3-P=t^(2d)*F

is a finite polynomial in I. Its earlier coefficients vanish by the argument
above and K0 is nonzero since kappa is nonzero. Therefore deg_t H=d+1
exactly, and its leading coefficient is
-kappa*s^(d+2)*(s-1)^d. No approximation or rational replacement of H occurs.
Its next coefficient K1 is polynomial. Equation (R4) then forces
R | S*A1, equivalently A1=(R/S)*U with U in C[s]. This uses both endpoint
factors s^d and (s-1)^(d-2), not merely their product degree.

Under the literal change s=1/u, t=u^3*c-u^2, the coefficient of c^j in
sum h_m(s)*t^m is

    sum_(m>=j) binom(m,j)*(-1)^(m-j)*u^(2m+j)*h_m(1/u).

For H and j=d only its two highest coefficients contribute. The row is

    -(d+1)*u^(3d+2)*K0(1/u)+u^(3d)*K1(1/u).

The first term is polynomial because deg_s K0=2d+2. Thus membership of
H in C[u,c] forces deg_s K1<=3d. With
K1=-kappa*(d+1)*U/(2d)+gamma*R and deg R=2d, this is equivalent to
deg U<=3d, including U=0. A term of U above degree 3d cannot cancel
against gamma*R, the K0 contribution, or any lower t-coefficient. The
implication is necessary only; this row does not establish all rows of H.

**5. Nonemptiness and the scope of the controls.**

For every U with deg U<=3d, set A1=(R/S)*U and
A2=lambda*R*s^(2d-3), with lambda=(2d-1)*Psi_d(A1^2)/(4d).
Then (R3) and the new cut both hold. The first two power equations give

    B1=(3/2)*R*A1,
    B2=(3/2)*R*A2+(3/8)*A1^2/R.

These are polynomials: A1^2/R=(R/S^2)*U^2 and
R/S^2=s^(d-1)*(s-1)^(d-3). The stated degree bounds follow, including
deg A2<=4d-3 and deg B2<=8d-4. The bounds ensure that every term in each
of the top three membership rows is polynomial: at the lowest of those
rows the required bounds for P are respectively 6d-2, 6d-4, 6d-6,
and for Q they are 9d-2, 9d-4, 9d-6. The actual bounds are no larger.

The asserted separate completions in I also follow universally. The four
elements t, st, s^2*t, c belong to I and have leading t-coefficients
1,s,s^2,s^3. Products of m of them realize every s^r*t^m with
0<=r<=3m as a highest term. Lift a prescribed top coefficient, subtract
that element of I, and use the next polynomial membership row to bound
the degree of the new highest coefficient by 3(m-1). Repeat. Three rows
therefore give completions of the two specified triples separately.
This does not give a common continuation of the power and Jacobian equations.

For the complete hostile control, Rt^d becomes
(1-u)^(d-1)*(u*c-1)^d, and (s^2*t)^(d-3)*c becomes
(u*c-1)^(d-3)*c. Thus Z lies in I for every rho and d>=4. Composition gives

    Q0^2-P0^3=-(3/4)*eta^2*Z^2-eta^3=Z^2-eta^3,
    J(P0,Q0)=0,

with eta^2=-4/3. Direct expansion gives A1=0,
A2=2*rho*R*s^(2d-3), and Phi_d(A2)=2*rho. These complete polynomial
controls pass the power and membership requirements on both sides of
the residue cut, but fail the nonzero-J hypothesis. They are not proposed
Keller sources. The concurrent rational-mate packet was not reviewed and
is not needed for any conclusion here.

**6. Elliptic reformulation, equivalence, and the critical scheme.**

For this same P,Q,H, differentiation gives

    Q^2=P^3+P+H,
    J(P,H)=2*kappa*Q,
    J(Q,H)=kappa*(3*P^2+1).

Conversely, the stated formulation starting with P,H is exact when it
retains both

    J(P,H)^2=4*kappa^2*(P^3+P+H),
    J(P,J(P,H))=2*kappa^2,

sets Q=J(P,H)/(2*kappa), and keeps Q in I and every original degree,
leading coefficient, polynomiality, and endpoint/membership condition.
The first equation gives Q^2-P^3=P+H; the second gives J(P,Q)=kappa.
In particular, since d+1<2d, P+H has t-degree 2d and leading coefficient
R^2. Defining G=t^(-2d)*(P+H) gives a polynomial in z of degree at most
2d, G0=R^2, and B^2-A^3=z^(4d)*G. Thus the original full power identity
is recovered, not assumed as a separate unproved bridge. The chain rule
then gives both displayed differential identities.
Membership of Q must be retained explicitly: the s,t Jacobian of two
elements of I is not automatically an element of I. No unrelated choices
of P, Q, primitives, or local controls are combined in this equivalence.

On the affine (s,t) plane, write h(X,Y)=Y^2-X^3-X. The gradient of
H=h(P,Q) is the transpose Jacobian matrix of (P,Q) times
(-(3P^2+1),2Q). That matrix has the unit determinant kappa. Consequently,
as ideals in C[s,t],

    (H_s,H_t)=(Q,3*P^2+1).

At every critical point, Q=0, P^2=-1/3, and H=-2P/3; hence
27*H^2+4=0. The terms involving the second derivatives of P,Q disappear
there, since the target gradient vanishes. The Hessian transformation is
therefore a congruence by the source Jacobian matrix, giving

    det Hess_(s,t)(H)=kappa^2*det diag(-6P,2)
                   =-12*P*kappa^2 != 0.

Thus the critical scheme is reduced and zero-dimensional when nonempty,
hence finite. The set of critical values is a subset of the two roots of
27h^2+4; neither root is asserted to occur. These are assertions on the
stated affine source plane, not on an unspecified compactification or on
additional boundary points of the u,c chart.

The word “elliptic” is justified by the target cubic
Y^2=X^3+X+h, whose projective completion is smooth of genus one off
27h^2+4=0. It does not assert that the generic fibre of H itself has genus
one: the map from that fibre to the cubic could have higher degree.

**Bounded computation.**

Ran exactly the frozen oracle, without modification:

    timeout 120 python3 -B /tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-elliptic-input/worker-6/verify.py

It exited 0 in approximately 0.55 seconds. It reported PASS for d=4,5,7
on the original forced rows, direct Laurent residue, exceptional correction,
full chart membership, and mutants, and PASS on the symbolic full power
control. Its arithmetic is exact. The row substitutions, direct rational
Laurent calculation, and complete chart substitution are behavioral checks;
the printed summaries and the elementary scalar assertions alone would
not prove them. The oracle does not establish the universal claim or the
critical-scheme statement. The arguments above supply those proofs.

REPLACEMENT ARGUMENT: none required. The universal derivations above make
the passing scope independent of the author's cited previous reviews.

CONDITIONAL SUFFIX THAT SURVIVES: Failure of (R3), or failure of
A1=(R/S)*U with deg U<=3d, excludes that same coefficient choice under
the full frozen nonzero-J source hypotheses. Every full source meeting
those hypotheses has the indicated degree-(d+1) H and critical scheme.
Passing the cuts leaves the common finite continuation problem unresolved.

UNNECESSARY DEPENDENCIES: Neither the concurrent rational-mate control,
earlier reviewer verdicts, nor a finite-degree search is needed. The
original-row proof suffices for K0,K1 independently of moving coordinates.
For completeness, on the nonzero branch F=J(P,H), applying J(P,-) to
F^2=4*kappa^2*(P^3+P+H) gives
F*(J(P,F)-2*kappa^2)=0; cancellation then gives the second equation.
Without that nonzero branch the first equation admits H=-P^3-P and F=0.
Keeping both equations, as the packet does, avoids this degenerate branch.

NON-CLAIMS: No full-source exclusion or existence; no proof that the
necessary locus lifts to finite P,Q; no automatic polynomial primitive,
Q termination, or sufficiency of selected membership rows; no assertion
that either critical value occurs; no genus claim for source fibres;
no transport to another chart/profile, q>1, literal-ring integrality,
W16 closure, or JC2. The brief cross-profile remark is only a conditional
template requiring its stated new resonance and leading-term checks.

REOPENING CONDITION: To claim exclusion, provide a new universal obstruction
to the complete finite SAME-source system after these cuts, including all
original endpoint and membership equations. To claim realization, exhibit
one common finite pair satisfying all those equations with kappa nonzero.
Another finite exactness check or a nonempty projected locus is insufficient.

Only this review artifact was written. No source candidates, shared state,
other work, git state, agents, or protected hosts were modified or invoked.
