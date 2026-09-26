VERDICT: PASS
REVIEWED SCOPE: The frozen candidate's arbitrary-q all-conjugate valuation
bound, equality divisibility, strict positive budget, source-shear support
normalization, terminal-profile consequence, and stated controls.
FIRST BAD BRIDGE: none.
REPLACEMENT ARGUMENT: none required.

Reviewed independently on 2026-09-26 under the requested gpt-6-astra xhigh
review assignment. This is a mathematical review, not controller promotion.

## Frozen input and authoritative scope

Candidate:
/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-5/review-beta/candidate.md

Base commit: 8d79d4c75b1371c08145689836c485408e20c8ab.
Candidate SHA-256:
fccea71a7898064cd9dd37d90b4e857296a8d47e6783653b6082abe60d27f584.
Its bytes match both freeze.json and the author result. The author's
new-file patch digest also reproduces:
36b0765e804cc7f321d76082b8cd0077b98e17d52edf1f6cccffe62d339b0a58.
All 20 author-listed dependency hashes match their files and the base commit.
An uncommitted, exactly hashed candidate is sufficient for this review.

I retain the literal source ring C[x,y], its proper embedding into C(u,c),
and the complete membership condition
F(u^-q,u^n(c-beta(u^-1))) in C[u,c]. The candidate's chart admission is
a hypothesis. No existence of a Keller realization of a scalar control
is required. The local source-image, marked-transport, terminal-adapter,
and q2 comparison results were read at the locations recorded in provenance.

## EVIDENCE: independent reconstruction

1. Simultaneous regularity (candidate lines 60-86).

Write H(u,c)=F(u^-q,u^n*c-sum b_k*u^(n-k)). If H is polynomial, then,
for every zeta^q=1, so is H(zeta*u,zeta^-n*c). Direct substitution gives
exactly F(u^-q,a_zeta(u)+u^n*c), with the candidate's a_zeta.
Thus all conjugate centers are tested by one source polynomial identity.
This does not require the deck group to preserve the selected chart ring
under its geometric action. It does not assume additional missing primes.

2. The contact count and budget (lines 64-78).

Let H_j be the subgroup of mu_q fixing the characters n-k_1,...,n-k_j.
Then |H_j|=g_j=gcd(q,n-k_1,...,n-k_j), including negative character
exponents and exponents divisible by q. There are s=q/g distinct centers.
For a fixed label, exactly g_(j-1)-g_j labels first separate at k_j.
Each distinct center has g labels, so
sum_(b!=a) K_ab = (1/g)*sum_j k_j*(g_(j-1)-g_j).
Distinct powers of u cannot cancel in a center difference, hence
v(a-b)=n-K_ab<n. Consequently
n-(1/s)*sum_(b!=a) K_ab
 = n-(1/q)*sum_j k_j*(g_(j-1)-g_j) = B_beta/q.
This verifies both the multiplicity factor g and every successive drop.
The empty support and the s=1 case have empty off-diagonal sums.

3. Root factorization and Gauss multiplicativity (lines 88-96).

Over an algebraic closure of C((u)), factor the degree-D polynomial in Y,
retaining every root with its multiplicity. Substitution x=u^-q is
injective, so its leading coefficient remains nonzero and has value -q*A.
Extend the valuation to the polynomial variable c by the Gauss rule.
Each factor a_i-r+u^n*c has value min(v(a_i-r),n). When the two values
coincide, its residue is a nonzero linear polynomial in the independent
residue variable c. It cannot vanish identically.

The Gauss valuation is multiplicative: after normalizing any two
polynomials to value zero, their nonzero residue polynomials have nonzero
product in a polynomial ring over the residue field. All factors here
lie in a common finite valued extension, so this argument applies to
their product. Therefore (9) is an equality, not a cancellation estimate.
It also applies when r=a_i, and to repeated roots. No root is discarded.

4. The mean bound, including its equality condition (lines 98-107).

Choose i0 with t=v(r-a_i0) maximal. Put d_j=v(a_i0-a_j)<n.
If t<d_j or t>d_j, the strict ultrametric rule gives
v(r-a_j)=min(t,d_j). If t=d_j, the ultrametric lower bound and maximality
force v(r-a_j)=t. Thus, when t<n, every off-diagonal capped distance is
at most d_j, and
sum_i min(v(r-a_i),n) <= t+sum_(j!=i0) d_j
                       < n+sum_(j!=i0) d_j = s*B_beta/q.
