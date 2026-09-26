# Independent review of polynomial termination and the approximate-square return

VERDICT: REPAIR

REVIEWED SCOPE: The complete finite mate-spectrum theorem for p >= 2; its full-Kummer (h,k)=(2,3), e=d specialization; all stated strict delay branches; the uniform exclusion H=0 or deg_t H<d/2; and the complete surviving return formula. The central exclusion passes. The repair is confined to the reciprocal Kummer parameter in the rational control, not to the spectrum, monic cubic, or exclusion theorem.

FIRST BAD BRIDGE: Section 4 of the frozen result claims that T^d=s^(d+1)(s-1)^(d-1), v=T/(s(s-1)) imply ds/T=d dv. They do not. For that displayed v, the correct differential is ds/T=-d v^(-2) dv. Replacing v by s(s-1)/T gives the claimed primitive. The earlier Sections 1-3 have no unsupported load-bearing implication in the reviewed scope.

Reviewer: fresh independent Astra xhigh, as explicitly requested; no agents or previous reviewer verdicts were used. No candidate, shared state, or Git state was edited.

## Immutable inputs and reproducibility

Base commit: 8d79d4c75b1371c08145689836c485408e20c8ab.

Manifest: /tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-termination-input/freeze.json

SHA-256: 51e86dbb3603c1245cc5d7c0fe3996036d57345459f73e930e175e5164e469a9.

The manifest has exactly one worker record. Both files were read from its frozen directory, /tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-termination-input/worker-2, and their bytes match the manifest:

| File | SHA-256 |
| --- | --- |
| result.md | e8bb3bbe692ae17c700d2ce6b936e92ef4b04a50b5c711efa387bbb2fac665fc |
| verify.py | 7b33d9e775680a3a6d266e6cc693731bc20383b5cac6fd873ca64eff33d6300a |

The manifest itself does not contain the patch digest mentioned in the result's final sentence. To pin the uncommitted reviewed evidence without substituting the live files, I independently computed a two-file frozen patch digest against the stated base. Both corresponding paths are absent at that base. Digest: 6a20e359f81217bfd07184b547d3c3ff7041a5889eebfbc78fb8274084feec1e (17,870 bytes).

Reproduction: concatenate Python difflib.unified_diff outputs, in order result.md then verify.py, using UTF-8 splitlines(keepends=True), n=3, fromfile=/dev/null, and tofile=b/ followed by research/jobs/W16_REFILL/delayed-cohomology-return/row-return-semigroup/astra-xhigh-20260926T013522Z/ and the filename; hash the UTF-8 concatenation with SHA-256. This pins only these two reviewed files, not an entire live worktree.

Read instructions: root AGENTS.md, research/AGENTS.md, docs/agent/rules.md, the source/carrier-transfer and exact-computation portions of docs/agent/mathematical-contract.md, and /home/ert/.codex/skills/proof-audit/SKILL.md. The assigned capsule and its background notation were consulted; no prior theorem verdict substitutes for the derivations below.

## 1. Source, fields, and endpoints

Write F=C(s), L=C(s,t), S1=C[s,t], S2=C[u,c], and Rtarget=C[P,Q]. The charts are u=1/s, c=s^3*t+s, with inverse s=1/u, t=u^3*c-u^2. Thus both polynomial rings have fraction field L. They are normal, and P,Q in I=S1 intersect S2 means Rtarget is contained in each. The Kummer field below is denoted E to avoid confusing it with Frac(Rtarget).

The review assumes the literal same pair P,Q in I and J(P,Q)=P_s Q_t-P_t Q_s=kappa in C*. The special theorem assumes p=2d, q=3d, leading coefficients R^2,R^3, and [C(s,R^(1/d)):C(s)]=d. Chart admission and the residual source-degree screen G>=3 are not proved here. In fact, the central exclusion needs neither the strict residual degree bounds nor G>=3 once its stated polynomial-pair hypotheses hold.

The calculations below retain every nonnegative t power, including t^0, and test combined expressions in both full chart rings. A rational coefficient at a finite root of R is never declared harmless by localization. No isolated root, coefficient prefix, or separate source pair is substituted for P,Q.

