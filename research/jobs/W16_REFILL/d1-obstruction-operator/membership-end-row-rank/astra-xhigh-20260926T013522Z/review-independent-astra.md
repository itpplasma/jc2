# Independent audit of the membership/end-row rank reduction

VERDICT: PASS

REVIEWED SCOPE: The uniform, conditional reduction in Sections 1–4 of the
frozen candidate: complete power support, literal membership, and constant
nonzero source Jacobian are equivalent to the stated finite linear solve
and its all-pivot open rank criterion, for each permitted fixed P and B0.
This proves uniqueness of a possible Q, not exclusion of a profile.

FIRST BAD BRIDGE: none in that scope.

REPLACEMENT ARGUMENT: none required. The reconstruction below supplies the
details behind the formal-series and specialization arguments.

## Frozen object and independence

The reviewed base is `8d79d4c75b1371c08145689836c485408e20c8ab`.
All 22 input hashes agree both with the working files and with their base
blobs. The two candidate artifact hashes agree with `freeze.json`:

- `result.md`: `628a14513f291a570fd2a8df3c5d18d00f9e5a4632b984689843b18b4e8f793a`.
- `verify.py`: `7b225897b406ab670c2026da4b8dfb6086946ba49731442ec24da088d47e8f60`.
- Reconstructed artifact patch: `5308701f7abd44c015fc2c26f7d6895d00ad169ad0974e3739513c542528d7b9`.
- Freeze file: `18931685fdd53cc9dc6e759cf8f157db17f9a2a008b4494257ec5e25a6533cd8`.

The patch is the ordered concatenation specified by the freeze. It need not
be committed to be reproducible. No candidate, shared state, commit, or push
was changed. No other agent or external host was used. I reconstructed the
claims directly; prior favorable reviews were not used as correctness votes.
The companion provenance records read depth and exact control artifacts.

## 1. Full power support and the Wronskian

Work over C, put p=dh, q=dk, H=dhk=hq=kp, w=H-p-q+2, and D=p+q-2.
The stated integer hypotheses give D>0 and w>0. Nonzero A0=alpha*r^h
and B0=beta*r^k are units in C(s); their ratio satisfies
B0^h/A0^k=lambda=beta^h/alpha^k in C*. No root extraction is needed.

Set A=z^p P(s,1/z), B=z^q Q(s,1/z), and N=h*A*B_z-k*B*A_z.
Direct differentiation gives U=-t^D*N(s,1/t). The potential coefficient
of z^(p+q-1) in N is (hq-kp)*A_p*B_q=0, even when either bottom
coefficient vanishes. Thus deg_z N<=D and deg_t U<=1 exactly when
ord_z N>=D-1.

For V=B^h/A^k in C(s)[[z]], V(0)=lambda and
V'=V*N/(A*B). Multiplication by these units preserves order. In
characteristic zero, a nonzero V-lambda of order e>=1 has derivative of
order e-1; if V'=0, V=lambda. Consequently

    ord N>=D-1  <=>  V-lambda in z^D C(s)[[z]]
                  <=>  B^h-lambda*A^k in z^D C[s,z]
                  <=>  deg_t(Q^h-lambda*P^k)<=H-D=w.

The middle descent is coefficientwise: a polynomial coefficient vanishing
in C(s) vanishes in C[s]. It removes no fibre of s. This proves both
directions, including W=0 and U=0, rather than only the first few rows.

Writing G0=[t^w]W gives
[z^(D-1)]N=D*A0*G0/B0^(h-1), hence
B0^(h-1)*[t]U=-D*A0*G0. Since A0 and B0 are nonzero polynomials,
G0 is nonzero exactly when [t]U is nonzero. No evaluation or cancellation
at an individual root of r is involved.

The h/k orientation is correct: the first subsequent power row is
B1/B0=(k/h)*(A1/A0), with A1,B1 denoting reversed-array coefficients.
The common leading ratio is constant in s. If it were lambda(s), the
t-direction calculation could use that ratio, but J(P,W) would acquire
the derivative of lambda(s); the asserted Jacobian bound would not follow.

## 2. The Jacobian bound and actual endpoints

Because lambda is constant, J(P,W)=h*Q^(h-1)*K, with
K=P_s*Q_t-P_t*Q_s. If the left side is nonzero, degree additivity over
C[s] and the derivative bound give

    deg_t K <= p+w-1-(h-1)*q = 1.

