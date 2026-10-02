# Whole q=1 finite-Phi monic key algebra

2 October 2026. Consumer `B0_NEW_GLOBAL_INPUT`. Actual-source theorem
candidate; independent review and controller promotion required.

## Quantified statement and source adapter

Fix ONE actual polynomial Keller pair `P,Q in S=C[x,y]`,
`J(P,Q)=kappa!=0`, with complete closed rectangle corners
`(rgp,rg),(sgp,sg)`, `p>=2,g>=3`, `gcd(r,s)=1`, `1<r<s`.
Put `R=C[P,Q]`, `K=Frac(R)`, `L=C(x,y)`, `mu=[L:K]`.
Use only the admitted source y translation. Set

    d=rg, e=sg, M=x^p*y, D=p+1>2, X=x^-1,Y=y^-1.

The reviewed q=1 source adapter and its independent audit give, on the
SAME actual pair in `B=C[[X,Y]][X^-1,Y^-1]`,

    P=rho^d, rho=M*f^(1/d), f in 1+X*C[X,Y],
    Phi(T)=sum_(j=1-d)^e c_j*T^j, c_e=beta!=0,
    Q=Phi(rho)-delta,
    delta=C*xy*rho^-d*(1+X*H),
    C=-kappa/[d*(p-1)]!=0, H in C[[X,Y]].        (1)

Indeed the adapter's normalized boundary is `S0(X)+XYG`, with
`S0(0)=C`; multiplying this boundary by f rewrites its `M^-d`
form exactly as (1). No boundary is replaced by a constant. The complete
edge polynomial A, all of its roots, and every root phase remain those
of the actual source adapter; rho is NOT asserted to belong to L.

For the finite characteristic chain defined below there are actual target
polynomials `G_1=Q,G_2,...,G_m,Z in R`, monic in Q, with

    deg_Q G_i=d/h_(i-1), in_deg(G_i)=alpha_i*M^nu_i,
    deg_Q Z=d/h, in_deg(Z)=alpha_Z*xy*M^B,
    B=sum_i(n_i-1)*nu_i-d>0, alpha_i*alpha_Z!=0. (2)

Their unique polynomial canonical basis is

    P^k*prod_i G_i^b_i*Z^l,
    k,l>=0, 0<=b_i<n_i.                        (3)

Consequently the EXACT embedded ordinary-degree initial algebra is

    gr R=C[M^d,M^nu_1,...,M^nu_m,xy*M^B],
    Frac(gr R)=C(M^h,xy),
    e_0*f_0=h*(p-1), mu>=h*(p-1).             (4)

Here `h=gcd(d,{j:c_j!=0})` is retained explicitly; no h=1 or N=1
premise is introduced. This covers every finite Phi of the actual q=1
adapter, with unrestricted coefficients and no polynomial degree bound.

Before: the complete q=1 source had the repaired common gap, but the
key algebra had only been proved with q>=2 strict support. After: (2)--(4)
give a finite source-produced monic completion on the whole q=1 domain.
Only ordinary degree is used. No strict-double-support, unit-edge
exclusion, properness, degree-lowering Keller substitution, or inverse
conclusion is part of this theorem.

## Finite characteristic chain and positive semigroup

Initialize

    j_1=e, h_0=d, h_1=g, n_1=r, nu_1=e.

If there is a support exponent below the last characteristic exponent
not divisible by h_(i-1), let j_i be the largest one and define

    h_i=gcd(h_(i-1),j_i), n_i=h_(i-1)/h_i,
    S_(i-1)=sum_(l<i)(n_l-1)*nu_l,
    nu_i=S_(i-1)+j_i.                          (5)

Otherwise stop. Each later step strictly decreases the positive divisor
h_(i-1) of g, by a factor at least two. There are at most
`floor(log_2 g)` steps after stage one. This termination is independent
of the number of resonant coefficients; ALL such coefficients are kept
in the Laurent relations below. At termination `h=h_m` is precisely
the gcd in (4).

