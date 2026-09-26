# Independent trace and infinity audit

VERDICT: **REPAIR**, confined to the final falsifier attribution. The polynomial primitive, trace theorem, both-chart membership, infinity test, and unbounded excluded slice **PASS**. No repair to their hypotheses or conclusions is needed.

REVIEWED SCOPE: The single worker-5 `result.md` in the immutable review packet, equations (1)–(7), its complete same-polynomial membership control, and its rational-mate falsifier. This is an independent reconstruction over C, not a vote on the author's proposed status. The selected chart is exactly `I=C[s,t] ∩ C[u,c]`, `u=1/s`, `c=s^3*t+s`. The trace theorem itself needs only polynomial P,Q and nonzero constant Jacobian, with `deg_t P=p>=1`.

FIRST BAD BRIDGE: The closing sentence calls the rational-mate control a falsifier of the sufficiency of a **full formal coefficientwise primitive**. That example has no full coefficientwise primitive: its constant differential is not exact. It falsifies sufficiency of **all differentiated inverse tests**, which omit that coefficient. This distinction does not invalidate any earlier theorem or exclusion. Section 6 supplies an exact replacement statement and, if the stronger general insufficiency claim is retained, a separate exact counterexample proving it. The author's earlier description of the rational example already states its correct, narrower scope.

## 1. Immutable inputs and provenance

Review date: 2026-09-26. Requested reviewer: fresh independent Astra xhigh. No agents, source edits, shared-state edits, git writes, or protected-host operations were used.

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab` (commit object verified).

Frozen packet root: `/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-trace-input`.

SHA-256 digests, computed from the actual bytes read:

| Input relative to packet root | SHA-256 |
| --- | --- |
| `freeze.json` | `f7a3e5aa86bb925a7bf0d614a190129f7cba89c419f0cd94e8f32efb48896933` |
| `worker-5/result.md` | `a78c1a2f1e69d3d49131532806496a1872302b890d0462f07d3943edcb047401` |
| `worker-5/verify.py` | `eae151ef3ab6a6be8cea1c9886a98d587a81095c9bc9bf7512860c0d5172294b` |
| `worker-5/freeze.json` | `6017ef9532b27c3daca35edebd52be3915de8947f02c8dd17859e16075ccb285` |

The author evidence patch is reproducible: SHA-256 `76302c9a53c72413e68b3f1bba1fbbaeba0b6eb51ca79c692382ad15b255c8ce`, exactly 14,747 bytes. I recomputed the manifest's ordered `/dev/null` diffs after checking that both live source files still matched the frozen bytes. This was read-only; an uncommitted, exactly hashed patch is not a reproducibility failure.

Context actually read, with repository-relative paths unless absolute:

| Input | SHA-256 |
| --- | --- |
| `AGENTS.md` | `97ce23e8f4016960777d2682b1fc53f4d463be27bb1b314d3c2ab28fc13aa440` |
| `research/AGENTS.md` | `69136de0b8f0fc80a2ece2c2c3137f9114fa9744e21f6f45e0ebe2449ea0b83e` |
| `docs/agent/rules.md` (lead synthesis and evidence) | `812e3234086823cfa84d1fa51ab69cf58f2d1e06e36894da446d0f8ca6eebeee` |
| `docs/agent/mathematical-contract.md` (source/carrier transfer and exact computation/universalization) | `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5` |
| `/home/ert/.codex/skills/proof-audit/SKILL.md` | `76183704f4e0296cb3b0927b09e68fb922d69c0f8bf1e9ef9ec567d395bb0f3d` |
| `../worker-5-scratch/capsule.yaml` relative to packet root | `f3aad97defb32fa399a44d6a7a5f083d6c3997b981d713300316546bf487a9e6` |
| `research/jobs/W16/strict-source-obstructions/next-kummer-forcing/result.md` | `c95725b85c47b1b4f42b1b0b519159e7a825a0b0189d86341b3e82ea5cf93a4a` |
| `research/jobs/W16/normalization-exact-j-defect/weighted-residue-tower-20260925/result.md` (primitive and selected-chart portions) | `da0e3b005ec2ee17fa36f4c1cc5d7207c4ab80aba6f7652c3f354a4cebafc77a` |

All eleven repository input hashes in the worker freeze also matched their current bytes. This byte check is provenance, not a correctness test or a claim to have re-audited all eleven documents. No earlier review verdict is used as a premise. The capsule identifies `W16_INTEGRALITY` as open and this exact dispatched job; no chart admission or source-degree theorem is being newly established here.

## 2. Polynomial primitive, trace, and both endpoints

Use `J=P_s Q_t-P_t Q_s=kappa!=0`. Then

    alpha=t ds-Q dP/kappa,
    d(t ds)=-ds∧dt,  d(Q dP)=-kappa ds∧dt,
    d alpha=0.

This gives a polynomial primitive without an external existence assumption. Explicitly, write `alpha=a(s,t)ds+b(s,t)dt`. Since `a_t=b_s`,

    H(s,t)=integral_0^s a(r,t)dr + integral_0^t b(0,r)dr

is polynomial and has `H_s=a`, `H_t=b`. Polynomiality of Q is essential at this step. For the full source system this is a consequence of exact J, not an extra assumption independent of that system.

Put `k=C(s)`, let `x=P`, and regard `k(x)⊂k(t)`. Since P has exact t-degree p, this extension has degree p: `P(T)-x` is irreducible over `k(x)` (it is primitive and linear in x, and its quotient in `k[T,x]` is the domain `k[T]`). Characteristic zero makes it separable. No specialization of s, or inversion at a chosen root of A0, is used to replace this function-field assertion.

The unique extension of `D(s)=1,D(x)=0` satisfies `D(t)=-P_s/P_t`; consequently `D(H)=t`. The trace commutes with D: extend D to a normal closure, where uniqueness makes each base-field embedding commute with D, and sum the conjugates. The monic equation of t therefore gives

    D(Tr(H))=Tr(t)=-A1/A0.

Newton sums place every `Tr(t^j)` in `C(s)[x]`: the normalized equation has coefficients there, and its constant coefficient is `(A_p-x)/A0`. Since H is polynomial in t, write `Tr(H)=sum_j h_j(s)x^j`. Coefficient comparison gives `h_0'(s)=-A1/A0`; hence `-h_0` is a rational primitive of `(A1/A0)ds`. This also covers p=1. Zeros of A0 may give poles of the rational coefficients, but introduce no exception to the field argument or its residue consequences.

