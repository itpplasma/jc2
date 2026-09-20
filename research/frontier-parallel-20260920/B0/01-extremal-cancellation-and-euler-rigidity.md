# B0 — Extremal cancellation exclusion and primitive-center Euler bounds

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **NOVELTY-UNRESOLVED**. The degree-estimate ingredients are classical in spirit; no worldwide priority claim is made. This is not a proof of B0 or JC2.

Initial live main: `f18ef30dd71a1b213d1c99669025e546682a2992`.
Dependency refresh: `9d8922f51444cbec57d43263654a24e8b815a77f`.
Pre-write main: `62c14f2b25fcfcd7a3f01ca06a46ee31ecf01e12` (refetched immediately before creation). The intervening comparison did not modify the RNS source proofs or the five named RNS packages. The B0 paragraph of the changed PLAN was reread.

## Research contract

**CLAIM.** For every literal polynomial RNS pair with unit Jacobian, the first target cancellation `T=Q^r-beta^r P^s` has a northeast corner which is a power of the *primitive* monomial center. The apparent extremal transverse corner `xy H^(rs-r-s)` is impossible. The remaining exponent determines exact native rectangles for the polynomial pullback of the weighted Euler field.

**SOURCE.** The original coordinates and literal closed rectangles of R16 U5 note 04, with the degree-sum-minimal-orbit adapter of note 09 and its reviews. No degree-gcd minimality, Kaliman normalization, generic coefficients, monic-y coordinate change, or strict-interior support is inserted.

**INPUTS.** The theorem below only uses its displayed polynomial hypotheses, elementary Jacobian identities, and the elementary monomial-kernel calculation proved again below. The reviewed R16 reduction is needed only to make it a necessary condition on a minimal JC2 counterexample.

**FIRST OPEN IMPLICATION.** Full RNS equations must still exclude the surviving central-corner/Euler-potential configurations or produce a lawful degree-lowering polynomial coordinate operation.

**CONTROLS.** A rational unit-Jacobian family attains the excluded degree equality; the proof must fail there precisely at regularity at the affine Euler fixed point. Full-support aperiodic prefixes and the two-seed control are non-Keller and do not satisfy the constant-divergence step.

**PREDICTION / CONSUMER.** A proposed native solution with a transverse first target cancellation, or with an exponent outside the interval below, is impossible. A proof that the full native recurrence forces the extremal degree bound is now sufficient for a contradiction; it need not produce a complementary coordinate. The surviving Euler potential is an exact polynomial object, not a formal flow or a descent.

**EVIDENCE.** Full written proof. No CAS, repository gate, Lean run, or independent review was executed in this session. The attempted local Git clone failed because the container could not resolve github.com; the authenticated GitHub connector remained usable. These are author research notes, not a frozen execution certificate.

## 1. Quantified theorem

Let

    u,v > 0, u != v, 1 < r < s, gcd(r,s)=1, beta != 0,
    H=x^u y^v, P=H^r+U, Q=beta H^s+V,
    J(P,Q)=1,

where U and V satisfy the literal rectangle-minus-northeast-corner supports from the assignment. Put

    d=gcd(u,v), p=u/d, q=v/d, M=x^p y^q,
    c=rs-r-s, T=Q^r-beta^r P^s.

Thus `H=M^d`, `gcd(p,q)=1`, `p,q>0`, `p!=q`, and `c>=1`.

**Theorem 1.** There are `gamma != 0` and an integer k such that

    cd+1 <= k <= rsd-1,
    T=gamma M^k+T_lower,
    supp(T_lower) subset [0,kp] x [0,kq] minus {(kp,kq)}.       (1)

In particular, for EVERY positive real weight w=(a,b), with
`h_w=au+bv` and `sigma_w=a+b`,

    deg_w(T) > c h_w + sigma_w.                               (2)

This is stronger than merely excluding equality at ordinary total degree: the same primitive-center corner works for the entire positive weight cone. The exponent k is not asserted divisible by d.

Define the exact polynomial coefficients

    A_E = r P Q_y - s Q P_y,
    B_E = r P Q_x - s Q P_x,
    X = A_E partial_x - B_E partial_y.

Set `ell=k-cd` and `alpha=gamma beta^(1-r)(k-rsd)`. Then

    1 <= ell <= (r+s)d-1,
    supp(A_E) subset [0,ell p] x [0,ell q-1],
    supp(B_E) subset [0,ell p-1] x [0,ell q],                  (3)

and their northeast terms are respectively

    alpha q M^ell/y,       alpha p M^ell/x.                  (4)

Moreover

    X(P)=rP, X(Q)=sQ, div(X)=r+s.                             (5)