Let `Gamma_i=<d,nu_1,...,nu_i>` in its value group h_i Z. Its conductor
is the least multiple c_i of h_i above which every multiple of h_i
belongs to Gamma_i. Initially

    c_1=(r-1)*e-d+g=g*(rs-r-s+1)>=2g.

Inductively assume `c_(i-1)=S_(i-1)-d+h_(i-1)>=2h_(i-1)`.
The SOURCE cutoff j_i>=1-d implies

    nu_i>=c_(i-1)-h_(i-1)+1>h_(i-1),
    n_i*nu_i>=2*(c_(i-1)-h_(i-1)+1)>c_(i-1). (6)

The last value is a multiple of h_(i-1), hence belongs to the preceding
semigroup with NONNEGATIVE coefficients. Thus every multiple of nu_i
reduces to a digit `0<=b_i<n_i` and older nonnegative generators.
Successive congruences modulo h_(i-1), then h_(i-2), and so on show the
digit sums `sum_(l<=i)b_l*nu_l` have distinct residues modulo d.
Indeed `gcd(h_(i-1),nu_i)=h_i`, since S_(i-1) is divisible by h_(i-1).

Every semigroup value has a unique such digit sum plus a nonnegative
multiple of d. Therefore these sums are its Apéry representatives;
their maximum is S_i. This proves

    c_i=S_i-d+h_i.                             (7)

All old generators exceed h_i; the new one exceeds h_(i-1)>=h_i by
(6). The normalized numerical semigroup consequently omits 1 and has
conductor at least 2. Hence c_i>=2h_i, closing the induction.
In particular `B=S_m-d=c_m-h>=h>0` and h divides B.

## Monic Laurent relations and source polynomialization

Use ordinary total degree on B: each normalized unit in 1+X*C[[X,Y]]
has leading form 1, and every other term lowers degree by AT LEAST ONE.
Thus `rho^j` has degree jD and leading form M^j for every integer j.
By (1), delta has degree 2-dD and leading form C*xy*M^-d. For every
retained exponent j>=1-d,

    deg(rho^j)-deg(delta)=(d+j)*D-2>=D-2=p-1>0. (8)

This strict inequality replaces the stronger q>=2 support estimate.

Suppose keys through i-1 are constructed. Retain EVERY support term
of Phi strictly above j_i and denote this truncation Phi_<i. Its
stabilizer in mu_d is mu_(h_(i-1)). Its monic minimal Laurent relation is

    A_i(P,Q)=prod_(omega in mu_d/mu_(h_(i-1)))
                  (Q-Phi_<i(omega*t)), t^d=P.  (9)

Invariance gives coefficients in C[P,P^-1]. Its Q-degree is
`q_i=d/h_(i-1)`. The product of the nonmatching conjugate differences
has leading scalar exponent S_(i-1). For completeness, initially its
sum is (r-1)e. When a characteristic drops h by n, each old separated
conjugate has n copies and n-1 new ones first differ at exponent j.
The new sum is `n*S_old+(n-1)*j=S_old+(n-1)*nu_new`, exactly (5).
Resonant terms do not change a first-separation exponent.

At the full Phi, the matching factor in (9) has leading term
`c_(j_i)*t^j_i`; the others have their first nonzero differences above
j_i. Evaluation thus has scalar leading exponent S_(i-1)+j_i=nu_i,
with a nonzero coefficient. For the ACTUAL Q, replacing a factor by
-delta strictly lowers degree by (8). The matching replacement has
degree `(S_(i-1)-d)D+2<nu_i*D`; all other replacements are lower.
The normalized-root corrections also lower degree by at least one.
Hence A_i(P,Q) has actual leading form a nonzero scalar times M^nu_i.

The prior monic digit keys give a triangular Q-basis below degree q_i:

    B_b=prod_(l<i)G_l^b_l, 0<=b_l<n_l,
    A_i=Q^q_i+sum_b a_b(P)*B_b, a_b in C[P,P^-1]. (10)