When t>=n, all off-diagonal distances equal d_j and the sum is exactly
s*B_beta/q. Two disks v(r-a_i)>=n cannot meet because their centers have
distance value strictly below n. This proves (10), its strictness outside
the disks, and equality on their boundaries. For s=1 the same assertion
is simply min(v(r-a_1),n)<=n, with the stated equality condition.

5. The leading-coefficient inequality and equality divisibility
(lines 109-114).

Let V_i be the Gauss value of the i-th pullback. Regularity gives V_i>=0.
Averaging the exact factorization yields
0 <= (1/s)*sum_i V_i <= -q*A + D*B_beta/q.
This is precisely q^2*A<=B_beta*D; no factor of q or s is missing.

At equality every individual root attains its mean upper bound, and every
V_i is zero. Each root therefore belongs to exactly one of the disks.
The automorphism u->zeta*u of C((u)) fixes F(u^-q,Y) and permutes the
centers transitively. It extends to the algebraic closure and preserves
the chosen valuation: C((u)) is henselian, so the extension of its
valuation to its algebraic closure is unique. Its lift permutes the root
multiset, preserving multiplicity, and carries disks to disks. Their
root counts are equal. Hence s divides D. A compatible finite-order
choice of all lifts is unnecessary; a lift carrying each disk to another
already gives a bijection of their root multisets.

For the two terminal outputs, substitute (A,D)=(hR,dh) and (kR,dk).
Cancellation gives q^2*R<=B_beta*d. Equality implies s|dh and s|dk;
Bezout for gcd(h,k)=1 gives s|d. The additional G>=3 hypothesis is not
used in this deduction.

6. Strict positivity (lines 116-123).

If B_beta<0, the inequality excludes every positive-y-degree member.
A y-degree-zero member is constant because a polynomial in u^-q is
regular at u=0 only if constant. Thus I_beta=C.

If B_beta=0, every nonzero positive-degree member has A=0, and the
averaging inequalities force every V_i=0. Nonzero constants also have
value zero. At the original center this means the polynomial pullback
has a nonzero reduction at u=0. The reduction homomorphism
I_beta -> C[c] therefore has zero kernel. Its fraction field embeds in
C(c), so trdeg_C(I_beta)<=1, with no finite-generation assumption.
Two algebraically independent elements cannot belong to this ring.
A nonzero source Jacobian forces that independence in characteristic
zero; indeed independence alone is enough for B_beta>0.

This argument does not assume that the two boundary residues are
independent, that a residue map is unramified, or that a residue degree is
one. There is no inseparable-residue step. Possible residue relations
are handled by injectivity on every nonzero element of I_beta.

7. The support bound and lawful source shear (lines 125-149).

Above the largest noncongruent index K, every supported exponent fixes
all q labels, so no gcd drop occurs there. At K the cost is
K*(q-gcd(q,n-K)), and all later costs are nonnegative. Positive budget
therefore implies this cost is strictly less than q*n. A proper divisor
of q is at most q/2, proving K<2n. A strict divisor chain halves at
every drop, giving at most floor(log_2 q) strict drops.

For y_new=y+h(x), direct substitution gives
beta_new(w)=beta(w)-w^n*h(w^q), and
F_new(x,y_new)=F(x,y_new-h(x)).
The two pullbacks are identical; c_new=c. This polynomial source
automorphism has determinant one and preserves y-degree and its leading
coefficient. Its increments are exactly w^n*C[w^q]. It transports the
pair and generated ring by isomorphism, without claiming a stabilizer
of the literal embedded ring C[P,Q].

Terms congruent to n modulo q but below n are not removed. They already
have exponent <n. All removable terms have exponent n+qm, m>=0, and
cause no gcd drop. Removing them preserves B_beta, g, the interior
coefficients, b_e=0, and the whole chart including u=0 and c=0.
Every remaining exponent is therefore <2n. For fixed q,e this leaves
finitely many support subsets, not finitely many choices of complex
coefficients. It gives no bound on q,e or source degrees.

## Controls and comparisons

