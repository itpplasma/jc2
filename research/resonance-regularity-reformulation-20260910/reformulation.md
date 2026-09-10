# The noncoprime resonance gap is the residual plane Jacobian problem itself

10 September 2026. AUTHOR DERIVATION, revised once after the scoped independent
audit in `audit.md` (verdict on the frozen first version: FAIL on one bridge,
repaired below as the audit prescribes; Theorems A, A', B, B' passed). Input main `2af76efc2afc0b57ccb71775ba80d6bea960f0f4`. No
unrestricted JC2 claim, no historical novelty claim. Purpose: state exactly what
the remaining "resonance regularity / descent" theorem asserts, prove that its
regular alternative is empty by elementary means, give the symmetric two-chart
form of the surviving obligation, and calibrate it against the published
partial results it would have to exceed.

## 0. Standing conventions

Fix coprime integers 0<alpha<beta and positive integers p,q. Write n=beta*p and
m=beta*q. Hypotheses on P,Q in C[x,y]:

 (H)    supp P in [0,alpha*p]x[0,beta*p], supp Q in [0,alpha*q]x[0,beta*q],
        with corner coefficients [x^(alpha p) y^(beta p)]P=1 and
        [x^(alpha q) y^(beta q)]Q=1.
 (RA_y) [y^(beta p)]P=x^(alpha p) and [y^(beta q)]Q=x^(alpha q).
 (RA_x) [x^(alpha p)]P=y^(beta p) and [x^(alpha q)]Q=y^(beta q).
 (K)    [P,Q]=P_x Q_y-P_y Q_x=c in C^*.

By the pole-local packet (`research/pole-local-resonance-20260910/boundary-and-ramification.md`,
Sections 1-2), every primitive unbalanced two-line Keller pair covered by the
existing reductions satisfies (H), (RA_y) and (K) after a source exchange and
translation, and also (RA_x) when alpha>=2. Chart Y is x=z^beta,
t=z^alpha y+k(z), k=[y^(n-1)]P(z^beta,y)/(n z^(alpha(n-1))), with
A(z,t)=P=t^n+sum_(j>=2)u_j(z)t^(n-j) and B(z,t)=Q monic of t-degree m. All
k,u_j and coefficients v_r of B are Laurent polynomials in z. "Regular at
z=0" means "lies in C[z]".

## 1. Theorem A: the regular alternative is a combinatorial condition, and it is empty

**Theorem A.** Assume (H) and (RA_y); (K) is not used. The following are
equivalent:

 (i)  k, every u_j and every v_r are regular at z=0;
 (ii) every monomial x^i y^l of P and of Q satisfies beta*i >= alpha*l.

Condition (ii) says that both supports lie on or below the diagonal joining the
origin to the corner (alpha p, beta p), respectively (alpha q, beta q).

Proof. (ii) implies (i): the substitution x^i y^l = z^(beta i - alpha l)(t-k)^l
has a regular z-factor for every monomial, and k itself is (1/n) times the
y^(n-1) row of P, whose monomials satisfy beta*i-alpha*(n-1) = beta*i -
alpha*l >= 0 by (ii); so k is regular, hence every coefficient of A and B is a
polynomial in z, k and the P,Q coefficients.

(i) implies (ii): P(z^beta,y)=A(z,z^alpha y+k). Expanding the right side, the
coefficient of y^l is z^(alpha l) times an element of C[z]. Hence
ord_z [y^l]P(z^beta,y) >= alpha*l, that is beta*ord_x [y^l]P >= alpha*l, which
is (ii) for P. The same argument with B gives (ii) for Q. QED

**Corollary A'.** Under (H), (RA_y) and (K), condition (ii) fails: some
monomial of P or Q lies strictly above the diagonal, and the chart-Y
normalization has a pole at z=0.

Proof. If (ii) held, every monomial with i=0 would have l=0, so P(0,y) and
Q(0,y) would be constants, P_y(0,y)=Q_y(0,y)=0, and [P,Q](0,y)=0, contradicting
c!=0. QED

This is the suffix already recorded in the pole-local packet, Section 5, in
the form "regular resonance parameters contradict the Jacobian". Corollary A'
closes the FULL-regularity version of that suffix directly. The boxed
statement

 "the resonance parameters are regular at z=0, or the equations yield a
  polynomial transformation lowering the degrees"

