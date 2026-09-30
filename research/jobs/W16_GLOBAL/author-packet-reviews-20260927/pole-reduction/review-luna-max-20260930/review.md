# Independent Luna MAX review: ramified pole reduction

**VERDICT: PASS, with the admitted actual-source chart as an explicit input.**

**REVIEWED SCOPE:** The frozen arbitrary-r chart, primitive quotient, full
source-intersection identity, source-coordinate reduction, key-form sign
argument, terminal arithmetic, and the complete two-pole e=2 exclusion.
The conclusion applies to one actual source S=C[x,y], one fixed target ring
R=C[P,Q] inside S, and any actual ramified missing prime for which the stated
chart morphism exists. Source and auxiliary cover fields remain distinct.

**FIRST BAD BRIDGE:** None inside that conditional scope. The admitted
per-prime chart construction remains an imported source-admission premise;
this review does not certify that construction for a new source. In the
primitive adapter, read the unnormalized exponent as E_chart, then rename
the quotient exponent e=E_chart/s=e_M. This is the meaning of the candidate's
instruction to rename the primitive chart as (1).

## Frozen source and provenance

The reviewed candidate is
b748b5ac9a1cd6c8aa0c63a83ed0c86612415792:
research/jobs/W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/ramified-pole-descent-and-terminal-bound-20260926.md,
blob 3d6c060c155fa9f6f90076ffa306b4cb11237492. Its extracted-content
SHA-256 is 10a93d3068573428dc7ee76303fc090cb4a21902e39462338bc05dc7a3fc07af.
The assigned capsule output was captured from
python3 scripts/proof_context.py job W16_GLOBAL/author-packet-reviews-20260927/pole-reduction;
its SHA-256 is recorded in freeze.json. The worktree base at review start
was 9cb2c96276ba387c380de5693222082adaa5a142.

The delegated review route was the controller's
spawn_agent(model="gpt-6-luna", reasoning_effort="max", fork_turns="none").
No separate serving-identity query was made.

The published key-form inputs were checked in primary texts:

- P. Mondal, “Algebraicity of normal analytic compactifications of C^2
  with one irreducible curve at infinity,” Algebra & Number Theory 10 (2016),
  no. 8, 1639–1682. Read Theorem 3.8, Theorem 3.17(1),(4), Definition 3.20,
  and Proposition 3.21, printed pp. 1649–1652. Primary publisher PDF:
  https://msp.org/ant/2016/10-8/ant-v10-n8-p02-p.pdf
  Local copy: literature/mondal-2016-algebraicity-normal-analytic-compactifications.pdf
  SHA-256: 5070d27aa07f2aa896c0bb77dd9d106feba9efe7279bae61fc571b6a3ac14be4.
- P. Mondal, “How to Determine the Sign of a Valuation on C[x,y],”
  Michigan Math. J. 66 (2017), no. 2, 227–244. Read Theorem 1.4, printed
  p. 229, in the author-hosted journal PDF:
  https://pinakimondal.org/papers/mmj.pdf
  Local copy: literature/mondal-2017-sign-of-valuation.pdf
  SHA-256: d0e2f3d0fa88084034b723b42f2c66cdbbe9f387f62cff3735b99d616c0a66f1.

The primitive-residue note and ramified-selector audit were frozen at the
review base and used only as provenance cross-checks; their conclusions
were rederived where used. The BGV v1 PDF was inspected for context
(Theorem 11.2, printed pp. 52–53); it does not by itself prove the complete
polynomial chart (1). All hashes and roles appear in freeze.json.

## Component findings

| Scope | Verdict | Finding |
|---|---|---|
| Primitive quotient and actual ramification | PASS, conditional on the admitted chart map | The inertia quotient preserves every source membership condition and normalizes the chart exponent to e_M. |
| Arbitrary-r pivot | PASS | The swapped source frame has a valid chart with the same valuation and e. |
| Whole-intersection equality | PASS | Both inclusions follow from a surviving least Laurent exponent. |
| Exact-J residue and key-form sign | PASS | The residue sign and both zero/negative cases of Mondal's theorem are used correctly. |
| Lexicographic reduction and R/B partition | PASS | Every nonterminal step strictly decreases the stated positive-integer measure; all cases are covered. |
| Two-pole e=2 exclusion | PASS | The sole arithmetic pole pair is excluded at every source degree. |

### Primitive ramification

