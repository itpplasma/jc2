# Independent q=1 endpoint and full-tail review

2 October 2026. Reviewer distinct from both candidate authors.
Public job `B0/whole-source-completion-sol-20261002/q1-fullpair-endpoint`;
consumer `B0_NEW_GLOBAL_INPUT`. Controller owns integration and promotion.

**Verdict: ACCEPT both packets at their explicitly limited scopes.**
No substantive invalid bridge appears in either frozen claim. The scalar
endpoint is genuine narrowing; the rational model and mutations are scoped
no-gos; the conditional tail lemma is correct. The raw finite recurrence
is equivalent to the original Jacobian identity and is not a new
full-source contradiction. No mu=1 or whole-source exclusion is accepted.

## Exact freeze and inputs

Reviewer HEAD: `71ee03fef92c6170a1cfb046ac8cf2dbf0798586`.
Full staged-plus-unstaged binary HEAD diff SHA256:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Copies of every read candidate, source adapter, source audit, rules,
contract, public job and complete HEAD patch are preserved at
`/var/folders/l3/rxm2y4_d3gq1p8kqg20nlz340000gn/T/jc2-q1-fullpair-review-o5vv2lh4/`.
The exact manifest is `freeze.json`.

Reviewed candidate SHA256:

- `sol-20261002-q1-endpoint-continuation.md`:
  `81a6aa7dbd5bbc67000f59899d6dca3921570553915220a67009ebde99dd0c26`.
- `sol-20261002-q1-finite-recurrence-continuation.md`:
  `c185b0aca5cb15104b8c577229c6ae4edc5066ed9157079f7646adce22392201`.
- Accepted `sol-source-adapter.md`:
  `6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4`.
- Accepted `sol-source-audit.md`:
  `d8014f429b44ec7b6b3e8d570d5c90f05b775355b357a570ad83dfa5557e3152`.
- New exact public job output:
  `0334a140ea7fb76185329a85c2db72eb47ac54295417da1c55c0df522cf7eba2`.

The author inputs were frozen earlier at
`a85f42fba21617d29fa86724766b9cb65f26665a`. The endpoint author had an
empty HEAD diff; its preserved patch was checked and copied. The recurrence
author had full HEAD diff SHA256
`e5de5a6a42819fb57ba2a667b210a5913abbb87c391ff2d64f28d3eb3c8050c1`;
its original manifest was copied with SHA256
`40316d3aed5ee55b4888777833644eb351386da793bdb8b7fb3da5820565f439`.
These distinct concurrent freezes are retained, not conflated. Candidate
and adapter bytes match the specified hashes at the reviewer freeze.

## 1. Source endpoint and full scalar phase field

The source is ONE actual Keller pair with full closed q=1 rectangles,
`d=rg,e=sg,g>=3,p>=2`, coprime `1<r<s`, nonzero kappa, and every
edge root retained. The accepted residue supplies

    g*A*B'-A'*B=-(g*kappa/d)*A,
    deg A=gp, a^g=A, a~x^p,
    c_(1-d)=lim B/a.

Independently, at a root alpha of A of multiplicity k, comparison of
orders forces B to have a simple zero and k!=g. Its derivative is
`-g*kappa/[d*(g-k)]`. At least two distinct A-roots therefore force
`deg B>=2`. If n=deg B differs from p, the highest coefficient of
the left side is `g*(n-p)*lc(B)` at degree `gp+n-1>gp`, impossible.
Thus n=p, the critical constant is lc(B)!=0, the actual minimum Phi
exponent is 1-d, and `h=gcd(d,supp Phi)=1`.

In the ONE-VARIABLE cyclic extension `C(T)/C(T^d)`, a phase fixes Phi
exactly when it fixes every supported monomial. Its stabilizer order is
h, hence `C(T^d,Phi(T))=C(T)` when h=1. All d scalar conjugates are
distinct. Nonzero critical coefficients remain nonzero under every root
phase. This neither identifies the edge Kummer degree with d nor
identifies the scalar field with `C(P,Q)` or `C(x,y)`.

## 2. Independent full-J localized control

For `B'-(A'/gA)B=-kappa/d`, direct differentiation of

    P=A^r*y^d,
    Q=beta*A^s*y^e+(B/A^r)*y^(1-d)