For P,Q in I, keep this same H. The exact substitution is

    t=u^3 c-u^2,  t ds=(1-u c)du.

Thus alpha is polynomial in (u,c). There is no hidden chart-Jacobian hypothesis: `ds∧dt=-u du∧dc`, so the pulled-back pair has `J_(u,c)=-kappa*u`, consistent with closure. Moreover H initially belongs to `C[u,u^(-1),c]`. If its smallest u-exponent were `-m<0`, its u-derivative would have the nonzero term `-m h(c)u^(-m-1)`, contradicting polynomiality of dH. Therefore H belongs to `C[u,c]`, and hence I. Regularity at both s=0 and u=0 is genuinely retained. No replacement of the original source by a Kummer cover occurs.

Finally, on any chosen formal branch with `xi=P^(-1/p)`, dP vanishes for differentiation in s at fixed xi, so `partial_s H(s,t(s,xi))=t(s,xi)`. Formal inversion and substitution of a finite polynomial H take place in `C(s,A0^(1/p))((xi))`. Coefficientwise differentiation proves all inverse-coefficient exactness conditions, including the constant term. Their necessity does not prove that arbitrary coefficientwise primitives assemble to a finite H.

## 3. Inverse coefficient and complete infinity calculation

Fix every integer d>=4, `p=2d`, `R=s^(d+1)(s-1)^(d-1)`, `A0=R^2`, and `T^d=R`. Substituting `t=T^(-1)xi^(-1)+b0+b1*xi+...` into `P=xi^(-p)` gives, respectively,

    b0=-A1/(p*A0),
    b1=L1=T*((p-1)*A1^2/(2*p^2*A0^2)-A2/(p*A0)).