There is a polynomial S, unique up to a constant, with

    S_x=B_E, S_y=A_E-(r+s)x,
    supp(S) subset [0,ell p] x [0,ell q],
    in_w(S)=(alpha/ell) M^ell for every positive w.            (6)

It satisfies the exact equations

    J(S,P)=(r+s)x P_x-rP,
    J(S,Q)=(r+s)x Q_x-sQ.                                    (7)

No membership `S in C[P,Q]`, polynomial completeness of X, or polynomial coordinate status of S is asserted.

## 2. The weighted lower bound and its complete equality case

Algebraic independence follows from J(P,Q)=1, so T is nonzero. Direct differentiation gives

    J(P,T)=r Q^(r-1),
    J(Q,T)=beta^r s P^(s-1).                                 (8)

Every positive weight sees the unique corners H^r and beta H^s. Therefore

    s(r-1) h_w = deg_w J(P,T)
              <= r h_w + deg_w T - sigma_w,

hence `deg_w T >= c h_w+sigma_w`.

If the inequality is strict, the leading bracket vanishes. For a monomial,

    J(M,x^i y^j)=(pj-qi)x^(i+p-1)y^(j+q-1).

Different source monomials have different output exponents. Consequently
`ker J(M,-)=C[M]`, since p and q are coprime. The same kernel is obtained for J(H,-). The positive-weight homogeneous leading form of T must therefore be one monomial `gamma_w M^k_w`.

If equality holds, the leading part of (8) gives

    J(H,in_w T)=beta^(r-1) H^((r-1)(s-1)).                   (9)

A particular polynomial solution is

    C_* = beta^(r-1)/(u-v) * xy H^c,

because `J(H,xy H^c)=(u-v)H^(c+1)` and `c+1=(r-1)(s-1)`.
Any other solution differs by an element of C[M]. But

    deg_w M = ap+bq > a+b = sigma_w,

since p,q are positive and unequal. Thus
`cd + sigma_w/deg_w M` lies strictly between consecutive integers; no power of M has the weight of C_*. Hence

    in_w T=C_*.                                              (10)

In either case the leading form is a SINGLE monomial. This includes rational weights where a Newton face could otherwise have several terms.

## 3. Positive-weight gluing is literal native support

An elementary finite-support fact is useful: if a nonzero polynomial has a single-monomial initial form for every positive weight, then the same monomial is initial for every positive weight and dominates its entire support coordinatewise.

Indeed, if two weights chose different monomials, the segment joining the weights would contain a transition weight with at least two maximal monomials. The segment stays in the positive cone, a contradiction. A support point with a larger x or y exponent than the fixed maximizer would eventually dominate for a weight sufficiently close to the corresponding coordinate axis.

Apply this to T. If equality occurs for even one positive weight, (10) and this fact imply

    supp T subset [0,cu+1] x [0,cv+1],

with the displayed C_* at its northeast corner. The next section excludes exactly this possibility. Otherwise the same central monomial `gamma M^k` is maximal everywhere. The strict lower bound gives `k>=cd+1`. The original rectangles place T inside the `(rsu,rsv)` rectangle and its northeast term cancels by definition, so `k<rsd`. This proves (1) once the equality case is excluded.

## 4. Polynomial affine-Euler rigidity excludes equality

Suppose that T has the extremal rectangle just obtained. The following identities retain all terms, not merely the first tied row:

    P T_y-s T P_y = Q^(r-1) A_E,
    P T_x-s T P_x = Q^(r-1) B_E.                             (11)

For the first identity, take y-degree over C(x). Its left side has degree at most

    rv+(cv+1)-1=(r+c)v=s(r-1)v=deg_y Q^(r-1).

Thus A_E is independent of y. The x-degree version proves that B_E is independent of x. Zero coefficients and lower edge degrees do not invalidate these inequalities. In particular no leading coefficient is divided out as a presumed unit of C[x].

Direct differentiation and the full unit Jacobian give

    (A_E)_x-(B_E)_y=r+s.

Therefore `A_E=a x+a_0` and `B_E=b y+b_0`, where

    a-b=r+s.                                                 (12)

The chain rule gives (5). Comparing the northeast coefficient in `X(P)=rP` gives

    au-bv=1.                                                 (13)

Solving (12)-(13),

    a=(1-(r+s)v)/(u-v),
    b=(1-(r+s)u)/(u-v).

Both are nonzero. The affine vector field X therefore has the finite zero

    z_0=(-a_0/a,-b_0/b).

At z_0, (5) implies P=Q=0. Differentiate (5) at z_0. Since the Jacobian matrix of (P,Q) is invertible there, it conjugates

    diag(a,-b)   to   diag(r,s).                              (14)