speaks only of the resonance parameters k,d_2,...,d_(g-1). Its first
alternative is empty because of two inputs: the reviewed relative-finiteness
theorem of `research/two-line-compatibility-20260910/noncoprime-resonance-algebra.md`
(the full normalized algebra is finite over these parameters, so with
C[z]_(z) normal, regular parameters force every other chart-Y coefficient to
be regular), and then Corollary A'. The bridge is used, not bypassed; the
audit rightly rejected the first version of this paragraph, which claimed
otherwise. For an actual pair satisfying (H), (RA_y), (K)
the statement asserts exactly that a degree-lowering polynomial transformation
exists. Applied to a degree-sum-minimal counterexample it asserts a
contradiction. Therefore, modulo the repository's own reductions (rectangle
theorem, positive-weight and gcd-two descents, coprime vertical-degree and
quadratic-variable exclusions), the relative-finiteness bridge just cited, and
the standing convention that a degree-lowering polynomial transformation of a
degree-sum-minimal counterexample produces a smaller counterexample still
covered by those reductions, the open theorem is equivalent to:

 (SECTOR)  no P,Q satisfy (H), (RA_y) and (K) with p and q not dividing
           each other.

(SECTOR) is the plane Jacobian conjecture in its classical residual form. It
is not a lemma-shaped gap inside an otherwise complete proof; it is the
conjecture. Everything the user's summary lists as "already done" is the
classical reduction to this sector, re-derived here with retained Magnus
constants and reviewed adapters.

## 2. Sector accounting from the repository's own theorems

Write a=alpha, b=beta in whichever orientation the vertical degree uses. With
(RA) in the orientation where deg_y P=b*p and deg_y Q=b*q:

- If min(a,b)=1 and gcd(p,q)=1, the vertical degrees p,q are coprime and both
  exceed one (p,q>=2 because neither divides the other). The reviewed coprime
  vertical-degree theorem (`research/two-line-compatibility-20260910/universal-pole-initial.md`,
  Section 5, with the reviewed tail lane) excludes this case.
- What remains is (S1) min(a,b)>=2, any p,q, or (S2) min(a,b)=1 and
  gcd(p,q)>=2. In both, g=beta*gcd(p,q)>=2 in the ramified chart, and the
  resonance algebra of `noncoprime-resonance-algebra.md` is positive-dimensional.

The total degrees are N=(a+b)p and M=(a+b)q with gcd(N,M)=(a+b)gcd(p,q).

## 3. Theorem B: the symmetric two-chart Magnus identity

Let RR be the ring of double-descending series, the union over integers r,s of
x^r y^s C[[x^-1,y^-1]]. It is closed under products and under d/dx, d/dy, so
[.,.] is defined on it. Under (H) the unique p-th root of P in RR with corner
term x^alpha y^beta is

 R = x^alpha y^beta (1+pi)^(1/p),   pi = sum_((i,l)!=corner) P_(il) x^(i-alpha p) y^(l-beta p).

Under (RA_y), pi has y-exponents in [-beta p,-1] and x-exponents in
[-alpha p,0]; so the y^(beta-N) row of R receives contributions from pi^k with
k<=N only, and is a Laurent polynomial in x with exponents at most alpha.
(Without (RA_y) the y^0 row of pi is a polynomial in x^-1 whose p-th root is
an infinite series; Theorem B assumes (RA_y).)

**Theorem B.** Assume (H), (RA_y), (RA_x) and (K). Let nu_i be the chart-Y
Magnus constants of the pole-local packet (nu_i=0 unless beta|i), and put
lambda_l=nu_(beta(q-l)) for 1-p<=l<=q, so lambda_q=1. Then in RR

 Q = sum_(l=1-p)^q lambda_l R^l + F,                                    (B1)

where every monomial x^i y^l of F satisfies i<=1-alpha p and l<=1-beta p, and

 [x^(1-alpha p) y^(1-beta p)] F = c / (p(alpha-beta)) != 0.             (B2)

The chart-X Magnus constants agree with the lambda_l on their common exponent
range (all of [1-p,q] when alpha>=2; [2-p,q] when alpha=1).

