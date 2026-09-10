VERDICT: PASS
REVIEWED SCOPE: Exact zero-block lemma and highest-y-degree incompatibility for all fixed complex nu_i, nu_0=1, n>=2 and m>1 integers with gcd(n,m)=1. These are polynomial-point statements over C[y], not arbitrary coefficient-ring assertions.
FROZEN INPUTS:
d40c95dc3364da54eac7409e1117f210018d138920d9218070bba1c9e8849707  /tmp/jc2-tail-compatibility/recurrence-lane.md
9e63ccb53b764294b30cf8bd925255baa77bef78ea4bffc881fc4b18d95188e6  /tmp/jc2-magnus-recurrence/recurrence.md
FIRST BAD BRIDGE: none in the reviewed claim.
EVIDENCE:
1. Deriving BH'=alpha B'H reproduces k h_k=sum_j((alpha+1)j-k)b_j h_(k-j). At alpha=m/n, k=m+n, j=n has zero multiplier; every j<n term lies in the assumed block m+1,...,m+n-1. The enlarged block m+1,...,m+n then propagates because j ranges from 2 to n. This works also when m<n. Thus H is polynomial and H^n=B^m.
2. For each root of B of multiplicity e, n divides me, so n/g divides e. Normalization B(0)=1 yields B=V^(n/g) with V(0)=1 and deg V<=g. The absent linear coefficient implies V'(0)=0. For g=1 this forces V constant. No reduced/scheme inference is made.
3. A fully integral way to express the fractional degree extraction: write tau=A/L in lowest terms, with A,L positive integers, and assign maximum y-degree tau*j to p_j. Each monomial in h_l has index weight l and actual y-degree at most tau*l. Equality can only use p_j satisfying deg p_j=tau*j. If tau*l is integral, its leading coefficient is exactly h_l(alpha;b); if not, no such monomial exists and h_l(alpha;b)=0 automatically. Cancellations can lower actual degree but cannot invalidate this leading-coefficient identity.
4. For a fixed i>0, h_(m-i+k) has degree at most tau*(m-i+k)<tau*(m+k) whenever its index is nonnegative; negative-index terms vanish. At index zero it is constant and the same strict inequality holds. Negative alpha causes no difficulty because each fixed coefficient of the binomial series is still a finite weighted-homogeneous polynomial. The nu_i must be constants in y, as stipulated.
5. For k<n-1 the right side is zero. At k=n-1, tau>=1/n and m>1 give tau*(m+n-1)>1, so the prescribed y is strictly lower. Thus all top coefficients h_(m+1),...,h_(m+n-1) vanish. Their zero-block contradiction excludes nonconstant p_j, while constant p_j cannot cancel y. The displayed all-nu equations exactly match the prior recurrence.md T_k system.
6. The n=4,m=6 control B=(1+t^2)^2 gives B^(m/n)=(1+t^2)^3, confirming that zero block alone does not force B=1 without coprimality. It does not solve the inhomogeneous tail system.
REPLACEMENT ARGUMENT: none needed. The integral rescaling in item 3 is an optional explanatory expansion, not a mathematical repair.
CONDITIONAL SUFFIX THAT SURVIVES: Nonexistence of polynomial p_j(y) solutions for all constant nu and coprime n,m in the stated range, independently of auxiliary total-degree restrictions.
UNNECESSARY DEPENDENCIES: No total-degree bounds, Keller-map adapter, Newton rectangles, or geometric theorem is needed for this isolated tail-system exclusion.
NON-CLAIMS: No polynomial-point statement over nonreduced Q-algebras, no exclusion for gcd(n,m)>1, no scheme-level cofactor certificate, no audit of a Keller-to-tail adapter, and no novelty or unrestricted JC2 claim. The proof is valid for arbitrary polynomial p_j over C (hence over Q by inclusion), but not claimed for nu_i depending on y.
REOPENING CONDITION: Nonconstant nu parameters, gcd(n,m)>1, or coefficient rings with zero divisors require fresh arguments.
