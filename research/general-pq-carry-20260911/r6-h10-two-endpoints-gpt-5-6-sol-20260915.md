# R6-4: exact critical models, a sparse-gluing obstruction, and full endpoint transfer

15 September 2026. **AUTHOR PROOF, unreviewed**, of the explicitly scoped lemmas below; **OPEN** for the requested exclusion of both exceptional families. Hypotheses for the H5 statements: characteristic zero; coprime integers `2 <= m < n`; the literal full support and BOTH prescribed faces of H5 with `h=m,n`; `c*lambda*kappa != 0`; the reviewed slope-three Newton conclusion when explicitly used. The sparse-gluing theorem has ADDITIONAL deformation-degree hypotheses, not proved for an arbitrary marked pair. No H9, B16, or JC2 promotion is made.

## Working packet

TERMINAL CLAIM: no single fully supported pair realizes the two marked ends on `n=4m-1` or `2n=5m-1`.
ESTABLISHED HERE: legal normalization of both faces; uniform exact polynomial models of the local exceptional equations; a simple-root obstruction to their one-step/two-step rational gluing; invertible whole-coefficient endpoint transfer; an explicit complete projected controller system at both calibrations.
FIRST GAP: the unrestricted mixed-order coefficients of the SAME F,G can contribute to the source. They cannot be deleted, nor have they been proved incompatible. The sparse-gluing theorem does not remove them.
FALSIFIER: a missing resonance, a lost zero stratum, a wrong source multiplier, a regular sparse lift contradicting Theorem 3, or a full supported nonzero-source solution.
FORBIDDEN INFERENCES: local solvability implies global descent; sparse-lift obstruction excludes all lifts; endpoint interpolation implies Keller compatibility; finite tests prove the all-m assertions; F-only periods impose G; a count of variables decides a system.
CHECK: `check_r6_h10_two_endpoints.py`, 41 substantive PASS, 0 FAIL, 3.050 s, SymPy 1.14.0, with a 55-second deadline. No Groebner basis or msolve was run.

## 0. Provenance and delivery

Read `AGENTS.md`, `docs/target.md`, `PLAN.md`, `packets/preamble.md`, and the requested H10 main/v1/newton chain, U1 and H6. Main was `e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8` in the connector comparison. All paths below are relative to this notes directory.
The three reviews are `controller-uniform/reviews/r3-h10-universal-endgame-astra-opus.md`, `-opus-2.md`, and `-opus-3.md`. Their stated scopes, not historical unqualified claims, are used.
U1 is `u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md`, sections 2-6; H6 is `h6-uniform-coverage-astra-20260914.md`, sections 2-3. H5 support is `r3-h5-decide-23-gpt-6-astra-pro-20260914.md`, section 1. Its old fixed-case OPEN header is not a current status assessment.
The newest H10 branch comparison was two commits ahead of its merge base and 57 behind main. Read its modified main note, sections 9-12, its `-r4-newton-periods.md`, and its `-r4-local-continuation.md` (blob `68cc80b17e3310d9cf4f8120c03ecb7801ac988d`). The latter is a 35-line checkpoint, not the retained full proof/checker payload it mentions. I do NOT certify its exhaustive local classification from that summary. Section 2 below independently constructs the advertised critical local models, including the stated cubic.
`t9-h10-exceptional-systems-20260915.md` returned 404 when requested on main. No controller elimination certificate was available in that read; none is inferred.
Delivery branch: `worker/r6-h10-two-endpoints-gpt-5-6-sol-20260915`. These files are pushed through the GitHub connector; no write is made to main or max.

## 1. The full two-face normalization and the two exact source equations

The source support is

    E_h = {(a,b) >= 0: 2a-b <= 6h, 2b-3a <= 6h}.

Its two prescribed faces are

    [x^3(x*y^2-lambda)^15]^h,
    [y(x^2*y^3-c)^2(x^2*y^3-4c)]^(3h).

**Lemma 1.** Both parameters may simultaneously be set to one without removing any allowed coefficient stratum. Set

    x=(c^2/lambda^3) X, y=(lambda^2/c) Y,
    Pnew=(c*lambda)^(-6m) P(x,y),
    Qnew=(c*lambda)^(-6n) Q(x,y).

Indeed the two face variables scale by `lambda` and `c`, respectively. BOTH faces acquire the same scalar `(c*lambda)^(6h)`, which the target scaling removes. Support is unchanged, and

    kappanew=(c/lambda)*(c*lambda)^(-6(m+n))*kappa != 0.