gives zero determinant for the leading Q term and

    J(P,Q)=r*(A'/A)*B-d*B'=kappa.

This is a full rational identity on the stated localization, not merely
one compatible edge row. With rho=a*y, Phi=beta*T^e+lc(B)*T^(1-d),
the exact difference is

    delta=(lc(B)*a-B)/A^r * y^(1-d).

Integrating `b'=-kappa/(d*a)` at the chosen infinity branch gives
`b=lc(B)+kappa/[d*(p-1)]*x^(1-p)+O(x^-p)` and therefore
`lc(B)*a-B=-kappa/[d*(p-1)]*x+O(1)`. Thus the entire discrepancy
has the repaired gap, with G=0 and the asserted S0 constant term.
The pure-X f and generally nonconstant S0 are correctly retained.

The uniform family is verified symbolically: for

    A=x^(g+p-1)*(x^(p-1)-1)^(g-1),
    B=-kappa/[r*(p-1)]*(x^p-x),

`deg A=gp` and logarithmic differentiation gives
`B'-(A'/gA)B=-kappa/(rg)=-kappa/d`. There are p distinct roots.
The nonzero roots have multiplicity g-1, so their multiplicities together
with g have gcd one; the minimal edge degree is indeed g.
At r=2,g=3,p=2, B/A^r is exactly
`-kappa/[2*x^7*(x-1)^3]`, agreeing with the supplied calibration.

The nonzero y^(1-d) coefficient fails polynomiality at y=0. At each
A-root of multiplicity k its x-pole order is rk-1>0; no regular leading
term cancels it. This is an explicit rational full-J control, not an
actual polynomial source. It refutes only loss of finite extension
conditions during compression.

## 3. Complete finite rows and conditional tail closure

Independently expand `P=sum p_i*y^i`, `Q=sum q_l*y^l`. The coefficient
of y^k in the determinant is

    sum_(i+l=k+1)(l*p_i'*q_l-i*p_i*q_l').

At k=d+j-1, separating i=d,l=j gives exactly the candidate's REC,
including its sign. For j>=0 its right side has no kappa term.
The d-1 coefficients k=0,...,d-2 are exactly END. Together they exhaust
the determinant, so their equivalence is valid. Root divisibilities of
R_j follow from orders rm-1, or rm at j=0. Each of the four asserted
unit ideals follows directly from `p_0'*q_1-p_1*q_0'=kappa`.

For the downward stream the inhomogeneous term is at j=1-d with sign
minus kappa, as stated. If q_-1 through q_(1-d) vanish, at j=-d the
only possible nonnegative forcing has i=l=0, whose coefficient is zero.
Below that slot all forcing uses previously vanishing negative entries.
A nonzero homogeneous solution is a scalar multiple of a^j; at an
A-root its order is jm/g<0 for j<0. Such a solution cannot be a
polynomial in x. The induction is therefore correct WHEN every formal
stream coefficient is assumed polynomial. The rational homogeneous
mode a^-d=A^-r survives every minimal edge degree and is not removed
by characters. This locates precisely the indispensable hypothesis.

## 4. Arbitrarily deep mutations and first unsupported transfer

For ANY actual source, `Q_lambda=Q+lambda/P^N`, N>=1, lambda!=0,
has the same full rational Jacobian because the added function depends
only on P. Its first new original-y coefficient is at -Nd, equal to
`lambda*A^(-rN)`. It lies below the finite Phi cutoff and preserves
the critical residue, S0 and every edge phase. More explicitly,

    G_lambda=G-lambda*X^((N-1)*dp)*Y^((N-1)*d)/f^N.

The quotient numerator `P^N*Q+lambda` is not divisible by P, so this
is rational and fails polynomial extension. Taking N arbitrarily large
defeats a criterion consisting only of a fixed number of preceding tail
slots. It does not defeat a theorem that also derives EVERY coefficient's
polynomiality or proves some further source restriction.

No first invalid bridge is found in the scoped claims. The first
UNSUPPORTED transfer would replace actual full polynomial extension by
the compressed gap, h=1, and finitely many vanishing tail slots, or infer
mu=1 from the scalar field statement. The exact residual is a new
incompatibility or inequality using unrestricted lower original rows
and the complete polynomial extension condition. Neither packet supplies
that producer, the marked B0 conductor sign, or lawful terminal descent.

No child, shared-state edit, commit, push, host, cluster or literature
operation occurred. Verification was an independent algebraic derivation;
no repository-shape check is presented as a behavioral test.