These are the raw polynomial coefficients A1,A2. No logarithmic-coefficient convention or separate choice of source is used. Necessity of exactness of `L1 ds` follows directly from Section 2; re-proving the entire delayed recurrence is unnecessary for this audit.

The Kummer field is rational. Set

    v^d=(s-1)/s,  s=1/(1-v^d),  T=s^2*v^(d-1).

Conversely **v=s(s-1)/T**, so the fields are exactly equal, and `ds/T=d*dv`. The extension over C(s) has degree d (the zero of `(s-1)/s` at 1 has order one). Thus this is the complete normalization, not just a parametrized subset. Nonblocking adjacent correction: the cited next-forcing source prints the reciprocal for the converse formula; its field equality and differential identity remain correct. That typo is not present in this frozen candidate.

At 0 and 1, the valuations of R are d+1 and d-1, both coprime to d; there is exactly one, totally ramified place over each. At infinity the valuation is -2d and the normalized unit has d distinct dth roots. Thus there are exactly d unramified infinity places, each with local parameter u=1/s and

    T=eta*u^(-2)*(1-u)^nu,  eta^d=1,  nu=(d-1)/d.

Let `C=(p-1)A1^2-2p A0 A2=sum_m c_m s^m` and `b=nu-4d+4`. Since `A0^2=R^4=u^(-8d)*(1-u)^(4d-4)`, direct substitution gives exactly

    omega=L1 ds
         =-eta/(2p^2)*u^(8d-4)*(1-u)^b*C(1/u) du.

For any r>=1, expand `(1-u)^b=sum_(j>=0)(-1)^j binom(b,j)u^j`. The exponent equation is `j=m-8d+4-r`. Therefore

    coeff_(u^(-r)du)(omega)
      =-eta/(2p^2)*sum_(m>=8d-4+r)
           c_m*(-1)^(m-8d+4-r)*binom(b,m-8d+4-r).

This proves every principal-part coefficient, with the correct sign and indices, at all d infinity places. The sums are finite even though the unit series is infinite. There is no generic-leading-coefficient assumption.

For clarity, all degree-drop cases are covered as follows. If C=0, omega=0. If `M=deg C<=8d-4`, omega is regular at every infinity place. If `M>8d-4`, each infinity pole has exact order `M-8d+4`: its leading coefficient is `-eta*c_M/(2p^2)!=0`. Lower coefficients can cancel the residue or other lower principal-part terms, but cannot cancel that actual leading term. Dropping M before using the formula handles cancellation between the two summands defining C. No nominal degree is substituted for its actual degree.

The claimed membership degree bound also holds. Write a chart polynomial as `sum_(j=0)^p h_j(u)c^j`; its c-degree equals the original t-degree p. A term contributing to the coefficient of `t^(p-i)` has s-exponent at most `2(p-i)+j<=3p-2i`, since each power of u only decreases it. Possible Laurent cancellations cannot increase this upper bound. Consequently `deg A1<=6d-2`, `deg A2<=6d-4`, `deg A0=4d`, and `deg C<=12d-4`. This is an upper bound, not a forced degree or nonzero residue.

There are no possible poles away from 0,1,infinity: A1,A2 are polynomials and the only finite zeros of A0 are 0,1. Under `T↦zeta*T`, omega has the nontrivial character zeta. The unique places over 0 and 1 are fixed, and the residue at a fixed place is invariant under pullback by that automorphism. Hence each residue equals zeta times itself and is zero. This argument allows arbitrary pole orders there; it does not incorrectly declare those points regular.