Their mixed-radix Q-degrees are exactly 0,...,q_i-1, so this expansion
requires no division except by the monic leading coefficients. Discard
ONLY negative P powers in a_b and call the resulting polynomial G_i.
Every discarded term P^-a B_b, a>=1, has actual source degree at most

    (sum_(l<i)b_l*nu_l-d)D <= (S_(i-1)-d)D
        <nu_i*D.                              (11)

This uses the already produced scalar key leading forms. The discarded
terms cannot affect the leading form, so G_i satisfies (2). This is
polynomialization in the canonical key basis; raw-Q Laurent coefficient
truncation is not assumed to work.

For the terminal key use FULL Phi in (9), now with stabilizer mu_h and
Q-degree d/h. The matching factor is exactly -delta, and every other
factor differs at a retained exponent strictly above delta by (8).
Its evaluation therefore has leading form

    nonzero scalar * xy*M^(S_m-d)=alpha_Z*xy*M^B. (12)

Every additional delta replacement or root-unit correction lowers degree.
Expand in the FULL digit-key basis and discard negative P powers.
Their degrees are at most BD by (11), while (12) has degree BD+2.
The resulting Z is an actual target polynomial, monic of Q-degree d/h,
with the exact leading form asserted in (2). No root-cover polynomial
or formal relation has replaced either original Keller output.

## Complete initial algebra and the one infinity extension

Algebraic independence of P,Q follows from their nonzero Jacobian.
Monic division by Z gives R a unique expansion over C[P,Z] with
Q-degrees 0,...,d/h-1. The monic digit keys are a triangular change
of this basis, proving existence and uniqueness of (3). Their initials are

    nonzero scalar * M^(dk+sum_i b_i*nu_i+B*l)*(xy)^l. (13)

All exponent pairs in (13) are distinct. Since p>1, their difference
between x- and y-exponents first determines the scalar exponent; either
coordinate then determines l. Successive congruences modulo the prior
h_i determine the digits b_m,...,b_1, and finally k. Thus NO finite
canonical polynomial expansion has hidden cancellation of its maximal
degree initials. This proves the complete gr R equality in (4).
The scalar exponents have gcd h, and h divides B; taking homogeneous
fractions consequently gives exactly C(M^h,xy).

Let v=-deg be ordinary infinity on L, with residue field C(x/y), and
let G_0=gcd(hD,2). Initial degrees in (13) generate exactly G_0 Z:
the scalar degrees generate hD Z and the terminal degree is BD+2.
Hence the ramification index of this extension over v|K is e_0=G_0.
The degree-zero fraction field of gr R, realized by leading fractions
of actual elements of K, is

    C((M^h)^(2/G_0)/(xy)^(hD/G_0))
       =C((x/y)^(h*(p-1)/G_0)).               (14)

Thus f_0=h(p-1)/G_0 and e_0*f_0=h(p-1). The valuation fundamental
inequality supplies ONLY mu>=h(p-1). It does not bound contributions
of other extensions, assert a finite graded extension, or prove properness.

The first remaining global gap is controlling the other extensions or
constructing a legal decreasing Keller pair. This theorem supplies neither
marked conductor allocation nor any of the four polynomial inverse
identities. It does not assert q>=2 strict support or unit-edge exclusion.

## Frozen proof inputs

The exact base, full `git diff --binary HEAD`, all consulted input hashes,
copies of consulted untracked inputs, and exact candidate bytes are frozen
in `/tmp/jc2-sol-q1-key-algebra-20261002/freeze.json` and sibling files.
The source premises are the frozen q=1 adapter SHA256
`6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4`
and its independent source audit. The previous general-N key proof is an
input architecture, not an imported q=1 support theorem.
No finite search, degree/support bound, branch deletion, N=1 reduction,
child, shared-state edit, commit, push, host or cluster work was used.
Every response and tool call is bounded by 300 lines / roughly 8k tokens.
