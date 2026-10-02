# q=1 complete terminal-facet root discriminator

Public job B0/whole-source-completion-sol-20261002/q1-complete-terminal-facet.
Consumer B0_NEW_GLOBAL_INPUT. Exact all-root narrowing; no inverse or
marked-boundary allocation theorem. Worker evidence; review/promotion pending.
The coupled source adapter is accepted. The complete terminal-facet theorem
is a frozen AUTHOR input still awaiting independent upstream review; the
terminal-polynomial conclusions below retain that explicit dependency.

## Freeze and actual source

Observed HEAD: `71ee03fef92c6170a1cfb046ac8cf2dbf0798586`.
Full staged+unstaged tracked `git diff HEAD --binary` SHA256:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (0 bytes).
Exact mathematical-input SHA256, including all untracked read inputs:
- `docs/agent/mathematical-contract.md`: `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`
- `research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md`: `6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4`
- `research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-audit.md`: `d8014f429b44ec7b6b3e8d570d5c90f05b775355b357a570ad83dfa5557e3152`
- `research/jobs/B0/whole-source-completion-sol-20261002/q1-complete-terminal-facet/sol-complete-facet.md`: `64c6bb112d288871e755e1180c2f0ad05096c60efe672131f15060067d8ba755`.
- `research/jobs/B0/sol-global-descent-20261002/sol-20261002-q1-key-support.md`: `405506d1a2b35358d5ec01e9cf69970e67305bd810ea455d1bd9c2645ed53872`
- `research/jobs/B0/sol-global-critical-20261002/sol-20261002-q1-global-root-continuation.md`: `3204bb67d37dc9d0b42d8f77c0a84dce754406ef394b2b838957669d831dc656`

ONE actual polynomial Keller pair P,Q on C2, J=kappa!=0, literal rectangles
(rgp,rg),(sgp,sg), p>=2,g>=3,coprime 1<r<s. Put d=rg,e=sg. The accepted
adapter supplies A monic deg gp, complete leading P_y coefficient d A^r,
a^g=A with a~x^p, and the ACTUAL polynomial B_edge, denoted E0 below:

    b=E0/a, b'=c0/a, c0=-kappa/d!=0,
    E0'-(A'/(gA))E0=c0, c=b_infinity.

All roots of A and E0, all edge branches, and every lower P,Q row remain.
Let h_A=gcd(g,{multiplicities k_alpha of A}), m=g/h_A, A0=a^m;
A=A0^h_A, A0 monic deg mp. At each A-root put k0=k_alpha/h_A.
The polynomial row gives E0 a SIMPLE zero there, k0!=m. No cyclic degree
m is substituted for the full characteristic stabilizer

    k=gcd(d,{j>1-d:c_j!=0}), m|k|g, l=k/m.

## 1. Actual finite terminal facet: retain BOTH coefficient cases

The frozen COMPLETE facet theorem (sections1-3 independently read) identifies L=[y^(B+1)]Z for the ACTUAL terminal
polynomial key Z. Its canonical negative-P digit deletions have y degree
at most B and therefore cannot alter L. This is a finite-polynomial result;
no formal double-carrier series is evaluated at finite x.

If c!=0, let S_> be its complete sum of leading difference exponents,
T=S_>-d. Then B+1=k(T+1), final stabilizer1, and

    L=gamma A0^(lT) R,
    R=E0^k-c^k A0^l
      =product_(zeta^l=1) R_zeta,
    R_zeta=E0^m-zeta c^m A0, gamma!=0.              (1)

T is strictly positive. Independently, among d/k distinct conjugates
there are (d-g)/k top-e differences; the remaining g/k-1 have exponents
at least2-d. Thus

    T >= [g^2(s(r-1)-r)+2(g-k)]/k >0.

This verifies the positive prefactor at EVERY A-root without assuming
that all conjugate differences have positive exponents.

If c=0, the terminal stabilizer remains k and the actual formula is

    L=gamma E0 a^B.                                (2)

It is NOT E0^k times the prefactor in (1). Degree comparison in the row
forces deg E0=1, m=1 and

    A=(x-alpha)^(gp), a=(x-alpha)^p,
    E0=c0/(1-p)*(x-alpha).

Hence (2) is a nonzero constant times (x-alpha)^(pB+1).

## 2. EVERY root when c!=0, including all nonroot phase blocks

Here deg E0=p and its leading coefficient equals c. At an A-root alpha,
E0^m has order m and A0 has order k0. Since k0!=m, no leading cancellation
is possible in ANY block. Consequently

    ord_alpha R_zeta=min(m,k0),
    ord_alpha L=l[T k0+min(m,k0)]>0.                (3)