On the rational curve C(v), a rational differential has a rational primitive exactly when all residues vanish. Indeed partial fractions integrate every polynomial term and every pole term of order at least two; simple-pole terms are the only obstruction. Applying the r=1 formula therefore gives precisely the packet's single scalar equation

    sum_(m>=8d-3) c_m*(-1)^(m-8d+3)*binom(b,m-8d+3)=0.

All d infinity residues are its nonzero scalar multiples `-eta/(2p^2)`. Their sum is automatically zero because `sum eta=0`; that residue-sum identity does NOT force any individual residue to vanish. High poles with zero residue cause no additional genus-zero obstruction.

For the negative control `A1=0,A2=A0`, omega is `-T ds/p`; its infinity residue is `-eta*binom(nu,3)/p`, nonzero for all d>=4. For C=0 every principal part vanishes. Both statements agree with the formula, including its exceptional strata. Neither membership alone nor the global residue-sum theorem implies exclusion.

## 4. Trace residues and the unbounded excluded slice

Here `A0=s^(2d+2)(s-1)^(2d-2)`. The residue of `(A1/A0)ds` at zero is exactly

    [s^(2d+1)] A1(s)/(s-1)^(2d-2),

and, with y=s-1, its residue at 1 is exactly

    [y^(2d-3)] A1(1+y)/(1+y)^(2d+2).

The coefficient extractions are Taylor expansions at the indicated point. There are no other finite poles. The infinity residue is minus their sum, including when A1 has a polynomial quotient or degree drops. The same elementary partial-fraction argument proves that these two equalities are necessary and sufficient for rational exactness of this particular differential. They are linear necessary conditions on a source array, not sufficient conditions for a mate or for the full array.

For every d>=4 choose

    A1=A0/s,  A2=(p-1)*A0/(2p*s^2).

These are polynomials, C vanishes identically, and `ds/T=d*dv` is exact. Thus both reviewed differential tests pass. However `(A1/A0)ds=ds/s` has residues 1 at zero and -1 at infinity. Section 2 rules out **every polynomial Keller mate of every polynomial P with these top three coefficients**, whatever the lower coefficients are. This is a universal coefficient-slice exclusion, proved without a degree cutoff or finite experiment. It is stronger than the two named differential filters, and is already implied by full polynomial exact J.

## 5. All-membership strict power control for every d>=4

Here is a construction verifying that the excluded top slice is not merely incompatible with membership or the full power identity. First, t,c and `s^r t` for r=0,1,2 belong to I, since

    t=u^3c-u^2,  st=u^2c-u,  s^2t=uc-1.

For any n>=0 and monomial s^m with 0<=m<=3n, write `m=3k+r`, 0<=r<3. If k<n, use `c^k*(s^r*t)*t^(n-k-1)`; if k=n, then necessarily r=0, and use c^n. This has t-degree n and leading coefficient s^m. Every nonzero coefficient j levels lower has s-degree m-2j, by expanding `(s^3t+s)^k`. Linear extension gives a lift L_n(f) in I for every polynomial f of degree <=3n. The n=0 case is the constant lift.

Moreover the packet's initial term is literally in I, not just liftable:

    R*t^d=(1-u)^(d-1)*(uc-1)^d.

Let `f1=R/(2s)` and `f2=(d-1)R/(8d*s^2)`. Start with `U0=R*t^d`, add `L_(d-1)(f1)`, and call its t^(d-2) coefficient e(s). The lift bound gives `deg e<=2d-3`, whereas `deg f2=2d-2`. Add `L_(d-2)(f2-e)`. This is legal because

    2d-1<=3(d-1),  2d-2<=3(d-2)  for every d>=4.

The resulting finite U in I has exact t-degree d and top coefficients `R,f1,f2`. Lower tails are retained throughout; no chart condition is thrown away. In particular the boundary case d=4 satisfies the final degree bound with equality.

Choose a in C with `a^2=-4/3` and form the same finite pair

    P=U^2+a,  Q=U^3+(3a/2)U.

