# Independent review of Theorem C3

**Disposition: PASS, conditional on the named author-proof inputs.** I found no unsupported bridge in C3's uniform (f\le2), (f=2), or same-image budget arguments. This is an independent check of the deductions in C3, not an independent re-proof/certification of every imported theorem listed below. The result is conditional on those inputs applying to the same original plane Keller map and its full finite normalization.

## Scope and status

Reviewed C3 in `docs/cubic-ramification-and-residue-cover-bound.md` §§1–6 at base `6f8ca69e26999ebcb016c442c5de96afbaf3fb96`. The immediate consumer is the conditional packet `research/jobs/COVERING_GLOBAL/r4-residue/e3-f2-source/result.md`; I use it only to identify the C3-dependent claim being consumed and do not audit its carrier-transfer argument a second time.

The source note labels C3 **PROVED HERE** as an author paper argument and says independent review was pending. My independent pass below is separate from that author status and remains conditional on QS, QSE, ZC, the entire-boundary budget, PF/IB, and their cited plane inputs. It proves no unrestricted JC2 implication: the hypothesis is an actual (e=3,f=2) component on an original plane Keller source, and the conclusion is only its residue-map/budget restriction and μ lower bound.

## Exact source freeze

Base commit: `6f8ca69e26999ebcb016c442c5de96afbaf3fb96` (the checked-out `HEAD` is later, so all cited documentation below was read with `git show BASE:path`). Git blob IDs pin those exact committed file contents:

| Base source | Git blob |
|---|---|
| `docs/cubic-ramification-and-residue-cover-bound.md` | `afecead4728be5d192da81f6c0a1ae5e32818901` |
| `docs/ramification-controls-normalization-singularities.md` (QS/QSE) | `c0324b290859ba0d8cfe43e72a3001b3a098d682` |
| `docs/zero-correction-cyclic-germs.md` (ZC and endpoint adapter) | `2219efede00e73c3dfb95a7383eb5c817b4b79d9` |
| `docs/normalization-boundary-budget.md` (BUDGET) | `dc3f4f7c8bb98e94d0b5b89971c089873f6771bb` |
| `docs/uniform-small-support-monodromy.md` (PF, IB) | `7942fb5520256ed20d67aeda5bd7df14f2c6f6b8` |
| `docs/plane-boundary-and-fibers.md` (actual source compactification) | `7edf4faf45336a9cb9dc681aec15e014e77e0381` |

The consumer packet at review time has SHA-256 `b9cc60b7fc23748110b79930779de567ab8fc740fe920409b83e86c982ea94ee`. This hash is a locator for the exact worktree input, not a claim that the packet was part of the base commit.

## Imported inputs and scope check

For one fixed original Keller map, QS supplies that each reduced missing-boundary component is a smooth affine line, that each has at most one affine singular point of the finite normalization, and that an (e=3) singular point has local quotient (1/2(1,1)). QSE specializes the (n=e-1=2) case: at that point (k=1), the selected individual image branch has one pair ((m,2m-1)), and ((\ell,b)=(2m,2m-3)), (m\ge2). ZC says (b=0) is precisely the smooth cyclic local model; the selected branch is handled point by point, so separate branches at a plane-curve collision are not conflated.

BUDGET gives, on this same full normalization, (\ell=e k+b), (b\ge0), finite support, and
\[
\mu=1+\sum_j e_j f_j+\sum_{j,t} b_j(t).
\]
PF gives the closed-point fiber count including all distinct image curves and all corrections; IB says that if the branch locus has one irreducible curve, that curve's normalization is noninjective. These are the needed global inputs for the μ bound; BUDGET alone would not supply IB or the pointwise contradiction.