At a root of E0 outside A, R_zeta is NONZERO. At any other finite point
with A!=0 and R_zeta=0, differentiate and use the complete source row:

    R_zeta'=m E0^(m-1)[E0'-(A0'/(mA0))E0]
            =m c0 E0^(m-1)!=0.                    (4)

Thus ALL outside-A roots are simple. Distinct blocks cannot share any
such root, since their difference is a nonzero constant times A0.

Put M=sum_(k0>m)(k0-m), retaining EVERY positive-multiplicity A-root.
The distinguished block zeta=1 loses EXACTLY p-1 top degrees. Indeed
b=c-c0/(p-1)*x^(1-p)+O(x^-p), with nonzero first coefficient. Hence

    deg R_1=(m-1)p+1,
    deg R_zeta=mp for zeta!=1.

Their common finite A-root order sum is sum min(m,k0)=mp-M. Therefore

    # outside-A roots of R_1 = M-p+1,
    # outside-A roots of each OTHER block = M,
    # outside-A roots of FULL L = lM-p+1.           (5)

All counts are distinct simple roots over C, not branch-place counts.
The familiar M>=p-1 follows; the NEW full-phase excess cannot be omitted.
For l>1 the lower bound is (l-1)(p-1), even if M=p-1 is sharp.

To count only finite NONZERO residues, subtract epsilon0, where epsilon0=1
exactly when A(0)!=0 and R(0)=0; otherwise epsilon0=0. At most one root
is removed because the full outside-A root set is simple and disjoint.
Every A-root alpha!=0 remains in (3), irrespective of this subtraction.

## 3. Exact global gcd/resultant and complete facet-exclusion criterion

For c!=0 the full gcd with the complete leading P_y row is

    gcd(L,A^r) ~ product_(A(alpha)=0)
       (x-alpha)^min(r h_A k0, l[T k0+min(m,k0)]).   (6)

Outside-A roots are invisible to this gcd, because A^r is a unit there.
The resultant Res(A,L) vanishes: EVERY A-root is a facet root. Removing
only (6) can even leave residual A-root powers; no cancellation order may
be silently replaced by a support label. For c=0 the single gcd exponent
is min(rgp,pB+1), and there are no outside-A roots.

A terminal facet excludes ALL finite nonzero x residues by itself exactly
when its nonzero polynomial L has no C* root, equivalently L is a monomial.
The COMPLETE root ledger proves the following exact criterion:

    L has no C* root
    iff A=x^(gp) AND (c=0 OR k=1).                  (7)

Proof. Every A-root is a root of L, so absence of C* roots forces A=x^gp.
Then m=1,M=p-1. If c=0, (2) is monomial. If c!=0, (5) gives
(k-1)(p-1) outside-A roots, all nonzero since A(0)=0; these disappear
exactly when k=1. In that case E0-c a=c0/(1-p)*x, so (1) is monomial.
No source theorem here forces the right side of (7).

## 4. Exact weaker-row control and its LOST actual-source premise

For EVERY p>=2, take g=3 and

    A=x^(2p+1)(x^(p-1)-1),
    E0=lambda*(x^p-x), lambda=-kappa/[2r(p-1)].

Its row constant is c0=-kappa/(3r), m=3, and c=lambda. The distinguished
norm is exactly

    R_1=lambda^3*x^3*(x^(p-1)-1)*(1-2*x^(p-1)).

The p-1 roots x^(p-1)=1/2 are simple NONZERO roots outside A. This is an
unbounded structural control against an A-roots-only norm inference,
not a full Keller pair or source counterexample. Its lost premise is the
remaining finite coupled P,Q polynomial rows and J=kappa on the plane.
The minimal cyclic edge curve has three unramified infinity points and

    2 genus-2=2p-5-gcd(3,2p+1).

Thus genus is not assumed zero; it is unbounded. The computation retains
all finite root ramification and all infinity points. At p=3 independent
symbolic differentiation returned row constant4/3 before scaling and
R_1 proportional to x^3(x^2-1)(1-2x^2), with the two outside roots intact.

## 5. First missing bridge: roots, key branches and ordinary-target places

This ledger characterizes ACTUAL source-produced terminal FACET ROOTS,
conditional only on the frozen upstream terminal theorem. It does not
identify them with extensions of the chosen ordinary-target valuation.
A global gcd with A^r supplies no such identification or universal exclusion.

At an outside-A simple L-root alpha, the ACTUAL finite key polynomial
Y^(B+1)Z(x,1/Y) has nonzero x derivative at(alpha,0). Formal implicit
function theory supplies a unique TERMINAL-KEY-CURVE branch x(Y)=alpha+
O(Y), y=Y^-1. This proves only that key-curve statement; it does not impose
all other key initials or the selected target valuation. P,Q have their
uncancelled leading poles d,e there, and the actual target carrier still
needs verification before any marked budget transfer.

At an A-root every possible mixed cancellation must remain. For a local
branch x-alpha~t^n,y~t^-ell, the full P row j has value
n*ord_alpha(P_j)-j*ell; P_y has value n*ord_alpha(P_j)-(j-1)*ell.
The minimum can change rows and can tie. The same applies to EVERY Q row
and every scalar/terminal key. Leading A^r alone never resolves these ties.
The common discrepancy's first y strip even has a pole at such roots;
it cannot be substituted into a mixed branch as a globally regular unit.

FIRST GAP: turn the two complete root families into the honest same-source
ordinary-target extension ledger and constrain their total marked ef.
All x-unit/y-pole centers, including nonzero A-roots and outside-A norm
roots from EVERY phase block, remain eligible until that joint lift is
proved or excluded. The x-strict/y-WEAK support is never strengthened to
y-strict support. No finite cutoff, genus restriction, synthetic source,
conductor allocation or universal inverse claim is made.