## 2. Complete finite mate spectrum, reconstructed

Let P in F[t] have degree p>=2 and leading coefficient A0. Choose T with T^p=A0, put E=F(T), e=[E:F], and write P=t^p A(s,z), z=1/t. The binomial expansion with leading root T gives xi=z*A(s,z)^(-1/p), so P=xi^(-p). Since xi=T^(-1)z+O(z^2), the formal inverse exists over E and

    t=T^(-1)xi^(-1)+O(1).

The derivation d/ds extends uniquely from F to the finite separable extension E. In the new coordinates, direct differentiation, with xi fixed, gives

    Q_s|xi = Q_s-Q_t*P_s/P_t = -kappa/P_t
           = (kappa/p)*xi^(p+1)*t_xi.

Its lowest possible exponent is p-1, because t_xi=-T^(-1)xi^(-2)+O(1). Consequently, in the Laurent expansion Q(s,t(s,xi))=sum_n b_n(s) xi^n, every b_n with n<p-1 has derivative zero. In particular this includes all n<=0, since p>=2. There are only finitely many such nonpositive powers, starting at -q.

The constants of E are exactly C. Indeed, if a nonconstant a in E had derivative zero, a would be transcendental over C, E would be finite separable over C(a), and the zero derivation on C(a) would extend only to the zero derivation on E. This contradicts s'=1. Algebraic constants already lie in the algebraically closed field C. Thus b_(-m)=c_m in C for 0<=m<=q.

Substitute xi=P^(-1/p) back into the Laurent identity. Every xi^n with n>0 has strictly negative t degree, including its entire formal tail. Taking the polynomial part therefore gives exactly

    Q=sum_(m=0)^q c_m [P^(m/p)]_+.

No endpoint is lost: m=0 supplies the arbitrary additive constant, and each column includes all its nonnegative powers. The omitted negative-degree tail can impose further equations through J; its omission here does not claim those equations are automatically satisfied.

For descent, E/F is the splitting field of X^p-A0, since all pth roots of unity lie in C. It is cyclic, and a generator sends T to zeta*T for a primitive eth root zeta. The consistently chosen column F_m=[P^(m/p)]_+ transforms as zeta^m F_m. These columns have distinct degrees m, with nonzero leading coefficients T^m, so they are linearly independent even over E. Applying the generator to Q and subtracting forces c_m=0 whenever e does not divide m. Conversely, the columns with e|m are fixed and lie in F[t]. This proves the claimed necessary spectrum, including Galois descent and constant coefficients.

For A0=R^h, p=dh, the branch can be chosen with T^d=R, so E=F(R^(1/d)). If R is nonconstant with finite-root multiplicities m_i, set g=gcd(d,m_i for all i). Since R is a gth power up to a constant, T^(d/g) lies in F, so e divides d/g. Also T^e lies in F by the cyclic action; valuations of (T^e)^d=R^e give d|e*m_i for every i, hence d/g divides e. Therefore e=d/g. The valuation at infinity is minus the sum of the finite valuations and adds no missing condition. Constant R gives E=F and e=1.

For fixed P, the proposed test is necessary and sufficient only when the candidate combination is required to lie in both S1 and S2 and its full Jacobian and prescribed full power profile are imposed. Sufficiency then means that the successful combination is literally Q. Clearing denominators for rational identities must be accompanied by these polynomial-membership conditions. Columns need not separately be polynomial in s or belong to I; cancellations between them must be preserved. The spectrum alone is neither an existence assertion nor an exclusion.

## 3. Full-Kummer compression and every strict delay branch

If p=2d, q=3d and e=d, the only permitted indices are 0,d,2d,3d. With the branch whose square root has leading coefficient R, they are 1,U,P,V, where U=[sqrt(P)]_+ and V=[P^(3/2)]_+. Normalization of Q's leading coefficient fixes the coefficient of V to 1. Thus

    Q=V+aP+bU+c0,    a,b,c0 in C,
    J(P,Q)=J(P,V)+b J(P,U).

These statements use no delay bound. Only V+bU must be tested for full polynomiality and membership, because aP+c0 already belongs to I.