Start with a raw chart exponent E_chart, pole exponent q_c, and support
indices j in J. For the u-adic Gauss valuation on E=C(u,c)=L(u), the deck
action fixes x,y. Its valuation decomposition group is
\[
D_v=\{\zeta\in\mu_{q_c}:\zeta^{E_{\rm chart}-j}=1
\text{ for every }j\in J\}=\mu_g,\qquad
g=\gcd(q_c,\{E_{\rm chart}-j:j\in J\}).
\]
The residue action is c -> zeta^(-E_chart)c, so its kernel has order
\[
s=\gcd(g,E_{\rm chart})=\gcd(q_c,E_{\rm chart},\{j:j\in J\}).
\]
This is the chart valuation's ramification over its restriction to L, not
the actual normalizer index e_M.

For the admitted generically finite chart map lambda to the finite
normalizer, let t and a be local parameters at the missing prime and its
target image. In characteristic zero the tangential residue maps are
separable. If t composed with lambda has order s, then the chart-map
Jacobian order is s-1, while the normalizer-map Jacobian order is e_M-1.
The chain rule gives
\[
\operatorname{ord}J(\pi\circ\lambda)
=(s-1)+s(e_M-1)=s e_M-1.
\]
The direct chart determinant has order E_chart-1, hence E_chart=s e_M.
The inertia fixed field is C(u^s,c); each source pullback is invariant and
is a Laurent polynomial in u^s,c. Replacing u by v=u^s therefore keeps the
whole intersection, while q_c, E_chart, and every support index divide by
s. The new chart is primitive and its exponent is exactly e_M, not an
upper bound.

### Arbitrary-pole pivot and equality of intersections

Assume in the primitive chart that nu(y)=-r<0, with leading term a u^(-r),
a nonzero. Put N=r+e, choose eta^r=a, and embed
v=y^(-1/r)=eta^(-1)u+O(u^2) in C(c)((u)). This creates the new auxiliary
field L(v)=C(v,x); v is not asserted to lie in the old cover L(u).

At fixed y, implicit differentiation gives
\[
\frac{\partial x}{\partial c}\bigg|_y
=\frac{q u^{e-1}}{y_u}
=-\frac{q}{r a}u^{e+r}+O(u^{e+r+1}).
\]
Since v depends only on y, this is also the derivative at fixed v. Thus
the coefficients of x(v,c) below v^N are independent of c, and the
coefficient at v^N is affine in c with nonzero slope -(q/r)eta^e. Let
psi(v) be the finite Laurent part below N and set C'=v^(-N)(x-psi(v)).
Then C' belongs to L(v), has formal value zero, and has nonconstant affine
residue in c. The identity x=psi(v)+v^N C' gives L(v)=C(v,C'), so
\[
y=v^{-r},\qquad x=\psi(v)+v^{r+e}C'
\]
is an exact chart of the required form in the swapped source coordinates.