The plane adapter is source-specific. Orevkov, [*On three-sheeted polynomial mappings of \(\mathbf C^2\)*](https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf), English translation, Lemma 2.1 (1987, pp. 2–4 of the PDF), applies before a sheet-degree restriction: after resolving the actual original-plane map by blowups over source infinity, each connected affine-boundary piece is a linear chain whose endpoint meets the infinity boundary, with the dicritical at that endpoint and the other chain curves contracted. Borisov, [*On the Stein factorization of resolutions of two-dimensional Keller maps*](https://people.math.binghamton.edu/borisov/documents/papers/ampleramification.pdf) (2015), Theorem 3.4, gives at most one additional affine cyclic quotient point (A_i) on each type-3/dicritical curve. Its common point (A) lies over target infinity and is not an affine point of the boundary component used here. Thus the local endpoint argument and the “at most one singular point on this affine (E)” premise are used on the same original source. Borisov Theorem 3.5's power-map assertion is not needed for C3's RH count.

## Independent local audit

For smooth source points of rank one, RC yields (k=1). In the tangential case write (E:z=h(w)), (h(w)=c w^m+\cdots), (m\ge2); from (G_w=(z-h(w))^2a), the exact leading orders on (E) are (m) and (2m+1), while \(\ell=2m+1\). The leading coefficient of the second restricted coordinate is a nonzero multiple of \(\int_0^1(1-t^m)^2dt\). Hence the branch has pair \((m,2m+1)\) and \(b=2m-2\). The non-tangential rank-one case is the cyclic model and is smooth with (k=1,b=0\).

At smooth rank zero, choose (E=(u=0)). Since (\operatorname{Jac}(F,G)=u^2\cdot\text{unit}), the quadratic initial forms have Jacobian a nonzero multiple of (u^2). Comparing its (uv) and (v^2) coefficients forces both (v^2) coefficients of (F_2,G_2) to vanish; the (u^2) coefficient then makes the residual linear forms independent. A generic target linear form therefore has quadratic part (u(\alpha u+\beta v)), \(\beta\ne0\), and can simultaneously be generic on the chosen image branch. Its zero germ is a node; in exact analytic coordinates (f=ab), with (E:a=H(b)), (H=c b^l+\cdots), (l\ge2\).

The Jacobian equation is
\[
b g_b-a g_a=(a-H(b))^2A_0(a,b),\quad A_0(0,0)\ne0.
\]
After subtracting the convergent diagonal series in (ab=f), the Euler operator (b\partial_b-a\partial_a) gives the first weighted part of (g) as
\[
A_0(0,0)\left(-\frac{a^2}{2}-\frac{2c,ab^l}{l-1}+\frac{c^2b^{2l}}{2l}\right).
\]
On (E), its (b^{2l}) coefficient is (-A_0(0,0)c^2(l+1)^2/[2l(l-1)]\ne0\). Thus the exact orders are (\operatorname{ord}_E f=l+1) and (\operatorname{ord}_E g=2l). Finite-map colength is the axis-intersection sum (\ell=\operatorname{ord}g(a,0)+\operatorname{ord}g(0,b)=2+2l\). Since both orders are divisible by the local normalization degree (k),
\[
k\mid\gcd(l+1,2l)=\gcd(l+1,2),
\]
so (k=1) or (2). For (k=1), (m=l+1\ge3), and the first characteristic exponent is (2m-2) (later exponents may occur); (\ell=2m,b=2m-3\). For (k=2), (l) is odd, (m=(l+1)/2\ge2), and the branch orders downstairs are (m,2m-1), coprime, so there is exactly one Puiseux pair; (\ell=4m,b=4m-6\). This verifies the rank-zero alternatives, including (k=1), which cannot be omitted when recognizing branches.

Combining these cases with QSE gives an exhaustive rule at a singular selected branch of type ((m,2m-1)): it can arise only from a smooth rank-zero point with (k=2), or the unique singular point of (X) with (k=1). Smooth selected branches have (k=1,b=0\). The other singular smooth-source alternatives have first characteristic exponent (2m+1) or (2m-2), so cannot be confused with ((m,2m-1)). The argument compares intrinsic branch type, not coefficients chosen in unrelated coordinates.

## Uniform residue-degree and (f=2) audit

For any critical value (q\) of the fixed polynomial (\psi:E\simeq\mathbb A^1\to D^\nu\simeq\mathbb A^1), every point above (q) selects the same individual normalized target branch. The local rule just checked gives local degrees only (1) (at a singular (X)-point of that branch) or (2) (at a smooth rank-zero point). QS allows at most one singular point on this (E). If (c(q)) counts the degree-two points and (a(q)\in\{0,1\}) the degree-one point, fiber degree gives
\[
f=2c(q)+a(q).
\]
A singular point cannot lie over two distinct (q)'s. Polynomial RH, including every finite critical point, is
\[
\sum_{t\in\mathbb A^1}(k(t)-1)=f-1.
\]
If (f>1) is even, every critical value has (a(q)=0,c(q)=f/2). If there are (s\) such values, RH gives (s f/2=f-1), or (s=2-2/f), which is integral only for (f=2). If (f>1) is odd, every critical value has (a(q)=1,c(q)=(f-1)/2); there can be at most one such value, but it contributes only ((f-1)/2<f-1) to RH. Contradiction. Therefore (f\in\{1,2\}), uniformly, with no degree cutoff.

When (f=2), the polynomial derivative has one simple root and affine coordinates put (\psi=t^2\). At its unique critical point (k=2), so the smooth rank-zero row supplies (m_0\ge2,\ell=4m_0,b=4m_0-6\). If (X) had a singular point on (E), its local degree would be one; the other point in its degree-two \(\psi\)-fiber would also have degree one and select the same branch type ((m,2m-1)), hence would also have to be singular by the exhaustive local rule. This contradicts QS. Thus (X) is smooth along all of (E), and all other finite points have (k=1\).

For (q\ne q_0\), the two preimages cannot select a branch of type ((m,2m-1)), since both are smooth with (k=1\). Their selected branch is the same intrinsic branch, so their local corrections equal its intrinsic value \(\beta(q)\). The alternatives give \(\beta=0\) for a smooth branch, (2m-2\) for the rank-one smooth branch, and (2m-3\) for the rank-zero (k=1\) branch; only finitely many values are nonzero. Consequently
\[
3f+\sum_t b(t)=6+(4m_0-6)+2\sum_{q\ne q_0}\beta(q)
=4m_0+2\sum_{q\ne q_0}\beta(q)\ge8.
\]
This verifies the full finite contribution. The projective completion of (t^2\) has simple ramification at (q_0) and at infinity; the latter is not a finite (t\)-term in BUDGET.

## Same-image aggregation and \(\mu\ge11\)

Fix the distinct image curve (D\) and its normalization (D^\nu\) supplied by one (e=3,f=2\) component. No (q\ne q_0\) on (D^\nu\) can select type ((m,2m-1)), by the preceding smooth (k=1\) rule. Therefore every other (e=3,f=2\) component over this same (D\) has its critical value at this same (q_0\). An (e=3,f=1\) component over (D\) has local degree one everywhere; over (q_0\) it must be the QSE singular case, with correction (2m_0-3\), and elsewhere it has correction \(\beta(q)\). Its contribution is (3+(2m_0-3)+\sum_{q\ne q_0}\beta(q)=2m_0+\sum\beta(q)\). Each (f=2\) component contributes twice this amount. With (d_3(D)=\sum_{j:D_j=D,e_j=3} f_j\), summing yields exactly
\[
\sum_{j:D_j=D,e_j=3}\left(3f_j+\sum_t b_j(t)\right)
=d_3(D)\left(2m_0+\sum_{q\ne q_0}\beta(q)\right)\ge4d_3(D).
\]
This aggregation retains coincident plane image points with distinct normalization preimages; it does not merge their branch marks.

For the degree conclusion, the one (f=2) component costs at least eight in BUDGET, so \(\mu\ge9\). If \(\mu\in\{9,10\}\), the rest of the nonnegative budget is at most one. Hence there is no second ramified boundary component on a different image curve (each would cost (e f\ge2\)); the branch locus has a sole irreducible component (D\). IB forces (D^\nu\to D\) to identify two normalization points, say (r_D(v)\ge2\). In PF, the branch-boundary weight on (D\) is at least (e f=6\), so (m_D r_D(v)\ge12>\mu\); nonnegative corrections only increase the subtracted boundary contribution. The pointwise fiber formula would give a negative number of original preimages, impossible. Therefore \(\mu\ge11\).

## Review conclusion and non-claims

**Independent C3 pass:** the local table, uniform polynomial-map/RH count, complete (f=2) map and finite marks, same-image aggregation, and conditional \(\mu\ge11\) consequence follow from the cited inputs as stated. No first unsupported bridge found. The input theorems remain their separately labeled author-proof dependencies; this review does not turn them into independently certified facts beyond checking that their stated conclusions and source hypotheses match C3's uses.

No claim is made about existence of such a Keller map, elimination of the (f=2\) case, remaining carrier marks, any R4/R6/R7 transfer, a degree bound for Keller maps without this component, or unrestricted JC2. The finite model in C3 §7 is expressly non-Keller and does not affect this conclusion.