- q=3,e=1,beta=w^2+lambda*w^6, lambda!=0: n=4 and the first drop
  3->1 occurs at 6. B=12-6*2=0, s=3. The scalar profile
  (d,R,h,k)=(3,0,2,3) has G=3 and passes the old top and off-residue
  bounds (the largest off-residue exponent 6 is <=24 and <=36).
  It has b_1=0, nonempty interior support, and g=1. The new obstruction
  uses full source membership; the scalar data are not a Keller example.
  A useful independent nonconstant zero-budget control is
  H=y^3-3*lambda*y+lambda^3*x^2. Its pullback is regular with reduction
  3*lambda^2*c, and D=3 is divisible by s. Thus zero budget does not mean
  I_beta=C; the candidate correctly uses the weaker dimension bound.
- q=4,e=3,beta=w^2+lambda*w^9: the drops are 4->2->1.
  Their costs are 18 and 2, so B=28-20=8, s=4, and 2R<=d.
  Omitting the second drop would incorrectly give B=10.
- q=2,e=1,beta=w^2: B=4, s=2 gives R<=d with even d at equality,
  matching the reviewed q2 family result. For
  C=x^2*y^2-x, the pullback is u^2*c^2-2c.
  P=C^6,Q=C^9 have d=R=6,h=2,k=3,G=6, satisfy full membership
  and equality, and have J=0. This verifies the stated survivor control.
- For q2 even tails beta=w^2*a(w^2), deg a=m>=1, the new budget is
  4-2m. It recovers the zero/negative-budget conclusions for m>=2.
  At m=1 the budget is positive; the cited full intersection theorem
  still excludes constant nonzero J through a contracted source curve.
  That is a strictly stronger result on this residual q2 case.
- The cover element w^3*y+w^2=c at q=2,e=1,beta=w^2 has leading
  coefficient pole order 3, exceeding B/q=2 for D=1. It is not in
  C[w^2,y]. This is an appropriate failure control for removing source
  invariance, not a counterexample to (2).
- For q=3,e=1, positivity gives 2K<12, hence K<6. Removing exponents
  4+3m and using b_1=0 leaves only {2,3,5}; admission still requires
  at least one of 2,3. This is a finite support restriction only.

## Exact bounded verification

I independently built the kernel of all negative-u coefficients by sparse
Laurent multiplication over QQ, in every y-degree filtration 0,...,6 with
x-degree at most 6. Thirteen profiles passed the bound and equality
divisibility checks, including negative and zero budgets, nonunit beta
coefficients, s=1, g>1, multiple drops, and high removable tails.
For zero budgets I checked full rank of reduction on the kernel, not
merely individual basis vectors having nonzero residues. At negative
budget the kernel consisted only of constants.

Separately, 1,200 deterministic support samples at 2<=q<=24, 1<=e<=8
enumerated deck-label equivalence classes and all center separations;
their orbit sizes and means matched the gcd formula. Symbolic controls
checked the zero-budget cubic for arbitrary lambda, the q2 zero-J pair,
lawful transport of a high tail, and the non-source mutation. The
second-drop mutation was detected. The author's nine-profile oracle
also replayed successfully. The independent executable source and
results are embedded in provenance.json so only the two requested
review files are written. These finite checks support falsification;
the all-degree conclusions rest on the reconstructed proof above.

CONDITIONAL SUFFIX THAT SURVIVES:
All statements (1)-(5), with the candidate's actual-admission hypotheses
retained where claimed. The theorem applies already to a single chart.

UNNECESSARY DEPENDENCIES:
The core valuation inequality uses only finite beta in w*C[w], q>1, n=q+e, and
literal polynomial membership. It needs neither terminal reduction,
G>=3, b_e=0, quotient-point restrictions, residue-degree-one assumptions,
nor multiple actual primes. Strict positivity needs two algebraically
independent members, a weaker hypothesis than a Keller pair. The
terminal result is a substitution into the general inequality.

NON-CLAIMS:
No chart admission, actual realization of abstract surviving controls,
exclusion of every positive-budget profile, singleton exclusion, proof
of r>=2, literal-ring integrality, W16 closure, or JC2 proof follows.
No q=1 recurrences or source/cover field identification are used.
Distinct conjugate centers do not count distinct actual missing primes.
No source degrees, q,e, or continuous coefficient families are bounded.

REOPENING CONDITION:
No failed implication is blacklisted. Further exclusion requires a new
same-source condition on the finite normalized positive-budget support,
such as a full exact-J obstruction. A prefix computation or a demand to
realize scalar controls would not invalidate this necessary-condition
theorem.