If the left side vanishes, Q!=0 and the domain property give K=0.
This covers W=0, constant W, and vanishing leading derivative coefficients.
For ordinary coefficients a_j,b_j, direct expansion yields exactly

    [t^0]K = a0'*b1-a1*b0' = C0,
    [t^1]K = 2*a0'*b2+a1'*b1-a1*b1'-2*a2*b0' = C1.

Therefore K=kappa in C* is equivalent to C1=0 and the full polynomial
identity C0=kappa, after complete power support is imposed. All higher
Jacobian coefficients already vanish. The constant coefficient of J(P,W)
is h*b0^(h-1)*C0; at b0=0 it is uninformative, while C0 itself remains
required. Neither bottom endpoint is canceled or replaced by its product.

For the original array system, define G=z^w W(s,1/z). It is a polynomial
of degree at most w, with nonzero G0 in the strict case. The identity
B^h-lambda*A^k=z^D G gives every R row. Transforming J(P,W)=h*kappa*Q^(h-1)
gives precisely

    A_s*(w*G-z*G_z)-(p*A-z*A_z)*G_s = h*kappa*z*B^(h-1),

so every J row follows, including rows after the previously studied prefix.
The ring property gives W in I once P,Q are in I. Thus G introduces no
independently chosen tail or omitted membership constraint.

## 3. Membership, finiteness, and the fixed-leading-coefficient kernel

Literal substitution is s=1/u, t=u^3*c-u^2. If F has t-degree N, its
c^N coefficient after substitution is u^(3N)*a_N(1/u). Thus F in I
forces deg_s a_N<=3N. For ell=3a+b, 0<=b<=2, the proposed
E_(j,ell)=c^a*s^b*t^(j-a) belongs to I: when a<j use the polynomial
chart generators t, st, s^2t; when a=j only b=0 occurs. Its leading
t coefficient is s^ell.

Subtract the corresponding E_(N,ell) to cancel a_N and induct on N.
The degree-zero intersection is C[s] intersect C[s^-1]=C. Distinct
leading monomials s^ell at the highest remaining t-degree also prove
independence. Hence these are a basis, with dimension (N+1)(3N+2)/2.
In particular the canonical Qlead exists since deg_s B0<=3q, and its
affine fibre is exactly Qlead+I_(q-1), of dimension n=q*(3q-1)/2.

For nonzero F in that fibre's translation space, let j=deg_t F<q and
f_j its leading coefficient. The leading term of U_P(F) is
h*(j-q)*A0*f_j*t^(p+j-1). Its scalar and polynomial factors are
nonzero and p+j-1>=2. Projection onto t-degrees at least two cannot
kill it. Thus T_P is injective for every permitted P, including proper
powers and repeated or shifted roots of r; fixing B0 is essential.

At p=2, the constant direction always satisfies U_P(1)=-k*P_t of
t-degree at most one. Since 1 belongs to I_(q-1), injectivity fails for
every such P. The p>=3 condition is necessary for this rank theorem;
the preceding formal equivalence and Jacobian bound do not need it.

A t^j term in E_(i,ell) has s-exponent ell+2j-2i<=i+2j<=N+2j.
Thus every coefficient of F in I_N has the proved finite bound N+2j.
Bottom coefficients may exceed the false bound 3j; for example c has
bottom coefficient s. This bound sizes each fixed-degree matrix and is
not a bound on the allowed source degrees d,p,q.

## 4. Strict profiles, all pivots, and exceptional parameters

For fixed nonzero S, substitute G0=gamma*r^L*S into the coefficient
identity from Section 1. Since h+L=k*(h-1), cancellation in the domain
C[s] gives

    [t]U = -D*alpha*gamma*S/beta^(h-1) = tau*S,
    gamma = -beta^(h-1)*tau/(D*alpha).

This includes nonunit alpha,beta and either ordering of h and k. It does
not divide by r at a special fibre. Thus tau!=0 is exactly strictness
for the stated leading profile, and kappa!=0 is exactly the required
constant nonzero Jacobian. The original array system implies (5), and
(5) with those open conditions reconstructs that system as above.

All equations in (5) are affine linear in the Q coefficients, tau, and
kappa when P and B0 are fixed. For the homogeneous system, the high-U
rows first give x=0 by injectivity; the [t] row then gives tau*S=0,
so tau=0; finally the constant-J row gives kappa=0. Hence rank M=m=n+2
at every allowed specialization, whether or not the affine system is
consistent. This is not a generic-rank assertion.

At any such parameter point, Mv=b is solvable exactly when rank[M|b]=m,
equivalently all (m+1)-minors vanish. Some m-row minor Delta is nonzero.
On that patch Cramer's rule gives tau=N_tau/Delta and
kappa=N_kappa/Delta. Therefore the union of the sets in (6) is exactly
the feasible parameter set, not merely its closure. A single pivot or
a single generic solution is insufficient for an exclusion.