For completeness, define W=Q^2-P^3, w=deg_t W, D=6d-w and delta=w-d-1. In the strict range d+1<w<6d, J(P,W)=2kappa Q and 2d+w-1>3d. If G0 is W's leading coefficient, its top Jacobian row consequently gives

    2d R^2 G0' = w (R^2)' G0,
    G0^d = gamma R^w,    gamma in C*.

Taking finite-root valuations and using gcd(d,all multiplicities of R)=1 forces d|w. For constant R, e=d forces d=1, so divisibility is automatic. This reconstructs the leading arithmetic without importing an exclusion theorem.

Set S=sqrt(P) formally. Since V-S^3 and U-S have degree at most -1, the first nonzero scalar among a,b,c0 determines the following leading term of W:

| Scalars | w | Leading coefficient | D | delta |
| --- | --- | --- | --- | --- |
| a != 0 | 5d | 2a R^5 | d | 4d-1 |
| a=0, b != 0 | 4d | 2b R^4 | 2d | 3d-1 |
| a=b=0, c0 != 0 | 3d | 2c0 R^3 | 3d | 2d-1 |
| a=b=c0=0, strict survivor | 2d | nonzero scalar times R^2 | 4d | d-1 |

For the last row, deg_t(V^2-P^3)<=3d-1, and d|w together with w>d+1 leaves only w=2d if a strict survivor exists. W=0 is incompatible with J(P,W)=2kappa Q. These rows are necessary branches, not realizations. The additional delayed-sector assumption delta>=2 is retained: the last row needs d>=3, the c0 row needs d>=2, and the other two permit d>=1 before the separate G>=3 source screen. Both D>q and D<=q, including D=q, are covered. The compression and exclusion below also make sense without this strict-delay classification.

## 4. Monic cubic and the exclusion: complete proof

U has degree d and leading coefficient R in F[t]. Since sqrt(P)-U has degree at most -1,

    H=P-U^2=(sqrt(P)-U)(sqrt(P)+U)

has degree at most d-1, unless H=0. This does not require U or H to be in either chart ring. Write r=deg_t H when H!=0. The formal binomial expansion, with the chosen leading branch, is

    P^(3/2)=U^3+(3/2)UH+(3/8)H^2/U-(1/16)H^3/U^3+... .

The nth term has degree nr+(3-2n)d. If r<d/2, the n=2 degree 2r-d is negative, and successive terms decrease in degree by 2d-r>0. Thus every term after UH has strictly negative degree. Both U^3 and UH are polynomials in t over F, so their full polynomial part is exactly

    V=U^3+(3/2)UH.

The same identity holds when H=0. Substituting the mate compression yields the monic equation

    U^3-(3P+2b)U+2(Q-aP-c0)=0.

All its coefficients lie in the unchanged Rtarget=C[P,Q], because a,b,c0 are complex constants. Also U belongs to L. Since S1 and S2 contain Rtarget, this same equation proves U integral over each S_i. Each S_i is integrally closed in its own fraction field L; therefore U is in S1 intersect S2=I. It follows that H=P-U^2 is also in I. This argument resolves all rational-coefficient poles before any polynomial factorization is used, including the poles measured by the second chart.

There is no target-ring descent here. Being integral over Rtarget and lying in L does not put U in Rtarget, because no membership U in Frac(Rtarget) has been proved. The argument uses normality of the actual chart rings only. It does not replace the target pair by (P,U).

Now differentiate the same identities in S1:

    dP=2U dU+dH,
    d(Q-aP-c0)=(3U^2+(3/2)H+b)dU+(3/2)U dH,
    J(P,Q)=((3/2)H+b) J(H,U).

If H is a complex constant, J(H,U)=0. If H is nonconstant in s,t, then (3/2)H+b is a nonunit of C[s,t]. Its product with the polynomial J(H,U) cannot equal a nonzero constant: the only units of C[s,t] are C*. This includes H=0 and H of t-degree zero but nonconstant in s. The contradiction proves the uniform exclusion at every d satisfying the hypotheses.