For any F in S=C[y,x], expand its pullback uniquely as a finite
sum of v^k F_k(C'). If k_0 is least with F_{k_0} nonzero, its coefficient
reduces to F_{k_0}(alpha c+beta), which is nonzero because alpha is
nonzero and c is transcendental. Hence the old valuation of F is exactly
k_0. This proves both directions of
\[
S\cap C[u,c]=S\cap C[v,C'].
\]
It also proves that nu on L, the actual center M, e_M, and the literal
subring R=C[P,Q] persist. No source output is replaced, and no degree bound
is inferred.

### Exact-J sign input and arbitrary beta

In any polynomial source frame with nonzero constant Jacobian
J(P,Q)=kappa,
\[
d(x\,dy-\kappa^{-1}P\,dQ)=0.
\]
The closed polynomial one-form is exact on A^2. Since P,Q are regular in
the admitted chart, P dQ has no du/u residue. The residue of x dy is
-q beta_e, so beta_e=0. Coordinate swaps only rescale or change the sign
of kappa, so the same argument applies after every pivot.

For the sign step, delta=-nu is a divisorial semidegree with delta(x)=q>0.
Its generic descending Puiseux series is the finite phi plus c x^(-n/q),
where n=q+e. For every nonzero fixed exponent m_i<n, set d_0=q,
d_i=gcd(d_(i-1),m_i), g=d_t, and
K=sum_i (d_(i-1)-d_i)m_i. Mondal's last-key-form factorization has q/g
conjugate factors. Among the q root-of-unity lifts, the d_(i-1)-d_i
lifts first separating at m_i represent (d_(i-1)-d_i)/g distinct factors.
The matching factor has order n because its coefficient contains the
transcendental c. Therefore
\[
\nu(g_{\rm last})=n+K/g=\Sigma/g,\qquad \Sigma=gn+K.
\]
This computes a Laurent key form's value; it does not claim the key form is
in S.

The published Mondal 2017 Theorem 1.4 has exactly the required sign cases.
If Sigma<0, then delta(g_last)>0, so delta is positive on every
nonconstant source polynomial. If Sigma=0, then delta(g_last)=0, so delta
is nonnegative on S. In that case every nonzero member of
I=S intersect C[u,c]={F in S:nu(F)>=0} has value zero. Reduction to the
residue field is injective on I, whose image has transcendence degree at
most one. Both cases contradict P,Q in I and their algebraic independence.
Thus every admitted Keller chart has Sigma>0.

### Decrease, terminal alternatives, and the e=2 end

Use M(q,r)=(q+max(r,0),q) lexicographically. If r<=0, the second
coordinate has constant residue when its value is zero; subtract it once
and obtain positive value. This is (R), and positivity forces
deg(beta)<=q+e-1. If 0<r<q, the pivot sends (q,r) to (r,q), preserving
the first component of M and strictly lowering the second. If r>=q and
q divides r, subtract the leading multiple of x^(r/q) from y; the pole
order falls and the first component strictly decreases, also if the new
value is nonnegative. The only remaining case is r>=q and q does not
divide r, which forces 2<=q<r; this is (B). Thus every step terminates
and the alternatives are exhaustive.

At (B), write q=da, r=db, with d=gcd(q,r), coprime 2<=a<b, and
L_0=ab-a-b>=1. The first support exponent is -r and later exponents are
at most n-1. Hence
\[
K\le -(q-d)r+(d-g)(n-1),\qquad
\Sigma=gn+K\le d(e-dL_0)-d+g\le d(e-dL_0).
\]
Together with Sigma>0, this gives d L_0<e. Since a<=L_0+1,
b<=L_0+2, and L_0>=1, q<2e, r<3e, and
deg(beta)=q+e+r<6e. The finite terminal set and its complement (R) are
exactly as claimed; (R) retains unbounded q.

For e=2, d L_0<2 forces d=L_0=1, hence (q,r)=(2,3). With n=4,
source shears remove the u^(-2) and constant terms, and exact-J residue
gives beta_2=0. The complete chart is
\[
x=u^{-2},\quad
y=A u^{-3}+B u^{-1}+C u+D u^3+u^4z,\quad A\ne0.
\]
The source polynomial
\[
H=y^2-\bigl[A^2x^3+2ABx^2+(B^2+2AC)x+2AD+2BC\bigr]
\]
is monic quadratic in y and expands as H=2Az u+O(u^2). Monic division
gives the unique sum of a_(i,j,k) x^i y^j H^k with j in {0,1}. Its term
values are -2i-3j+k. Ties at fixed k force the same i,j; ties across
different k have distinct powers of transcendental z. Thus there is no
leading cancellation. Every nonconstant chart-regular source polynomial
lies in H S up to a constant. Writing P=p_0+HU and Q=q_0+HV makes H
divide J(P,Q), contradicting a nonzero constant Jacobian. This exclusion
is all-degree and does not exclude (R) or the e>=3 members of (B).

## Conditional suffix and nonclaims

- The chart reduction is source-preserving for every actual prime admitted
  in the stated form. The separate per-prime chart-admission construction,
  including its full source-to-normalizer map, remains an imported input and
  must stay separately frozen and reviewed.
- The regular-coordinate alternative (R) is not excluded and its q is
  unbounded. For e>=3, the finite arithmetic domain (B) is not itself
  excluded. There is no bound on source-output degrees or delays.
- No conclusion about W16 or JC2 follows. A local key-form sign or finite
  terminal set is not a source-polynomial contradiction beyond the cases
  proved above.

**CONDITIONAL SUFFIX THAT SURVIVES:** The source-field chart equality,
exact-J coefficient restriction, key-form sign implication, lexicographic
reduction, and all-degree e=2 two-pole exclusion all survive under the
stated actual chart-admission premise.

**UNNECESSARY DEPENDENCIES:** None of the prior profile exclusions or
numerical checks is used. I did not run the candidate's checker; it cannot
certify the published sign theorem or the whole-intersection equality.

**REOPENING CONDITION:** Reopen only if the admitted chart fails to map
generically to the same actual normalizer prime, if its raw determinant
order does not satisfy E_chart=s e_M, or if a source pullback escapes
C[u^s,c]. The sign route would also reopen if either published theorem's
frozen hypotheses or the computed Puiseux prefix differed.
