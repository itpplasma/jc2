# Simultaneous allocation ledger for the seven m=9 roots

25 September 2026. **AUTHOR RESULT; no partition exclusion or source realization.** The seven forced
branches can be grouped only by equality of their actual retained primes. Combining the reviewed
root-support, source-plane proximity, complete contact, and Bézout results gives an exact necessary
ledger for every such partition. The ledger forces source-plane degree at least 16 and a
degree-dependent lower bound on deg P deg Q, but it does not bound mu or exclude any partition. Explicit
degree-three curve covers show that every partition is compatible with the residue-map Riemann--Hurwitz
and finite-root contact equations at the equation level. They do not realize a common Keller source.

## Frozen claim and evidence

**Terminal claim for this continuation.** Under the literal actual-source m=9 hypotheses, classify what
the reviewed local branches and the newer source-degree/contact-capacity nodes force about the partition
of all seven distinct root values among retained primes. The claim is a necessary allocation theorem,
not a construction or exclusion.

**Established inputs.** The same hypothetical Keller pair F=(P,Q): A2_(x,y) -> A2_(P,Q), with J(P,Q)=1,
has the reviewed finite normalizer and both split charts. The root-support review fixes one retained
branch with e=3 at each of the seven distinct values. The source-degree review fixes d_B=2s_B+R_B,
R_B>=0, for each retained marked prime. The source-capacity review fixes the complete per-prime contact
identity and mu=d_P d_Q-iota_infinity, with iota_infinity>=1 for nonlinear F. The reviewed root-fiber
identity and residue-degree-mod-three control retain every other point in each finite fiber. All cited
paths and hashes are in freeze.json.

**First gap.** No source-valid relation in the pinned inputs couples the retained residue degrees and
their complete ramification at all finite values and target infinity to the source-plane proximity
remainders, the generic degree mu, or the source-line-at-infinity correction iota_infinity.

**Falsifier.** An actual same-source incidence table contradicting any displayed equality below would
falsify this ledger. A proof that every partition violates an additional source-derived relation would
replace its non-exclusion conclusion.

**Forbidden inferences.** The double root is one value and one forced branch, with contact multiplicity
two and e=3; these are three distinct counts. Do not infer a relation between d_B and delta_B, set any
residual category to zero, transfer the missing-prime mu>=24 antecedent to retained primes, or treat an
abstract curve cover as a normalizer prime.

## Partition variables and exact totals

Write R=Z_0 disjoint union Z_1 for the seven distinct values. The weights
are m_0=(1,1,2) on Z_0 and m_1=(1,1,1,1) on Z_1. Thus
\[
 |R|=7,\qquad \sum_{\alpha\in Z_0}m_0(\alpha)=4,\qquad
 \sum_{\alpha\in Z_1}m_1(\alpha)=4.
 \]
Let Pi be the partition by equality of the forced actual retained primes.
For a block A in Pi, let B_A be its prime, and set
\[
 r_A=|A|,\quad
 s_{i,A}=\sum_{\alpha\in A\cap Z_i}m_i(\alpha),\quad
 s_A=s_{0,A}+s_{1,A}.
 \]
Here r_A counts distinct forced branches; s_A counts contact
multiplicity. In particular, the double Z_0 root adds one to r_A and two
to s_{0,A}. Across the partition,
\[
 \sum_A r_A=7,\qquad \sum_A s_{0,A}=4,\qquad
 \sum_A s_{1,A}=4,\qquad \sum_A s_A=8.
 \]

## Necessary allocation theorem

For every A in Pi, B_A is retained, its generic coefficient is
epsilon_(B_A)=1, and delta_A:=delta_(B_A)>=3. At a carried root alpha,
one distinguished point b_alpha has
\[
 e_{b_\alpha}=3,\qquad
 I_{b_\alpha}(C_{B_A},M_i)=m_i(\alpha).
 \]
At the double root this is one point with intersection multiplicity two,
not two branches. The full local contact there is e m=6, supplied in the
original normalizer chart by coefficient three on M_0 times intersection
two. If a later resolution separates the cusp, its exceptional
total-transform terms remain in the exceptional category.

For every prime B over Gamma_3 and every alpha in Z_i, the entire fiber of
its finite map q_B: B_tilde -> A1_z is present:
\[
 \sum_{b\mapsto\alpha}e_b=\delta_B,\qquad
 S_{i,B,b}:=\sum_{D\ni b}c_{i,D}I_b(C_B,D)=e_bm_i(\alpha).
 \]
On the completed map the full zero and pole divisor is
\[
 \operatorname{div}(\varphi_i\circ\bar q_B)
 =\sum_{\alpha\in Z_i}m_i(\alpha)\bar q_B^*[\alpha]
       -4\bar q_B^*[\infty].
 \]