Consequently every possible residual pair in this sector must satisfy

    ceil(d/2) <= deg_t(P-[sqrt(P)]_+^2) <= d-1.

This is a necessary narrowing, not a claim that any degree in this interval is realized. The theorem uses the entire mate, not a truncated Jacobian or power identity. Normality of S1 alone suffices for the exclusion; normality of S2 additionally establishes the claimed chart membership of U,H.

## 5. Equality threshold and the entire surviving return

For every r<=d-1, the n=3 binomial term above has degree 3r-3d<=-3, and all later terms have smaller degree. Therefore no additional polynomial return is hidden at higher binomial orders. Define Cret as the ordinary polynomial quotient in F[t]:

    Cret=[H^2/U]_+,
    V=U^3+(3/2)UH+(3/8)Cret,
    kappa=((3/2)H+b)J(H,U)+(3/8)J(P,Cret).

Polynomial division and polynomial-part extraction agree because the remainder divided by U has negative t degree. If H!=0, Cret vanishes exactly when 2r<d. When 2r>=d its degree is exactly 2r-d<=d-2, with leading coefficient H_r(s)^2/R(s). These statements also cover H=0 by setting Cret=0.

At the equality r=d/2, possible only for even d, the return is precisely the nonzero element Cret=H_r(s)^2/R(s) of C(s). Degree zero in t does not mean constant in s. In general

    J(P,Cret)=-P_t*(d Cret/ds)

does not vanish, and Cret may have coefficient poles. Thus the exclusion cannot be extended to r<=d/2 by dropping this term. For odd d, the first surviving integer degree is (d+1)/2 and the quotient has positive t degree. The ceiling in the stated bound is correct in both parity cases.

In the surviving band, the analogous cubic is

    U^3-(3P+2b)U+2(Q-aP-c0)-(3/4)Cret=0.

Cret has not been shown to lie in Rtarget or either chart ring. Accordingly this formula does not provide the previous target-coefficient integrality argument. Nor can the nonunit factor in the Jacobian formula be used by itself: cancellation with J(P,Cret) is precisely the remaining question. U,H,Cret and every principal part must be derived from the same P; the only effective mate parameter is the single complex scalar b. On the w=2d strict branch, a=b=c0=0. No independent rootwise constants are available.

## 6. Exact repair of the Kummer control

REPLACEMENT ARGUMENT: For every integer d>=4, let R=s^(d+1)(s-1)^(d-1) and choose T with T^d=R. Define

    v=s(s-1)/T.

Then

    v^d=(s-1)/s,
    s=1/(1-v^d),
    T=s(s-1)/v=s^2*v^(d-1).

Thus v belongs to C(s,T), and the displayed rational formulas put s,T in C(v), proving C(s,T)=C(v). Differentiating the formula for s gives ds/dv=d*s^2*v^(d-1)=d*T, so ds/T=d dv. This is the complete uniform repair. Conversely, starting with v^d=(s-1)/s and T=s^2*v^(d-1) gives T/(s(s-1))=1/v, not v. If the original reciprocal parameter w=T/(s(s-1)) is retained, the correct primitive is d/w, since ds/T=-d*w^(-2)dw.

This correction is required in the frozen result's Section 4. The frozen verifier already uses the corrected forward parametrization s=(1-v^d)^(-1), T=s^2*v^(d-1), which explains why its tests do not detect the erroneous converse. The typo does not affect the mate spectrum, normality argument, or return formula.

The rational control can also be verified uniformly without relying on sampled d. Put U=Rt^d, P=U^2 and

    f=-kappa*s(s-1)/(2R^2),
    Qrat=U^3+1/(2U)+f*t^(1-2d).