Proof. Chart Y gives Q=sum_j nu_(beta j) C^(m-beta j)+F_Y with
deg_t F_Y<=1-n, all coefficients Laurent polynomials in z. Both C^beta and R
are p-th roots of P in the field K_Y=C((x^(-1/beta)))((y^-1)) with the same
leading term x^alpha y^beta, so their ratio is a constant p-th root of unity
with leading coefficient one, hence C^beta=R. Thus F_Y=Q-sum lambda_l R^l as
elements of RR, and every monomial of F_Y has y-exponent <=1-beta p. The
symmetric chart X (y=w^alpha, s=w^beta x+ktilde), available by (RA_x), gives
constants lambdatilde_l on the range [ceil(2/alpha)-p,q] with
F_X=Q-sum lambdatilde_l R^l having all x-exponents <=1-alpha p.

Let l_0 be the largest exponent with lambda_(l_0)!=lambdatilde_(l_0), if any.
The monomial x^(alpha l_0) y^(beta l_0) occurs in sum(lambda-lambdatilde)R^l
only from R^(l_0), with nonzero coefficient, while it must belong to F_X-F_Y;
so alpha l_0<=1-alpha p or beta l_0<=1-beta p, i.e. l_0<=-p when alpha>=2 and
l_0<=1-p when alpha=1. In the first case l_0 is outside both ranges; in the
second it is outside chart X's range [2-p,q]. So the constants agree wherever
both are defined. When alpha=1,
F_X-F_Y=lambda_(1-p)R^(1-p), whose x-exponents are <=1-p=1-alpha p. In all
cases F:=F_Y has x-exponents <=1-alpha p and y-exponents <=1-beta p.

For (B2): [P,S]=0 for S=sum lambda_l R^l since [P,R]=[R^p,R]=0. Hence
[P,F]=[P,Q]=c. A monomial x^i y^l of P and x^(i')y^(l') of F contribute to the
constant term of [P,F] only if i+i'=1 and l+l'=1; the support bounds force
(i,l)=(alpha p,beta p) and (i',l')=(1-alpha p,1-beta p). That single pair
gives kappa*(alpha p(1-beta p)-beta p(1-alpha p))=kappa*p(alpha-beta)=c. QED

**Theorem B' (converse, no chart needed).** Assume only (H). Suppose constants
lambda_l (1-p<=l<=q, lambda_q=1) exist such that S=sum lambda_l R^l has every
monomial either in the closed positive quadrant or in the corner quadrant
{i<=1-alpha p, l<=1-beta p}, and let kappa be its coefficient at
(1-alpha p,1-beta p). Then Q:=S_+ (the positive-quadrant part) is a polynomial
with support in [0,alpha q]x[0,beta q] and

 [P,Q] = -kappa*p*(alpha-beta).

(The sign: F=Q-S has corner coefficient -kappa, and (B2) applies to F.)

Proof. F:=Q-S lies in the corner quadrant, so [P,F] has all exponents <=0 in
both variables; it equals [P,Q], a polynomial, hence a constant, which is the
single-pair computation above. QED

Hence, under (RA_x) and (RA_y) and p>=2 (so that alpha p>=2 and the two
half-strips below are exactly the complement of the two quadrants inside
{i<=alpha q, l<=beta q}), (SECTOR) is equivalent to:

 (STRIP) for every P satisfying (H) with some monomial above the diagonal of
         Theorem A, and every choice of lambda_(1-p),...,lambda_(q-1) in C,
         the series P^(q/p)+sum_(l<q) lambda_l P^(l/p) either has a monomial in
         the two half-strips {l<=-1, i>=2-alpha p} or {i<=-1, l>=2-beta p},
         or has zero coefficient at (1-alpha p,1-beta p).

In the direction (SECTOR) => (STRIP), P itself has a monomial above the
diagonal: the cone beta*i>=alpha*l is closed under products and under the
binomial series, so if P lay below it then R, every R^l, S and Q=S_+ would lie
below it too, contradicting Corollary A'. When alpha=1 the reductions
supply (RA_x) only after a further translation argument that the pole-local
packet asserts for alpha>=2; for alpha=1 the equivalence with (STRIP) is
therefore stated for the (RA_x)-aligned part of (S2) only.