Thus the finite zero total and the target-infinity pole total are each
\(4\delta_B\). Finite nonroot ramification belongs to Riemann--Hurwitz,
not to this zero-divisor contact sum.
If alpha is carried by B_A, its forced point uses index three and the
remaining indices over that value sum to delta_A-3. If it is not carried
by that prime, its full fiber still has index sum delta_B. The S-sum
includes every retained, missing, and exceptional divisor with its
coefficient and intersection.

The unique normalizer point on M_i over each smooth root value has only
its forced retained branch. Missing-prime separation rules out a missing
prime crossing there. Hence the finite-root M_i-intersection total is
\[
 I_{i,B_A}=s_{i,A},\qquad I_{i,B}=0
 \quad\text{for an unmarked or missing prime.}
 \]
Use the unrevolved normalizer-chart convention for I; any later
resolution preserves the same full contact by retaining its exceptional
terms in T^exc.

With T_(i,B):=T^ret_(i,B)+T^miss_(i,B)+T^exc_(i,B), the complete
reviewed ledger is
\[
 4\delta_B=3I_{i,B}+T_{i,B}.
 \]
Thus, for a marked block,
\[
 \boxed{T_{i,B_A}=4\delta_A-3s_{i,A}
   =\sum_{\alpha\in Z_i}m_i(\alpha)
      \bigl(\delta_A-3\,\mathbf1_{\alpha\in A}\bigr)\ge0.}
 \]
For every unmarked prime, including a missing prime, I_(i,B)=0 and
T_(i,B)=4delta_B. Every T still contains its three separate retained,
missing, and exceptional sums; the identity does not authorize dropping
any of them. Since s_(i,A)<=4, nonnegativity gives
delta_A>=ceil(3s_(i,A)/4), which adds no stronger bound than the already
known delta_A>=3. Also T_(i,B_A) is congruent to s_(i,A) modulo 4.

Let qbar_B: Bbar -> P1_z be the completed residue map and g_B the genus
of Bbar. Let R^rest_B include all ramification except the r_A forced
index-three points: residual points in their fibers, all points over the
other marked root values, every other finite fiber, and target infinity.
Then the complete Riemann--Hurwitz identity is
\[
 2r_A+R^{rest}_{B_A}=2g_{B_A}-2+2\delta_A,\qquad
 R^{rest}_{B_A}\ge0.
 \]
The target-infinity summand is
\[
 R^\infty_B=\sum_{p\mid\infty}(e_p-1)
 =\delta_B-\#\bar q_B^{-1}(\infty);
\]
it is kept separate from all finite ramification. Consequently
g_(B_A)+delta_A>=r_A+1. The rationality
statement for missing boundary primes does not apply to these retained
primes.

The reviewed source-plane identity is a separate currency. If Cbar_(B_A)
is the source-plane closure, then
\[
 d_{B_A}=2s_A+R_{B_A},\qquad
 R_{B_A}=C_{B_A}\!\cdot L'
       +2u_{B_A,0}+2u_{B_A,1}
       +\sum_{E\ne M_0,M_1}\lambda_E(C_{B_A}\!\cdot E)\ge0.
 \]
Here u_(B_A,i) retains every other M_i-intersection and lambda_E every
actual total-transform coefficient. Summing over the distinct marked
primes gives the exact all-partitions bound
\[
 \boxed{\sum_{A\in\Pi}d_{B_A}=16+\sum_{A\in\Pi}R_{B_A}\ge16.}
 \]
No relation d_(B_A) to delta_A follows from this identity. The signed
source exponent a_B^src=v_B(xy), the generic divisor coefficient
epsilon_B, residue degree delta_B, and pointwise index e_b remain
distinct.

For either i, weighting every actual prime by its own epsilon_B gives
\[
 \mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B,\qquad
 \sum_B\epsilon_B I_{i,B}=4,\qquad
 \sum_B\epsilon_B T_{i,B}=4\mu-12.
 \]
The complete capacity is therefore
\[
 \mathcal C_i
 :=\sum_B\epsilon_B(3I_{i,B}+T_{i,B})
 =4\mu=4d_Pd_Q-4\iota_\infty,
 \qquad \iota_\infty\ge1.
 \]
The source-line correction iota_infinity, target-infinity ramification
in R^rest_B, and source proximity remainder R_B are different terms. For
k=|Pi|, the marked retained primes alone give
\[
 \mu\ge\sum_{A\in\Pi}\delta_A\ge3k,\qquad
 d_Pd_Q=\mu+\iota_\infty\ge3k+1.
 \]
These are lower bounds with unbounded degree variables; they give no
uniform mu ceiling. The old conditional mu>=24 required two distinct
marked missing primes and has no actual-source antecedent here.

