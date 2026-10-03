# Exact target-centre transport and invariant characteristic flags

2026-10-03. AUTHOR PROOF; fresh independent mathematical review NOT RUN.
Read base: `26c3682f2c71ec08bcfe08eae85e6bbc91eb9932`.
Consumer: B0_NEW_GLOBAL_INPUT; structural extraction, not a terminal proof.

## 0. Quantified gain and nonclaim

This packet proves an exact all-N target-translation law on the admitted common-gap source. Every characteristic gcd-breaking exponent and its coefficient, including the precritical flag, is invariant, although the largest correction parameter N can change. The function N on the entire target-centre plane has at most three explicit strata. All centres with N<d lie in one explicitly determined point; there need not be any such centre.

These are strata of CENTRES OF ONE SOURCE, not a finite classification of polynomial sources. On an actual source, translations preserve the literal rings R,S,A, the boundary ideal I, T, IT and mu. The distinguished centre is not proved to contain all mu retained sheets. No vanishing theorem, low-N selector, source exclusion or inverse is claimed. The coefficient/flag theorem does not depend on the pending N=1, N=2 or coordinate-infinity author packets.

## 1. Unchanged source and actual coefficient carrier

Fix ONE admitted polynomial Keller source P,Q in S=C[x,y], J(P,Q)=kappa!=0. Use its common root and complete gap:

    d=rg, e=sg, 1<r<s, gcd(r,s)=1,
    p>q>=1, gcd(p,q)=1, X=1/x, Y=1/y, M=x^p y^q,
    P=rho^d, rho=M*f^(1/d), f in 1+(X,Y)C[[X,Y]],
    Q=Phi(rho)-delta,
    Phi(T)=sum_(j=1-d)^e c_j*T^j, c_e=beta!=0,
    delta in X^(dp-1)Y^(dq-1) C[[X,Y]].                 (1)

For q=1 retain the reviewed one-sided unit f in 1+X C[[X,Y]], not an unsupported strict-double-support condition. Stronger original unit/gap properties for q>=2 are also preserved below. The root is an injective coefficient carrier, not a polynomial source coordinate or a series to evaluate at an omitted valuation.

The q=1 source is the pinned `research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md` and `sol-source-audit.md`, registered as B0_Q1_COMMON_SOURCE_GAP. For q>=2 use the precise common-gap premises upstream of B0_GENERAL_PHI_EXACT_INITIAL_RING. The purely finite-coefficient theorem applies to every 2<=d<e and every Phi with the stated support; its source application requires (1).

Parameterize target translations by c=(a,b): P_c=P-a, Q_c=Q-b. No unrecorded source change or generic recentering is made.

## 2. Exact coefficient transport and cutoff uniqueness

Choose rho_c=(P-a)^(1/d) with the SAME leading monomial M. Then

    rho=(rho_c^d+a)^(1/d)
        =rho_c*(1+a*rho_c^(-d))^(1/d).                 (2)

This binomial series is legitimate since rho_c^(-d) lies in X^(dp)Y^(dq) times a unit. Let tau_(a,b)Phi be the part of Phi((T^d+a)^(1/d))-b with exponents at least 1-d. Its coefficients are exactly

    c_j(a,b)=sum_(ell>=0, j+ell*d<=e)
                 c_(j+ell*d)*binom((j+ell*d)/d,ell)*a^ell
             - b*[j=0],                              (3)

where absent coefficients are zero. This is a finite sum. Every contribution stays in the same residue class modulo d. Fractional binomial coefficients are essential.

Every discarded exponent is <=-d. On substituting rho_c, the discarded tail L is in X^(dp)Y^(dq)C[[X,Y]], strictly within the gap in (1). Hence

    Q_c=Phi_c(rho_c)-delta_c, delta_c=delta-L.          (4)

The original gap and its leading coefficient survive. For q=1, subtracting a changes f by -a X^(dp)Y^d and preserves the one-sided unit. The analogous strict support for q>=2 also survives. No missing valuation has been selected or evaluated.

The finite Phi at this cutoff is unique. If two candidates differed, their largest differing exponent j>=1-d would give the uncancelled leading monomial M^j. Its X exponent is -pj<=p(d-1)<dp-1 because p>=2, so the difference cannot lie in the required gap. Formula (3) therefore transports the actual source expansion, not an arbitrary surrogate.