Both belong to I. Their leading coefficients are `A0=R^2`, `B0=R^3`; direct multiplication gives

    A1=2R*f1=A0/s,
    A2=f1^2+2R*f2=(2d-1)A0/(4d*s^2),
    Q^2-P^3=-(3a^2/4)U^2-a^3=U^2-a^3.

The last polynomial has exact t-degree w=2d and leading coefficient R^2. With z=1/t it yields the full finite identity `B^2-A^3=z^(4d)G`, with `G0=R^2`, D=4d and `delta=p+q-1-D=d-1`. Also `gcd(d,deg R)=d>=4`. These facts hold for all d, not just the two oracle samples.

Finally `dP=2U dU` and `dQ=(3U^2+3a/2)dU`, so J is identically zero. This is a lawful joint membership/power control on one unchanged U, not a nonzero-J solution or a source-admission argument. It proves that the two differential filters plus all membership and power rows do not by themselves remove this slice.

## 6. Exact scope of the rational falsifier and complete repair

For the packet's control

    P=s*t^2+t,  Q=-1/t,

one has `P_s=t^2`, `Q_t=1/t^2`, `Q_s=0`, so J=1 identically as a rational function. P belongs to I because `P=s*t^2+t=(st)t+t` and st,t belong to I. Q has a pole on the retained source divisor t=0; it is not a polynomial mate. In fact

    alpha=t ds-Q dP=d(2st)+dt/t,

which has residue one along t=0 and no rational, hence no polynomial, primitive. The polynomial-Poincare step fails at exactly the missing hypothesis.

Solving the quadratic at `P=xi^(-2)` gives the stated branch exactly:

    t=s^(-1/2)*xi^(-1)-1/(2s)
      +sum_(n>=1) c_n*s^(-n-1/2)*xi^(2n-1),
    c_n=binom(1/2,n)/4^n.

The leading coefficient has primitive `2sqrt(s)`. For every integer n>=1, the coefficient has primitive

    c_n*s^(1/2-n)/(1/2-n) in C(sqrt(s)).

The denominator never vanishes. Absent coefficients are zero and exact. These formulas prove the all-order assertion without extrapolating the oracle's n<=4 samples. In contrast, with w=sqrt(s), the constant differential is `-ds/(2s)=-dw/w`, with nonzero residues at w=0 and infinity. It has no primitive in that field. Equivalently the trace differential is `ds/s`, which rules out any alternative polynomial Keller mate for this P.

The precise differentiated identity is also transparent. At fixed xi and for any exact-J pair,

    partial_s Q=-kappa/P_t,
    partial_xi t=-p*xi^(-p-1)/P_t,
    partial_s Q=(kappa/p)*xi^(p+1)*partial_xi t.

Differentiating in xi deletes just the xi^0 coefficient of t. The rational control satisfies this identity and all the resulting nonconstant inverse-coefficient exactness conditions, while the lost constant condition fails.

**Replacement statement:** “The rational-mate control proves that even every differentiated inverse-coefficient test can pass while the omitted constant coefficient fails rational exactness and no polynomial Keller mate exists. It does not have a full coefficientwise primitive and is not a counterexample to sufficiency of that stronger premise.”

This is the complete correction to the named falsifier's scope. It does not establish that every other all-order coupled recurrence loses all information about A1: a forcing equation with additional factors can encode A1 elsewhere. The control does not satisfy the residual d>=4 profile, a polynomial Q, Q-membership, or the packet's full polynomial source hypotheses.

If the final paragraph also wishes to retain the general statement that a full coefficientwise primitive need not assemble to a finite source primitive, the following independent exact control supplies its missing evidence, without strengthening that general statement's hypotheses:

    P_*=t^2+st in I,  xi=P_*^(-1/2).

Its inverse branch is

    t=xi^(-1)-s/2+sum_(n>=1) c_n*s^(2n)*xi^(2n-1).

Every coefficient, including the constant, has a polynomial primitive in C(s). A full formal primitive is

    F=s*xi^(-1)-s^2/4
      +sum_(n>=1) c_n*s^(2n+1)/(2n+1)*xi^(2n-1).