There is also an exact plane-degree consequence that does not involve
delta_B. The pullback divisor f_3(P,Q)=0 is reduced because F is etale
and f_3=0 is reduced. Its affine curve components are exactly the
retained primes over Gamma_3: quasi-finiteness prevents a curve component
from mapping to a point, and each dominant component closes to one
retained prime in the finite normalizer. Therefore
\[
 \deg f_3(P,Q)=\sum_{B\ {\rm retained}}d_B\ge16,\qquad
 \deg f_3(P,Q)\le\max(3d_P,2d_Q).
 \]
For f_3=Q^2-P(P+1)^2, this forces d_P>=6 or d_Q>=8. It still supplies no
upper bound on d_Pd_Q-iota_infinity.

## Full curve controls for every partition

The following is an equation-level residue-map control, not an actual
normalizer construction. Given any nonempty block A subset R with r=|A|,
consider
\[
 C_A:\quad w^3=\prod_{\alpha\in A}(z-\alpha),\qquad q_A(z,w)=z,
 \]
and take its smooth projective normalization. This is a connected degree
three cover. Over each alpha in A there is one point of index three.
Over each alpha in R\A, and over every other finite value, there are three
unramified points. At target infinity there is one point of index three
if 3 does not divide r, and three unramified points if 3 divides r. Thus
all seven finite fibers and the target-infinity fiber are specified. If
chi_r=1 when 3 does not divide r and 0 otherwise, then
\[
 R_{\rm total}=2r+2\chi_r,\qquad
 g(C_A)=r+\chi_r-2,\qquad
 R_{\rm total}=2g(C_A)-2+2\cdot3.
 \]
The double root, when in A, is one branch point of index three in this
cover; its contact weight in the source ledger remains two.

For either i, let s_i(A)=sum_(alpha in A cap Z_i)m_i(alpha). In this
control the assigned roots contribute 3m_i(alpha) each to the 3I_i term.
At every unassigned root, the three index-one points carry the full
residual contact m_i(alpha) each. The complete finite contact sum is
consequently
\[
 4\delta_A=12=3s_i(A)+3(4-s_i(A)),\qquad
 T_{i,A}=3(4-s_i(A))\ge0.
 \]
The unassigned fibers have index-one points with nontriply weighted
contacts m_i(alpha), so they satisfy the local pattern required by the
reviewed modulo-three descent whenever that criterion applies. For the
double root, each of its three unassigned contacts has weight two. The
pullback of varphi_i has pole order 4e_p at each point p over target
infinity, with total pole degree 12 for delta=3. These controls keep all
finite root fibers and all ramification at infinity; no residual is
suppressed.

As A ranges over the blocks of any partition, these covers satisfy the forced marked indices, the
complete root-fiber degree sums, the exact Riemann--Hurwitz equality, and the nonnegative scalar T_i
totals. The separate source-plane inequalities only require d_(B_A)>=2s_A, and the current inputs
provide no theorem linking those degrees to these abstract maps. The controls therefore prove that the
displayed Riemann--Hurwitz and aggregate contact equations alone exclude no set partition. They are not
a same-source table: they do not provide a common F, the componentwise category decomposition of all
T's, the signed a_B^src, actual plane closures, or a shared source-infinity profile.

## Disposition and next gap

**Result.** Every actual partition must satisfy the block equations above. The combined source-degree
and Bézout nodes improve the global necessary bounds to sum d_(B_A)>=16, deg f_3(P,Q)>=16, and
d_Pd_Q>=3k+1. The exact curve controls show why those identities and full residue-map Riemann--Hurwitz
data do not decide the partition.

**First missing global relation.** Obtain, from the same source (F,Y,pi), a bound linking the complete
retained maps q_B, including all finite and target-infinity ramification, to the source proximity
remainders R_B, to the full category terms T^ret,T^miss,T^exc, or directly to d_Pd_Q-iota_infinity. A
bound only on d_B, delta_B, or a curve-level cover does not provide this bridge.

**Nonclaims.** No actual partition, delta_B, retained genus, componentwise residual contact, signed
source valuation, mu, or source-infinity profile is computed. No actual Keller source is constructed; no
partition, m=9 carrier, parent node, or unrestricted JC2 claim is excluded or promoted.

**MODE / RESULT:** DISCOVER; exact simultaneous necessary allocation ledger and an all-partitions
curve-level compatibility control.

**ESTABLISHED:** local forced marks, full finite-root contact identities, full target-map RH including
infinity, source-plane proximity lower bound, source Bézout identity, and all-prime capacity equality.

**FIRST GAP:** no same-source relation joins d_B, delta_B, the complete residue-map branch data, and
d_Pd_Q-iota_infinity.

**SURVIVING CONDITIONAL SUFFIX:** any actual source and any partition still obey the displayed
equations, with every prime and every residual category retained.

**NEXT DISTINCT ACTION:** derive or audit a source-valid relation between the full retained residue maps
and the source-line/proximity data; otherwise obtain the complete actual incidence table for one fixed
source.
