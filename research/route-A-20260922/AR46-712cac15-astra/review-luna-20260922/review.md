# Independent Luna proof audit: AR46 quartic/sextic chart integrality

Date: 2026-09-22  
Reviewer: Luna (clean-room substantive audit)  
Base: `c09b0bb9736cc539cae319fd15c13e73a51c3f89`  
Frozen proof SHA-256: `827df1047fefbe426e5d958fce3ef08836db344ed5dcbd2bc78af507dbda739b`  
Frozen checker SHA-256: `b70df7de184c1978d5e9b2c39c66f7fe71791991f253e939ac1f37ea053ec395`

## Verdicts

* Mathematical validity of Theorems 1--2 and Sections 2--8: **PASS** at the literal chart scope stated in `proof.md`.
* Theorem 5: **PASS** at its separate monic polynomial-coefficient scope.
* Actual-source applicability: **PASS-WITH-SCOPE** only. The reviewed W16 adapters do not imply the AR46 degree-((4,6)) or even-Magnus hypotheses.
* Dependency closure: **PASS-WITH-SCOPE**. The algebra is self-contained once the literal chart is supplied; the source handoff remains conditional on the reviewed W16 hypotheses and on the extra AR46 chart conditions.
* Computation: **EXACT-COMPUTATION-SCOPED PASS**, independently replayed below. The checks do not certify the formal-series argument or source coverage.
* Novelty: **OPEN/UNRESOLVED**. The packet itself correctly makes no novelty claim.

**Overall status: INDEPENDENT-PASS-WITH-SCOPE.** No unsupported inference was found inside the claimed chart theorems. This is not a Route-A closure or a universal source theorem.

## Reviewed scope and frozen inputs

I read the complete frozen `proof.md`, `check_exact.py`, packet metadata, the reviewed W16 `SOURCE-ADMISSION` proof/review, and the reviewed W16 `DEGREE-COVERAGE` result/review. The checkout had unrelated pre-existing worktree edits; none was used as AR46 input or changed by this review. The only review artifacts are this report and the clean-room oracle at `independent_oracle.py`.

The AR46 convention is

\[
 J_{(u,c)}(F,G)=F_uG_c-F_cG_u.
\]

It is the negative of W16's `(c,u)` convention. The sign is absorbed by the nonzero constant in every monomial-Jacobian statement and does not affect the retained-reciprocal argument.

## Independent reconstruction of Theorems 1--2

### Leading coefficients and formal support

For `deg_c F=4`, `deg_c G=6`, with leading coefficients `a,b`, the `c^9` coefficient of `J_(u,c)` is `6a'b-4ab'`. Since the Jacobian is in `C[u]`, this vanishes and gives `(b^2/a^3)'=0`. Unique factorization in `C[u]` gives `a=alpha h^2`, `b=beta h^3`; constant target rescalings are legal and preserve `C[F,G]`.

For the more general Lemma 3, take `E=C(u,theta)`, `theta^d=a`, and the formal root `f=F^(1/d)=theta c+...`. Formal inversion gives a unique Laurent expansion of `G` in powers of `f`. Holding `f` fixed is holding `F` fixed, hence

\[
 (\partial_uG)|_f=G_u-G_cF_u/F_c=-\rho/F_c.
\]

The right side has `f`-degree at most `1-d`; all nonnegative-power coefficients therefore have zero extended derivative. The constants of the finite function-field extension `E/C(u)` are exactly `C`, so those coefficients are complex constants. Negative powers have no polynomial part in `c`, yielding the displayed Magnus expansion. If `h` is nonsquare, `s^2=h` has the involution `s\mapsto-s`; uniqueness sends `f\mapsto-f`, so the odd exponents `5,3,1` vanish. The remaining support is exactly Theorem 2's even sector. This argument uses no polynomiality of `s` or `sc` and does not delete zeros of `h`.

### Target normalization and field centering

The shears `G\mapsto G-bF`, `F\mapsto F+2d/3`, and constant subtraction are polynomial target automorphisms. The binomial remainder after the `F+2d/3` shift has negative `c`-degree, so the pure form `G=[F^(3/2)]_+` follows lawfully.

Over `E=C(u,s)`, `s^2=h`, the affine field variable

\[
 t=sc+a_3/(4s^3)
\]

gives `F=t^4+p t^2+q t+r`, with `p,r\in C(u)` and `q^2\in C(u)`. The affine change preserves polynomial-part extraction at infinity. Direct expansion gives the stated `B0`; the Jacobian transforms by `J_(u,c)=sJ_(u,t)`, so the latter is independent of `t`. No claim is made that `t` is a polynomial coordinate.

### Coefficient identity and universal resultant

Re-differentiating with `v=p^2-4r`, `k=qv`, `L=v^2-8pq^2` gives

\[
J(F,B_0+\eta)=-4\eta't^3-\tfrac34k't^2
 +(\tfrac3{32}L'-2p\eta')t
 +\tfrac3{16}(kp'-4q^2q')-q\eta'.
\]