Nevertheless no rational H(s,t) can satisfy `partial_s|P_* H=t`. To prove this, let x=P_* be transcendental. The generic fibre has function field `C(x)(t)` and `s=x/t-t`, so

    t ds=-(x/t+t)dt.

Its residue at t=0 is -x, which is nonzero in C(x). A derivative of a rational function has zero residue, as is immediate from its Laurent expansion. Thus no rational primitive exists on the generic fibre; in particular no choice of formal integration constants can turn F into a source polynomial. This proves the full-coefficientwise insufficiency claim by a separate universal algebraic argument. It is a control for that general inference only, not a residual d>=4 control or a claimed Keller pair. P_* is also visibly critical at (0,0), consistently with the absence of a polynomial Keller mate.

The main packet needs only the narrower replacement statement. This supplementary control prevents silently treating the original rational example as proof of a stronger assertion it does not test.

## 7. Bounded executable evidence

I inspected and ran only the frozen mathematical verifier:

    timeout 120s python3 /tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-trace-input/worker-5/verify.py

It exited 0 in approximately 0.61 seconds, printing PASS for d=4,5 membership lifts, trace rejection, zero L1, the mutated infinity control, the generic zero-J power identity and specialization, the polynomial-Keller positive control, and the rational-mate hostile control.

Its membership oracle substitutes the actual chart, separately from its lift construction. Its infinity checks compute rational v-coordinate residues, including the degree threshold and a changed A2 control. These are useful exact behavioral checks. The positive Keller example need not belong to I because the general trace theorem has no chart hypothesis. The zero-J evaluation at a sample U is not the universal zero-J proof; the differential calculation in Section 5 is. Likewise, two values of d and four binomial coefficients do not prove any all-degree or all-order assertion. All universal conclusions above have explicit algebraic proofs. No frozen verifier was modified or supplemented with unfrozen verification code.

## 8. Preserved conclusions and limits

REPLACEMENT ARGUMENT: Section 6 corrects the rational control's exact target and supplies a separate proof of the stronger general formal-assembly failure. The repair affects the final explanatory inference only; the candidate's trace theorem and equations (1)–(7) need no altered hypotheses.

CONDITIONAL SUFFIX THAT SURVIVES: Impose the two linear trace residues as necessary conditions before later forcing elimination. The entire slice (7) is excluded for polynomial nonzero-J mates in every d>=4. The infinity test is an exact criterion for L1 ds on this rational Kummer curve, including all degree drops. The full both-chart primitive H is a valid global necessary consequence of a same-source polynomial Keller pair. The original all-membership zero-J control remains valid in full.

UNNECESSARY DEPENDENCIES: The trace theorem needs neither chart membership nor strict power data, Kummer geometry, delayed recurrences, or the source-degree screen. Both-chart membership of H needs only the stated chart substitution and membership of P,Q. Necessity of exactness of L1 ds follows directly from H; the infinity criterion needs only this explicit rational Kummer field and the polynomial coefficients. No earlier review verdict, finite experiment, or external theorem is needed to prove the excluded slice.

NON-CLAIMS: No exclusion of the full residual family; A1=A2=0 still passes the displayed tests. No existence of a nonzero-J source array. No claim that a passing trace or residue test supplies a mate, or that a formal primitive supplies polynomial termination. No independently added restriction beyond full polynomial exact J. No actual chart admission, reciprocal integrality, q_chart>1 transfer, W16 conclusion, JC2 conclusion, or reassessment of novelty. The auxiliary C(s,T) is a coefficient field, never a replacement for the actual same-source function field.

REOPENING CONDITION: To go beyond this narrowing requires a uniform incompatibility of the remaining full finite-array equations with a single finite H in I, retaining polynomial P,Q, nonzero constant J, the complete power identity, and every membership row. A passing finite prefix, absence of infinity residues alone, or the rational-mate control cannot supply that implication. Only the failed falsifier attribution is rejected; the trace/infinity mechanism remains available.