Terms already below the cutoff can only move to lower exponents under another translation. Thus truncation commutes with the group law:

    tau_(a',b') tau_(a,b)=tau_(a+a',b+b'),
    tau_(-a,-b) tau_(a,b)=identity.                   (5)

This finite coefficient action is exact; it is not a finite-prefix test asserted to decide polynomial source existence.

## 3. The source ramification object is unchanged

Inside the original source, C[P-a,Q-b]=C[P,Q]=R. Therefore K,L,mu and the integral closure A of R in L are identical, as are Spec(S) inside Spec(A) and its radical omitted-boundary ideal I. All partial derivatives of P,Q are unchanged, so D_P,D_Q are unchanged. Consequently

    T=(I+A D_P(I)+A D_Q(I))/I, M_ram=IT               (6)

are identical modules, not just modules with the same local lengths. This uses their definitions, not the pending purity/length adapter. All actual missing-prime and residue markings persist.

Constant shifts preserve total and rectangular leading degrees and have polynomial inverses. Noninvertibility is preserved. If G_c is an inverse of the centred map, G(u,v)=G_c(u-a,v-b) inverts the original map in BOTH orders; conversely G_c(u,v)=G(u+a,v+b).

The weighted Euler field DOES change:

    E_c=d(P-a)D_P+e(Q-b)D_Q=E_0-daD_P-ebD_Q.           (7)

The centre-dependent Euler field and N must not be identified with the centre-independent ramification module.

## 4. Invariant full and precritical characteristic flags

Start with h_0=d. At each step choose the largest nonzero support exponent j_i not divisible by h_i, record c_(j_i), and set h_(i+1)=gcd(h_i,j_i). Stop when the entire remaining support is divisible by the current gcd. This is the gcd-breaking flag, not the list of all nonzero terms.

THEOREM. Every triple (j_i,c_(j_i),h_(i+1)) is invariant under every target translation. The same holds after restricting the support to j>1-d, giving the precritical flag.

Proof. Suppose the current gcd h, which divides d, is unchanged. All nonzero coefficients above the next breaking exponent j are divisible by h. Any additional contribution to c_j(a,b) could only come from j+ell*d, ell>0, also not divisible by h. There is no such higher nonzero coefficient by the choice of j. Thus c_j(a,b)=c_j. No new higher breaking exponent can appear for the same reason. The added constant has exponent zero, divisible by h. Induction proves the statement. When there is no next breaking exponent, (3) preserves divisibility of every support exponent by h. Restricting to the precritical range does not alter this proof. QED.

In particular h=gcd(d,supp Phi) and k=gcd(d,{j>1-d:c_j!=0}) are invariant, with gcd(d,empty set)=d. A finite flag on each individual source is not a uniform bound on its length as d varies. A target-translation descent that strictly decreases this flag is unavailable: the flag is invariant.

## 5. Distinguished centre and complete centre stratification

Use the cutoff-compatible support statistic

    N_c=max({1} union {d+j:j<e,c_j(a,b)!=0}).           (8)

With a subleading term this is the N of the source packets. The value 1 also covers empty subleading support. It is not g, mu or the number of characteristic steps.

Formula (3) gives

    c_j(a,b)=c_j                         for e-d<j<=e,
    c_(e-d)(a,b)=c_(e-d)+(e/d)*beta*a,
    c_0(a,b)=sum_(ell>=0,ell*d<=e)c_(ell*d)*a^ell-b.   (9)

Since e-d>0 and beta!=0, precisely one point c_*=(a_*,b_*) kills both c_(e-d) and c_0:

    a_*=-d*c_(e-d)/(e*beta),
    b_*=sum_(ell>=0,ell*d<=e)c_(ell*d)*a_*^ell.        (10)

It is equivariant: replacing Phi by tau_(a,b)Phi replaces c_* by (a_*-a,b_*-b).

The following alternatives exhaust the ENTIRE centre plane.

A. If some c_j!=0 with e-d<j<e, let j_top be the largest. Then N_c=d+j_top>e for EVERY centre.

B. Otherwise N_c=e outside the line a=a_*. On this line all positive-exponent coefficients are fixed independently of b. If any positive subleading coefficient remains, with largest exponent j_+, then N_c=d+j_+ on the entire line, and d<N_c<e.

C. Otherwise N_c=e outside a=a_*; N_c=d on that line away from c_*; and N_c=N_*<d at c_* (possibly N_*=1).