Every operation has its explicit inverse because `c*lambda != 0`. All other coefficients may still vanish. In particular this does NOT justify also setting the remaining normalized kappa to one. QED.

In the chart `x=u*v^2, y=v^-1`, the determinant is -1. Write `F=sum f_j(u)v^j`, and similarly G. For h=m or n, every row has EXACT bounds

    -3h <= j <= 6h,  a_j=max(0,ceil(j/2)), d_j=6h+2j,
    u^a_j divides f_j, deg_u f_j <= d_j.                         (1)

The inverse monomial is `x^a y^(2a-j)`; (1), not field invariance, supplies descent. Let `B=u(u-lambda)^5`, `L(z)=(z-c)^2(z-4c)/z`. Both faces say

    f_(6h)=B^(3h), [u^d_j]f_j=[z^j]L(z)^(3h).                 (2)

In particular `f_(-3h)=(-4c^3)^(3h)`. Keep zero values among the other face coefficients.
At the finite root put `delta=u-lambda`, `z=delta^3 v`, and

    f=delta^(3m) F(lambda+delta,delta^-3 z),
    g=delta^(3n) G(lambda+delta,delta^-3 z).

The reviewed Newton cuts make these formal power series in delta, with Laurent-polynomial z coefficients. Direct chain rule gives

    (3m f-delta f_delta)g_z-(3n g-delta g_delta)f_z
                     =kappa delta^(3(m+n)-2).                 (3)

At the OTHER end set `epsilon=1/u`, `v=epsilon^2 z`, and `F=epsilon^(-6m) fbar`, `G=epsilon^(-6n) gbar`. The determinant of `(z,epsilon)->(u,v)` is +1, hence

    epsilon J_(z,epsilon)(fbar,gbar)+6m fbar gbar_z
             -6n fbar_z gbar=-kappa epsilon^(6(m+n)+1),
    fbar(z,0)=L(z)^(3m), gbar(z,0)=L(z)^(3n).                 (4)

These are equations on the same pair, not separately selected local solutions.

## 2. Uniform exact local polynomial models on BOTH exceptional families

For a positive integer p and `tau=delta^p`, define

    D(f,g)=(3m f-p tau f_tau)g_z-(3n g-p tau g_tau)f_z.

The following are actual identities, not finite-order formal approximations. They concern the normalized local problem at a repeated angular root, NOT the full sextic H5 angular form or either global face.

**Theorem 2A.** For every `m>=2`, let `n=4m-1`, `p=3m-1`, `q=n/m`. Then

    f=z^(4m)+tau*z,
    g=sum_(k=0)^4 binom(q,k) tau^k z^(n(4-k)),
    D(f,g)=-binom(q,4) tau^5 != 0.                           (5)

Proof: the displayed g is the first five tau coefficients of `f^q`. The ENTIRE formal power `f^q` is annihilated by D. Thus rows 0 through 4 vanish. There are no rows above 5. The last row comes only from `f_1=z`, `g_4=binom(q,4)`, and `3m-p=3n-4p=1`; it equals the stated constant. Since `3<q<4`, it is nonzero. Finally `5p=3(m+n)-2`, as required in (3). QED.

**Theorem 2B.** For every odd `m>=3`, put `n=(5m-1)/2`, `p=(3m-1)/2`, `q=n/m`. Define

    C_k(b)=[t^k](1+t+b*t^2)^q,
    f=z^(5m)+tau*z^(n+1)+b*tau^2*z,
    g=sum_(k=0)^5 C_k(b) tau^k z^(n(5-k)).

Then

    D(f,g)=6m C_6(b) z^n tau^6-b C_5(b) tau^7.                (6)

Every root of `C_6(b)=0` has `b*C_5(b)!=0`, and so gives an exact nonzero-source polynomial local model for (3), since `7p=3(m+n)-2`.

Proof of (6): rows through 5 vanish by comparison with the exact homogeneous series `f^q`. Its omitted sixth coefficient is `C_6 z^-n`; applying the leading operator and subtracting gives `6m C_6 z^n` (use `3n-5p=1`). The seventh row is the Wronskian of `b*z` and `C_5`, with both radial coefficients equal to one. No higher rows occur.
For the nonvanishing assertion divide by the nonzero `binom(q,3)` and write

    P(b)=C_6/binom(q,3)
        =b^3+(3/2)(q-3)b^2+(q-3)(q-4)b/4
                         +(q-3)(q-4)(q-5)/120,
    R(b)=C_5/binom(q,3)=3b^2+(q-3)b+(q-3)(q-4)/20.