Thus `eta,k,L` are constants in the pure case. `q=0` would make every term vanish, contradicting the nonzero Jacobian. The independently replayed identities

\[
4W^3-12FW+8G-3q^2=0,
\]

and (4.3) are exact, with `W=t^2+p/2`.

For the resultant in Section 5, the weights `wt(W)=2`, `wt(z)=3` give total resultant weight at most `42`. The top forms are `4W^3-3z^2` and `16z^2W^4-16z^4W`; at `z=1`, their resultant is

\[
4^4\prod_i(-4w_i)=256(-64)(3/4)=-12288.
\]

Therefore the universal resultant has `z`-degree `14` and constant leading coefficient `-12288`, including `k=L=0`. Substitution of the common root `W` makes `R(q)=0`, so `q` and then `H=q^2` are integral over `C[F,G]`. Since `H\in C(u)\subset\operatorname{Frac}C[u,c]`, normality gives `H\in C[u]`. If `H` were constant, then `q,v,p,r` would all be constant and the Jacobian would vanish. Hence `H` is nonconstant; its own polynomial equation gives a monic equation for `u` over `C[F,G,H]`, and transitivity gives `u` integral over `C[F,G]`.

This proves Theorem 2 for arbitrary `rho(u)\ne0`; Theorem 1 follows by the involutive support restriction. No resultant coefficient depending on a parameter is inverted.

### Polynomial descent and the degree-four certificate

Equation (4.2), together with `H` integral, makes `W` integral over `C[F,G]`. Because `W\in C(u,c)` and `C[u,c]` is normal, `W\in C[u,c]`. At any root `u_0` of `H`, take a prime in the finite integral extension containing `q`; `q^2=H` forces `q` to reduce to zero. Reducing (4.3) with `c` retained as a transcendental gives `2k^2=0`, hence `k=0`; then `v=0`, `r=p^2/4`, and

\[
V=F-W^2=qt,\quad F=W^2+V,\quad
G=W^3+\tfrac32VW+\tfrac38H,\quad V^2=HW+\ell.
\]

The use of a prime/valuation is legitimate after extending from the coefficient-field normalization to the polynomial variable `c`; no specialization of `c` or division by a value of `q` is needed. Since `V` is polynomial and linear in `c`, writing `V=Z(u)c+D(u)` gives `Z^2=hH` and `rho=-3ZH'/8`; all these entries are polynomial. The second resultant (6.3) has leading term `-3T^4`, so after substituting the nonconstant polynomial `H(u)` it gives the explicit monic equation of degree `4 deg H` claimed in (6.4).

### Exact monomial-Jacobian classification

If `rho=kappa u^(a-1)`, the polynomial identity `ZH'=constant*u^(a-1)` forces every root of `Z` and `H'` to be zero. Hence `Z=c_0u^l` and `H=beta u^n+gamma`. The divisibility `H\mid Z^2` forces `gamma=0`, `1\le n\le2l`, `l\ge1`, and gives exactly (7.1). Conversely, the three stated divisibilities make `W=(V^2-ell)/H` polynomial; (6.1) then gives polynomial degrees `(4,6)`, leading coefficients `h^2,h^3`, and the claimed Jacobian. Expanding `(W^2+V)^{3/2}` at infinity and using `V^2=HW+ell` confirms the pure sector.

For `h=1`, polynomial centering makes `p,q,r` polynomial. The relation `pH=-2ell` and nonconstant `H` force `p=ell=r=0`, yielding (7.2) and, for monomial Jacobian, `q=lambda u^l`, `a=3l`. This is a classification of the even branch only.

## Theorem 5, audited separately

For `G=B0+epsilon t+eta` with `p,q,r\in C[u]`, `epsilon\ne0`, the `t^2` and `t` coefficients give constants

\[
 k=qv-\tfrac43\epsilon p,\qquad
 l=v^2-8pq^2+\tfrac{32}3\epsilon q.
\]

If `q` is constant, the first relation makes `p` linear in `v` and the second is a nonzero monic quadratic equation for the polynomial `v`; therefore `v,p,r` are constant and the Jacobian is zero. If `q` is nonconstant, elimination gives

\[
 (v-3q^3/\epsilon)^2=D(q),\qquad
 D(T)=9T^6/\epsilon^2-6kT^2/\epsilon-(32/3)\epsilon T+l.
\]

`D` is not a square: a cubic square root has successively zero quadratic, linear, and constant coefficients from the `T^5,T^4,T^3` terms, but then cannot produce the nonzero `T` coefficient. A nonsquare even-degree polynomial over `C` has at least two distinct odd-multiplicity roots. Since the factors `q-r_i` for distinct roots are coprime, the square `D(q)` forces each selected `q-r_i` to be a square up to a constant. Thus `A^2-B^2=r_2-r_1\ne0`, making `A\pm B` units and forcing `q` constant, contradiction. Theorem 5 is therefore valid exactly as stated; its polynomial-coefficient hypothesis cannot be silently extended to rational `p,q,r`.

## Independent exact computation