But a and b are real rational numbers of the same sign, so the first matrix has one positive and one negative eigenvalue; r,s are both positive. Equivalently (14) would make a and -b positive integers r,s, contradicting (13), since `au+(-b)v >= min(r,s)(u+v)>1`.

This contradiction uses polynomial regularity of P,Q AT the finite fixed point. It is not an infinity-only calculation. It proves (2) and completes Theorem 1's first assertion.

## 5. Exact surviving Euler rectangles and polynomial potential

Now let T have the central corner from (1). Use (11), separately in x and y, and exact additivity of degrees of nonzero products. One obtains all four degree bounds in (3). At every positive weight the numerator leading coefficient in the first identity is

    gamma (k-rsd) q M^(rd+k)/y,

and similarly with p/x for the second. Since k<rsd, it is nonzero. Dividing its leading monomial by that of Q^(r-1) gives (4), with `ell=k-cd`.

The one-form

    omega = B_E dx + A_E dy = rP dQ-sQ dP

has `d omega=(r+s) dx wedge dy`. Thus `omega-(r+s)x dy` is a closed polynomial one-form. Integrating its polynomial coefficients gives S with the first line of (6). The bounds on S_x and S_y give the stated closed rectangle, including the pure-axis terms; the additional xy term lies inside it. Its corner is `(alpha/ell)M^ell`. Since p,q are positive and unequal, `deg M>=3`, so the xy adjustment cannot cancel that corner. Finally

    X=(r+s)x partial_x-J(S,-),

which proves (7). This integration constructs a polynomial, not a coordinate transformation.

## 6. Exact rational control: the weak mechanism fails, the fixed-point step matters

For every allowed u,v,r,s,beta set

    P_0=H^r,
    Q_0=beta H^s + xy/(r(u-v)H^r).

These are rational functions, with P_0 polynomial, and direct differentiation gives `J(P_0,Q_0)=1`. The first term of
`Q_0^r-beta^r P_0^s` at EVERY positive weight is exactly C_* from (10). Thus the weak degree estimate cannot by itself exclude equality.

Their Euler coefficients nevertheless are the linear polynomials

    A_E=(1-(r+s)v)/(u-v) * x,
    B_E=(1-(r+s)u)/(u-v) * y.

There is no contradiction: Q_0 has genuine finite axis poles and is not regular at the Euler fixed point (0,0). This supplies an all-parameter exact control for the precise added polynomiality step. It is not a polynomial Keller counterexample.

The aperiodic full-support prefix control and the later-second-seed control in the reviewed R30 packages have nonconstant J(P,Q). For them `div X=(r+s)J(P,Q)`, not the constant used above. Neither is excluded using only its prefix/support hypotheses.

For nonprimitive H, e.g. H=x^2 y^4 and M=xy^2, the kernel is C[M]; the theorem deliberately retains k not divisible by d. No arithmetic stratum is silently removed.

## 7. Exact consumer, remaining gap, and finite Luna obligations

The B0 parent is **narrowed, not removed**: every hypothetical source must supply the central T of (1) and the polynomial S of (6)-(7). The extremal transverse first-cancellation branch is excluded uniformly in all parameters, not just a bounded q=3 cell.

An exact downstream contradiction can now consume any proof from the native rows that, for one positive weight,

    deg_w(Q^r-beta^r P^s) <= (rs-r-s) deg_w H+w_x+w_y.

No complementary generator is needed for this *contradiction* consumer. A descent is a different claim and still needs an actual polynomial coordinate operation and a strict measure decrease. Neither T nor S is asserted to supply one.

The remaining central exponent ell is NOT proved to decrease under subsequent generator changes. The potential S is not proved to belong to the target algebra, and its Hamiltonian flow is not asserted polynomial. This does not reopen the refuted center-preserving-flow/division route.

Fresh Luna obligations:

1. Check (8), (9), (11), (5), and (7) directly in the original ring, including the beta factors and signs.
2. Audit the all-positive-weight single-monomial argument, the primitive-kernel correction, and the transition-to-closed-rectangle lemma, including rational weights and axis limits.
3. Audit the separate C(x)[y] and C(y)[x] degree arguments; verify the finite fixed point and derivative conjugacy (14) without assuming surjectivity of the Keller map.
4. Verify the all-parameter rational control and identify its genuine finite poles. Replay the reviewed aperiodic and two-seed controls only at their actual non-Keller scope.
5. Check the exact ell rectangles and polynomial integration in section 5. Do not interpret integration as a polynomial automorphism or a gate/Lean receipt.

Primary mathematical dependencies and the broader literature comparison will be itemized in the lane integration note. Shared PLAN/graph/ledger files are intentionally untouched.