The determinant of the Sylvester matrix with rows formed from two shifted copies of the four coefficients of P and three shifted copies of the three coefficients of R is

    Res_b(P,R)=-(q-4)(q-3)^2(2q-3)^2(2q-1)/6000.             (7)

This follows by expansion of that explicit five-by-five determinant (also independently checked). For `2<q<5/2` it is nonzero, as is `P(0)`. The monic cubic has a complex root, and EVERY root has the required nonvanishing. This is a uniform polynomial identity proof, not extrapolation from sample m. QED.

At `(m,n)=(3,7)` these formulae give exactly

    C_6=7(162b^3-162b^2+45b-4)/6561,
    C_5=7(54b^2-12b+1)/729.

Thus the cubic in the worker checkpoint is independently recovered. Its existence claim at this critical local scope is confirmed; its exhaustive all-H classification is not certified here.

## 3. A rigorous sparse-gluing obstruction at a second, simple root

**Theorem 3 (ADDITIONAL sparse-lift hypotheses).** Let `H in C(z)` have a simple zero alpha, and require every coefficient of f,g to be regular there, with `f_0=H^m`, `g_0=H^n`.
(A) On `n=4m-1`, `p=3m-1`, no pair with `deg_tau f<=1`, `deg_tau g<=4` satisfies `D(f,g)=kappa*tau^5`, `kappa!=0`.
(B) On `2n=5m-1`, `p=(3m-1)/2`, no pair with `deg_tau f<=2`, `deg_tau g<=5` satisfies `D(f,g)=kappa*tau^7`, `kappa!=0`.
All zero coefficients and all pre-source resonances are included.

First prove the needed complete homogeneous bookkeeping. If the first difference from `f^(n/m)` is `tau^k v(z)`, its unsourced coefficient satisfies

    3H v'-(3n-pk)H'v=0,
    v=C H^(n-pk/3).

The simple zero of H makes rationality equivalent to `3 | pk`. In BOTH families p is coprime to 3. Before order 5 the only noninitial allowed order is 3; before order 7 the allowed orders are 3 and 6. The ENTIRE order-three homogeneous solution is `C*tau^3*f`, because `3n-3p=3m`; subtracting it preserves both coefficient regularity and the respective degree caps. Constants C, including zero, are not discarded. In case B the order-six rational mode is `D0*H^(-(m-1)/2)` and MUST be retained.

Proof of A: write `f=H^m+tau*A` and subtract the order-three mode from g. Its fourth coefficient is

    g_4=binom(n/m,4) A^4/H.

If A=0 the source is zero. Otherwise let `a=ord_alpha A>=0`. Regularity of g_4 forces `a>=1`. The last source row is

    A*g_4'-A'*g_4
      =binom(n/m,4) A^4(3H A'-A H')/H^2.                  (8)

Its order at alpha is at least `5a-2>=3`; it cannot be a nonzero constant. QED.

Proof of B: write `f=H^m+tau*A+tau^2*B0`, and subtract `C*tau^3*f` from g. If `V=f^(n/m)=sum V_k tau^k`, the remaining g has `g_k=V_k` for `k<=5`. Its absent sixth coefficient and the retained sixth homogeneous mode give

    V_6=D0 H^(-(m-1)/2), D0 in C.                           (9)

Explicitly V_6 has the FOUR terms

    sum_(s=0)^3 binom(q,6-s) binom(6-s,s)
                         A^(6-2s) B0^s H^(n-m(6-s)).

Their scalar coefficients are all nonzero for `2<q<5/2`. If A and B0 are nonzero, put `a=ord_alpha A`, `b=ord_alpha B0`. The four term orders form an arithmetic progression with common difference `m+b-2a`.
If `2a<m+b`, the first term is uniquely lowest. Equation (9) with D0=0 is impossible; with D0 nonzero its valuation would force `6a=3m+1`, impossible for integer a.
If `2a>m+b`, the last term is uniquely lowest. D0=0 is again impossible, while D0 nonzero forces `3b=1`, also impossible.
Consequently `2a=m+b`. Because m is odd and b is nonnegative, `b>=1` and `a>=(m+1)/2`. Every term of V_5 then has order

    5a+n-5m >= 2.

Cancellations only increase this order. The last source row is `B0*g_5'-B0'*g_5`, of order at least `b+2-1>=2`, contradicting nonzero kappa. If A=0 or B0=0, (9) has a single nonzero term and gives respectively the already impossible `3b=1` or `6a=3m+1`; if both vanish the source is zero. This covers every zero stratum and both possibilities for D0. QED.

Scope warning: this really obstructs gluing a sparse critical model across an additional regular simple root; the models in section 2 evade it because their H is `z^4` or `