The stated degree/profile domain must remain part of this interpretation.
For fixed nonzero r and S there is no extra coefficient exclusion. If
one parameterizes arbitrary r or S by freely varying coefficients, their
nonzero-polynomial domains are unions of coefficient opens; one must
not demand that every coefficient be nonzero. In a root-parameterized
profile the declared nonzero scalar and distinct-root conditions give
the indicated Hprofile. Extra constraints defining that profile also
remain in its parameter space. This is the existing scope of (6), not
a license to discard other coefficient strata.

Specifically, zero individual coefficients, changes of deg_s r within
the permitted bound, repeated roots, roots at s=0, shifted roots, proper
powers of P, b0=0, vanishing endpoint factors, and zeros of a chosen
pivot do not invalidate the proof. Tau=0 and kappa=0 are retained in
the affine solve but excluded from its strict nonzero-J open subset.
A0=0 or S=0 as entire polynomials lies outside the declared hypotheses.
No polynomial factor in s is saturated away.

For F=Delta*N_tau*N_kappa*Hprofile, adjoining e*F-1 is equivalent to
the required open condition. Saturating the compatibility ideal by F
and then intersecting with D(F) gives the same set. Reporting only the
closed zero set of the saturated ideal would add excluded boundary
points; the candidate correctly forbids that interpretation.

## Evidence and limits

The frozen author verifier passed unchanged. A separate exact SymPy/Q
script was written for this audit and passed in under one second. Its
oracles are literal Laurent substitution and direct polynomial and
matrix calculations, not comparisons with the candidate text:

- For N=0 through 4, the kernel of all negative Laurent chart terms on
  the full proved monomial envelope has dimensions 1,5,12,22,35; the
  proposed basis independently spans each kernel.
- For h=3,k=2,d=2, alpha=2,beta=3 and X=s^3*t^2, the pair
  P=2*(X^3+3X/2), Q=3*(X^2+1) has W=81X^2/4+27 and
  U=-36*s^3*t. The ranks are n=22 and m=24; the unique solve gives
  tau=-36,kappa=0. It is a strict zero-J control, not a Keller source.
  Adding 1 to Q preserves membership and J but fails full power support.
- With p=3,q=2 and P=(t+a)^3, two actual 7-row pivot determinants
  are -486 and -486*a. At a=0 one pivot vanishes and the other works.
  The unique Q=(t+a)^2 includes b0=0 and b0!=0 specializations.
- The member P=(c+2*s^2*t+s*t)^3 has r=s*(s+1)^2 and rank n=5.
  A separate member P=t^3+s*t has rank M=7 but augmented rank 8,
  demonstrating that full column rank does not imply compatibility.
- At p=2 the constant kernel direction is detected. Direct expansions
  also detect the nonzero t-J row in the author's endpoint control
  and the high Jacobian in the nonconstant-leading-ratio mutation.

These bounded checks validate signs, membership cancellations and failure
modes. They do not establish an all-degree claim or an exclusion; the
proofs above provide the uniform statements. No successful nonzero-J
carrier is supplied by any control.

CONDITIONAL SUFFIX THAT SURVIVES: All full same-array R/J/H consequences,
including the ODE and previously derived primitive/root-order necessary
conditions, remain available. A solution on (6)'s open set reconstructs
the full polynomial array; a partial prefix does not.

UNNECESSARY DEPENDENCIES: The proof needs no root classification, ODE
solver, source-degree exclusion, prior endpoint theorem, or prior
review verdict. The elementary chart substitution proves the required
intersection basis. Coprimality and the particular factorization through
r belong to the retained profile; the core formal-series and kernel
arguments need only hq=kp, nonzero leading coefficients, and the stated
constant leading ratio (plus p>=3 for the kernel argument).

NON-CLAIMS: No profile exclusion, universal kappa-numerator vanishing,
nonzero-J pair, chart admission, literal-ring integrality, q_chart>1
transfer, or W16/JC2 closure. There is no source-degree cutoff. The
requested capsule is narrowed, not solved as an exclusion.

REOPENING CONDITION: To obtain an exclusion, prove on every permitted
P/profile and every pivot patch that compatibility forces tau*kappa=0
(or certify emptiness of each corresponding open system). To exhibit
a full algebraic solution, give a permitted P passing one patch with
tau*kappa!=0. Geometric source admission would remain separate.