I ran the author checker with the requested SymPy environment:

```text
/Users/ert/code/infra/.venv/bin/python research/route-A-20260922/AR46-712cac15-astra/check_exact.py
```

It passed all 37 advertised checks and reproduced both frozen file hashes. This remains author computation only. I also ran the clean-room oracle `review-luna-20260922/independent_oracle.py`, which reconstructs (4.1)--(4.3), both resultants, the nonsquare calibration, the monic even monomial family, and the Theorem 5 square obstruction without importing `check_exact.py`:

```text
PASS-INDEPENDENT-EXACT-ALGEBRA
resultant_degree=14, resultant_leading_coefficient=-12288
```

These exact calculations are behavioral checks, not independent evidence for the formal Laurent expansion, normality argument, or BGV adapter.

## Actual-source applicability and first gap

The reviewed `W16-SOURCE-ADMISSION` result is valid at its explicit conditional scope: an actual smooth affine `V=X\cup M` with reduced `M=A^1` supplies the same-carrier chart, literal substitution, polynomial pullbacks, `n=q+e`, and the normality/RL ring direction. The reviewed `W16-DEGREE-COVERAGE` result is also valid at its narrower scope: legal source re-selection gives pure-power chart leading coefficients and the constrained Laurent first face, but leaves the nonlinear remainder range and general degree coverage open.

Those inputs do **not** imply the AR46 hypotheses. Even if an admitted chart happens to have `(deg_c A,deg_c B)=(4,6)`, the W16 normalization has

\[
\operatorname{lc}_c A=u^{4n}=(u^{2n})^2,
\qquad
\operatorname{lc}_c B=u^{6n}=(u^{2n})^3,
\]

so the normalized `h=u^{2n}` is a square in `C(u)`. The nonsquare theorem is therefore unavailable for the actual normalized W16 chart. The even-Magnus identity (1.1) is an additional condition; W16 does not prove that the fifth/third/first formal coefficients vanish. Theorem 5 also does not fill this gap: it requires monic `F` and polynomial `p,q,r`, whereas nonconstant square-leading centering can leave rational coefficients and the full `B5/B3` odd sector.

Moreover, W16 degree coverage does not force `(4,6)` at all; its reviewed residual permits arbitrary nondividing degree pairs and interacting nonlinear corrections. Thus the first unsupported actual-source implication, if one attempted to read Section 11 as universal, is:

```text
reviewed W16 source admission/degree control
  -> a degree-(4,6) chart satisfying the even-Magnus hypothesis (or nonsquare h).
```

The packet explicitly disclaims this implication, so it is a scope boundary rather than a bad bridge in the asserted AR46 theorems. Once the literal substitution (11.1) and Theorem 1 or 2 hypotheses are independently supplied, the RL conclusion is valid: `u^q` is integral over the normal image of `C[x,y]` and lies in its fraction field, forcing `1/x` into `C[x,y]`, a contradiction.

## Conditional suffix, non-claims, and reopening condition

The following survives independently:

1. Theorem 1 proves `u` integral for every abstract quartic/sextic chart with nonsquare normalized `h`, arbitrary nonzero `rho(u)`, and no boundary-coordinate assumption.
2. Theorem 2 and the degree-four certificate prove `u` integral for every chart satisfying the even support identity, including square `h`.
3. Theorem 5 excludes its isolated linear odd-term monic subcase.
4. The exact monomial-J classification and monic even corollary remain conditional structural classifications.
5. The retained-reciprocal consumer is valid for any actual source supplying the literal chart and one of these integrality hypotheses.

No universal square-leading theorem, odd-sector exclusion, W16 degree coverage, source-to-chart theorem for all Keller pairs, trace producer, JC2 proof, or novelty claim follows. Reopen the source application only with a proof of the even-support/odd-sector condition for the actual square-leading chart, a different integrality theorem preserving the literal target ring, or a source-faithful degree adapter.

## Required audit fields

```text
VERDICT: INDEPENDENT-PASS-WITH-SCOPE
REVIEWED SCOPE: Theorems 1--2, Sections 2--8, Theorem 5, and the conditional RL handoff
FIRST BAD BRIDGE: none inside the asserted chart theorems; first missing source implication is W16 -> degree-(4,6) plus even-Magnus support
EVIDENCE: clean-room reconstruction above; exact oracle PASS; W16 source and degree reviews read at their frozen scopes
REPLACEMENT ARGUMENT: none needed for the claimed chart results
CONDITIONAL SUFFIX THAT SURVIVES: Theorems 1--2, polynomial descent, monomial classification, Theorem 5, and literal RL under their explicit hypotheses
UNNECESSARY DEPENDENCIES: GT non-plane packet, global etale/free-cover claims, trace regularity, and any approximate-root coordinate assertion
NON-CLAIMS: universal source coverage, square-leading odd sector, Route-A closure, JC2, novelty
REOPENING CONDITION: supply an actual-source degree-(4,6) adapter with even support or prove a replacement theorem for the square-leading odd sector while preserving C[F,G]
```