The two half-strips are exactly the union of the chart-Y tail conditions
T_1=...=T_(n-2)=0 (all x-exponents) and the chart-X tail conditions (all
y-exponents). (STRIP) contains no differential equation: the Jacobian identity
has been absorbed into the support of a finite linear combination of
fractional powers of P. It is a restatement, not a producer. Its value is that
both scalar rows and both deck characters appear symmetrically, and that the
"nonzero scalar row" of the user's summary is the single coefficient kappa.

## 4. Calibration against published partial results

These are the results any uniform theorem for (S1) and (S2) must exceed; none
of them is a proof of (SECTOR), and the repository's own sector exclusions
(coprime vertical degrees, quadratic variable, degree (6,9)) are strictly
weaker than the first three.

- Moh (1983): no plane counterexample with degrees <=100. Guccione, Guccione,
  Horruitiner and Valqui, arXiv:2204.14178, list all degree pairs with maximum
  below 125 and exclude all but (72,108); so max(N,M)>=108. In sector terms
  (a+b)*max(p,q)>=108.
- Heitmann (JPAA 64, 1990): gcd(N,M)>=16 for every counterexample; Guccione,
  Guccione and Valqui, arXiv:1401.1784, give an elementary proof and add
  gcd(N,M)!=2*prime. In sector terms (a+b)*gcd(p,q)>=16 and is not twice a
  prime. In (S2) with gcd(p,q)=2 this already forces a+b>=8.
- Magnus (gcd(N,M)=1), and the theorem cited in the literature as
  Appelgate-Onishi-Nagata (JPAA 37, 1985, and Nagata): prime gcd(N,M) implies
  an automorphism; Appelgate-Onishi are also cited for gcd<=8. Nakai-Baba: one
  degree of the form (1 or prime)*(1 or prime) implies an automorphism. These
  individual attributions come from search summaries and were not
  source-checked.
- Lee-Li, arXiv:2201.06613, 2205.12792, 2408.01279: the augmented-rectangle
  setting with generalized Magnus formula; their Conjecture D (vanishing of
  the innermost polynomial) is, as recorded in
  `research/magnus-adapter-20260910/dictionary.md`, Section 3, again equivalent
  to emptiness of the nonzero-Jacobian rectangular stratum.
- The three-variable counterexample (Gao, arXiv:2608.00222; Tao's exposition of
  21 July 2026) does not touch the plane case; Tao's post states the conjecture
  "remains open in two dimensions". The repository already uses that map as its
  dimension control.

Literature statements above were read from the arXiv abstract pages and Tao's
post on 10 September 2026, as summarized by a fetch tool; the full texts of
Heitmann, Moh, Appelgate-Onishi, Nakai-Baba, and the two Guccione-Guccione-
Valqui papers were not re-read in this run. The surviving-pair (72,108) and
the "not twice a prime" statements are taken from those abstracts and should
be re-verified against the papers before being used as load-bearing inputs.

## 5. Exact status and non-claims

PROVED HERE (audited): Theorem A, Corollary A', Theorem B, Theorem B'.
PROVED HERE (with the named inputs): (SECTOR) <=> boxed statement, using the
reviewed relative-finiteness bridge and the reductions listed in Section 1;
(SECTOR) <=> (STRIP) under (RA_x), (RA_y), p>=2. All are elementary and are
restatements of the target, not progress toward its proof.

NOT PROVED: (SECTOR) in any subcase beyond those already recorded. No new
necessary condition on a hypothetical counterexample beyond the published ones
is claimed. No degree-lowering transformation is constructed.

CONSEQUENCE FOR THE DASHBOARD: the frontier packet should no longer describe
the gap as "regularity of the resonance parameters"; that branch is empty by
the relative-finiteness bridge together with Corollary A'. In the centered
chart of `research/signed-weight-resonance-20260910/README.md`, where
k=kappa z^(-Delta), this says that its regularity condition (11) can never be
satisfied by a Keller pair, so proving (11) is proving (SECTOR). The gap is (SECTOR), equivalently (STRIP). Any future
producer must either derive a contradiction from (STRIP) uniformly in
(alpha,beta,p,q), or construct an explicit P and lambda satisfying (STRIP)'s
negation with kappa!=0, which would be a genuine plane counterexample.