The first two summands are rational functions of U and have zero Jacobian with P. For the third,

    J(P,f*t^(1-2d))=2(1-2d)RR'f-2d R^2 f'
      =kappa*(d(2s-1)-s(s-1)R'/R)=kappa,

because s(s-1)R'/R=2ds-(d+1). Direct multiplication gives the two highest residual terms R^2*t^(2d) and -kappa*R*s(s-1)*t^(d+1). All squared correction terms have negative t degree. At t=0 the term f*t^(1-2d) has a nonzero pole of order 2d-1, larger than the pole of 1/(2U), so it cannot cancel. This is a rational mate, not an element of S1 or I. Independently, both derivatives of P vanish at t=0, so no polynomial Q can have nonzero constant Jacobian with this P.

For this P the inverse t expansion is exactly t=T^(-1)xi^(-1); there are no later inverse coefficients. The repaired primitive shows why those differential exactness conditions can all pass while polynomial termination fails. This establishes the intended warning, without transferring a rational control to a Keller source.

The separate source-member controls also work uniformly: U=Rt^d and H=s^3*t+s become (1-u)^(d-1)(uc-1)^d and c in the second chart. Hence P=U^2+H and Q=U^3+(3/2)UH+aP+bU+c0 belong to I in full. Here r=1<d/2 for d>=4. Further,

    J(H,U)=dR*t^(d-1)+(3d*s^2*R-s^3*R')*t^d

is nonzero, and the Jacobian factors as proved above. The three displayed choices of a,b,c0 therefore produce the stated full-member w=5d,4d,3d power profiles, with nonzero nonconstant Jacobian. They are valid negative controls, not realizations of a constant-J pair. Also e=G=d for this R, since gcd(d,d+1,d-1)=1 and deg_s R=2d.

## 7. Bounded oracle evidence and disposition

EVIDENCE: Ran only the frozen verification program, as `timeout 120 python3 verify.py` in its frozen directory. It exited 0 within the limit and reported all nine groups passing: the positive polynomial automorphism/shear and missing-column mutant; rational controls at d=4,5,7 with their poles, leading residuals, chart substitutions and Jacobian mutants; the independent symbolic chain-rule identity and cubic mutant; full-member polynomial controls at d=4,5,7; and a nonzero return quotient checked by direct binomial expansion with an omitted-return mutant.

The known positive oracle P=s+t^2, Q=t+P^2 has J=1 independently of the column formula. The negative rational control has no polynomial mate because both derivatives of P vanish at t=0. These are behavioral checks, not repository-state assertions. No new search or verifier was substituted. Finite d checks support identities and detect selected mistakes; Sections 2-6 of this review supply the universal arguments.

CONDITIONAL SUFFIX THAT SURVIVES: After the explicit reciprocal repair, the reviewed mathematical scope survives as a uniform necessary narrowing. In particular, the complete spectrum, all delay branches, monic cubic over unchanged C[P,Q], actual two-chart integrality of U,H in the excluded sector, Jacobian contradiction, exact threshold, and complete return formula are preserved. The exclusion theorem itself needed no mathematical repair.

UNNECESSARY DEPENDENCIES: The central proof needs no Kummer differential exactness classification, rational parametrization, genus assumption, sampled degree bound, source-degree theorem, prior forced-row recurrence, or delay bound. Its required inputs are the full nonzero-constant-J polynomial mate, p=2d,q=3d, normalized leading coefficients, e=d, normal source-ring membership, and H=0 or deg_t H<d/2. The second normal chart is needed to conclude U,H belong to both charts, but not for the source-ring contradiction itself.

NON-CLAIMS: No existence of a full pair in the surviving degree band; no cancellation exclusion for nonzero Cret; no one-scalar compression for e<d; no analogous cubic exclusion for other (h,k); no chart admission, q_chart>1 transfer, or universal source coverage. U has not been proved to lie in C[P,Q] or to be the reciprocal source coordinate required by W16. The source-degree screen G>=3 is retained when interpreting residual source profiles, not established here. W16 and JC2 remain open. Swapping the outputs for a normalized (3,2) profile preserves I and C[P,Q], reverses the Jacobian and residual signs, and applies this result only if the swapped pair has all the stated hypotheses.

REOPENING CONDITION: The erroneous reciprocal identity is repaired completely above and requires no new hypothesis. To extend the exclusion beyond the reviewed sector, new same-pair mathematics must either force Cret=0 or rule out cancellation in the full return Jacobian while enforcing polynomiality and both complete chart memberships. Passing further differential rows or finite prefixes does not supply that input. This review returns evidence only and performs no controller promotion.