Proof. First (9) fixes all exponents above e-d, then identifies the unique cancellation of e-d. On that line only c_0 depends on b. If no positive subleading coefficient remains, the constant is largest except at c_*, where every remaining subleading exponent is negative. This proves each case and exhaustiveness. QED.

In particular

    {c:N_c<d} is empty or {c_*},
    N_c>=e on a nonempty Zariski-open set of centres. (11)

This is a finite stratification of centres of ONE SOURCE, not a finite terminal classification of all sources. N and d,e remain unbounded across sources. The value c_* is not proved to lie in a full retained fibre.

## 6. Wronskian adapter and exact fibre guard

For q=1 let W_c=d(P-a)Q_y-e(Q-b)P_y. On S, without a formal substitution,

    W_c=W_0-daQ_y+ebP_y.                              (12)

Using (4) cancels exactly the top beta*rho_c^e term and gives

    W_c=sum_(j<e)d(j-e)c_j(a,b)rho_c^(d+j-1)(rho_c)_y
         +de*rho_c^(d-1)(rho_c)_y delta_c
         -d*rho_c^d(delta_c)_y.                       (13)

The discrepancy terms have y-degree at most zero. If N_c>=2, the unique largest correction has y-degree N_c-1 and nonzero coefficient. Hence

    deg_y W_c=N_c-1 for N_c>=2;
    deg_y W_c<=0 for N_c=1.                           (14)

This all-N identity does not consume the pending low-degree inverse results. For q>=2 a nonzero largest correction instead has degree q*N_c-1, while the discrepancy terms still have degree at most zero. Projectability does not transfer from q=1 to q>1.

For d>=3, any N=2 centre is necessarily c_*. More generally every N<d argument concerns only that possible distinguished centre. Minimum RNS counterexamples have d=rg>=6. A generic full retained centre can be chosen in the open N>=e locus, but that is a HIGH-N entrance, not a low-N selector.

This does NOT refute the N=2 bound at its original full centre: a hypothetical source could in principle have both N=2 at c_* and all mu sheets retained there. The invalid inference is that generic recentering automatically supplies BOTH conditions. The exact centre and its fibre must be checked separately.

## 7. Uniform controls and the unsupported completion

For the FORMAL family d=8,e=12, Phi=T^12+uT^(-6)+vT^(-7), u*v!=0, the distinguished centre is (0,0). N equals 12 for a!=0, 8 for a=0,b!=0, and 2 at (0,0). The invariant full flag is 8->4->2->1 at exponents 12,-6,-7 with coefficients 1,u,v. The precritical flag stops at 2. These are coefficient controls, NOT actual Keller sources.

For the formal family Phi=T^12+T^11+T^(-7), exponent 11 is invariant and N=19 at every centre. This defeats automatic translation-to-low-N at the coefficient level; full polynomial Kellerness is not established for this freely assigned Phi, so it is not an all-hypotheses counterexample to a new source theorem.

The attempted completion 'choose a full retained centre, apply N=2, eliminate IT' therefore lacks a source-valid low-N selector AND a proof that its distinguished centre is full. Translations supply neither. This packet resolves the all-N transport question, not those premises.

The separate projection-linear Euler investigation did not yield an unrestricted upper bound. No general Riccati/Lienard theorem is imported: the natural substitutions introduce an algebraic coefficient curve and do not preserve the polynomial-plane hypotheses. This is a scope limitation, not a claimed comprehensive no-go.

## 8. Disposition and checks

Keep the universal IT=0 / R_fin<=0 route. Refine structural extraction to the centre-invariant characteristic data and full-fibre marking at c_*, rather than raw N alone. A next source theorem must restrict those data, provide a different lawful reduction, or force IT=0. Target translations cannot decrease the characteristic flag.

No uniform ramification bound, source-exhaustive finite list, new inverse or IT vanishing was established. All existing author packets and this new result retain their independent-review requirements.

`transport.py` implements (3). `verify.py` checks an independently implemented triangular Lie exponential, the group/inverse laws, full/precritical flags, centre covariance, exhaustive centre stratification, formal-series controls, and genuine polynomial-automorphism Wronskian/inverse identities. Formal controls are distinguished from actual Keller maps. Finite checks do not certify the unbounded mathematical theorem or count as independent mathematical review.
