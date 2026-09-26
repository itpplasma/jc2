# Independent kernel and primitive-compatibility audit

VERDICT: PASS

REVIEWED SCOPE: The frozen worker-1 common-field constants theorem, polynomial generator, overlap-unit gluing, nonzero-constant-J specialization, and displayed rational controls; the frozen worker-3 fixed-complete-P mate classification, equality of Jacobian constants, fixed-G0 and moving-G0 parameter counts, complete formal shear action, and both endpoint restrictions. The review uses characteristic zero, the literal common field, source t-degrees, and full finite polynomial membership throughout.

FIRST BAD BRIDGE: None in this scope. Classifying a nonempty fibre does not establish its nonemptiness. Neither packet makes that inference. The historical predecessor results and worker-1's final correction to a predecessor coordinate formula are not independently reviewed here.

REPLACEMENT ARGUMENT: No correction of the candidate statements is required. Sections 1–4 below reconstruct their proofs and eliminate the external centralizer dependence. In particular, the leading-coefficient and formal-constant arguments are supplied explicitly rather than imported from an unfrozen recurrence packet.

## Immutable inputs and provenance

Exact base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.

Packet directory: `/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-kernel-input`.

All of the following SHA-256 values were independently computed from the frozen bytes and matched against the manifest where an expected value was supplied:

| Frozen file, relative to packet directory | SHA-256 |
| --- | --- |
| `freeze.json` | `15af56dfe46502faea2c1e23bfe5fe67f13c6d5cef7e6c468677d613bed4e5c6` |
| `worker-1/result.md` | `5388547668bfe62e87354ed0d537798a1aaa09a4e5876a15b74cceaeea9327d7` |
| `worker-1/verify.py` | `54e924fd3e7b9be7c3f7522a17a2ef9c7ec06ae20053312fe652b50a0623c59c` |
| `worker-1/freeze.json` | `94117d0f00d2731f8fd7a1c18f175db8156d089d6f8c11c005cc4bbb675803aa` |
| `worker-3/result.md` | `96bb58a9c9fbf74ecbcff75a3146ba6178d64997944c92d15bf3a931ec77f22a` |
| `worker-3/verify_kernel.py` | `57710011f340d08eb11e1c729ddd32ff67e5c13478978873dca57dd1e7ce2db0` |
| `worker-3/freeze.json` | `09f01ad53d294e09d72d09fe4c640e48551a1c65d804c6315b1c4c1801ee9372` |

Worker-1's recorded candidate patch digest is `26b8529969b995e3ee22718c2c0ddf731b4d2e5e219d8f029c78257e00efffe4`; its retained scratch patch was hashed independently and agrees. Worker-3's manifest records candidate patch digest `78a2b66f17ba8a24ff6397f772901c8f6e9ce954d4a076541b714d08da9dfec8`; the patch itself is not among the frozen review files and that digest is recorded provenance, not an independently verified patch. The exact reviewed worker-3 result and executable bytes are independently identified above. No mutable source candidate was used as a substitute.

Instruction files read and hashed:

| File | SHA-256 |
| --- | --- |
| `AGENTS.md` | `97ce23e8f4016960777d2682b1fc53f4d463be27bb1b314d3c2ab28fc13aa440` |
| `research/AGENTS.md` | `69136de0b8f0fc80a2ece2c2c3137f9114fa9744e21f6f45e0ebe2449ea0b83e` |
| `docs/agent/mathematical-contract.md` | `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5` |
| `docs/agent/rules.md` (Evidence section applied) | `812e3234086823cfa84d1fa51ab69cf58f2d1e06e36894da446d0f8ca6eebeee` |
| `/home/ert/.codex/skills/proof-audit/SKILL.md` | `76183704f4e0296cb3b0927b09e68fb922d69c0f8bf1e9ef9ec567d395bb0f3d` |

The relevant mathematical-contract obligations are source/carrier transfer and exact computation/universalization. No literature theorem is needed for the reviewed proof, so no claim about the accuracy of worker-3's external bibliographic attribution is made. No source, shared state, git state, or other worker artifact was edited.

## 1. Constants field and polynomial generator

Put S=C[s,t], T=C[u,c], u=s^(-1), c=s^n t+beta(s), n>=2, beta in sC[s], and K=C(s,t). Both rings embed in this same field. Substitution and its inverse give

    U=S[s^(-1)]=T[u^(-1)]=C[s,s^(-1),t],
    U^*=C^* s^Z,       I=S intersect T.

Let P in I be nonconstant, D=J_(s,t)(P,-), and E=ker(D:K->K). D is nonzero in characteristic zero. Every element algebraic over C(P) is killed by D: differentiate its separable minimal polynomial. Conversely, if an element of E were transcendental over C(P), it and P would be a transcendence basis of K/C. D would then vanish on the finite separable extension K of their rational function field, contradicting D!=0. Thus E is exactly the relative algebraic closure of C(P) in K.

This closure is finite. Choose z transcendental over C(P) with [K:C(P)(z)] finite. For every finite intermediate constant extension F/C(P) in K, z is transcendental over F and

    [F:C(P)]=[F(z):C(P)(z)] <= [K:C(P)(z)].

A uniform bound on dimensions of all finite subextensions bounds the dimension of their union, so [E:C(P)] is finite.

Let C_E be the smooth projective curve of E. The inclusion E into K defines a dominant rational map A^2 --> C_E. Two points in its domain with different images lie on a line on which the restriction is nonconstant. This rational map from the line extends to a nonconstant morphism P^1 -> C_E. Riemann–Hurwitz in characteristic zero implies genus zero; over C the curve is rational. Hence E=C(H_0) and P=f(H_0) for a nonconstant rational f.

Here is the essential polynomial-generator step. If f had two distinct poles a,b on P^1, choose a Möbius function m with divisor (a)-(b). At any irreducible source prime gamma, a nonzero valuation of m(H_0) would mean that H_0 specializes to a or b with positive ramification order. Since that point is a pole of f, P=f(H_0) would have negative gamma-valuation. This contradicts P in S. Thus m(H_0) has valuation zero at every irreducible prime of the UFD S and is a unit of S, hence a nonzero complex constant. This would make H_0 constant, a contradiction. Therefore f has exactly one pole.

Send that pole to infinity by a Möbius change H of H_0. Then P=phi(H), phi in C[X] nonconstant. For any prime valuation v of either S or T, v(H)<0 would give

    v(phi(H))=deg(phi)*v(H)<0,

since its highest power has the unique smallest valuation. P is polynomial in both charts, so this is impossible. Normality, equivalently the UFD denominator criterion here, gives H in I. This argument accounts for every affine divisor of both charts; rational-map indeterminacies in codimension two do not defeat normality. No primitivity or irreducible-fibre hypothesis has been assumed.

Now take r(H) in E intersect U and write r=a/b in lowest terms in C[X]. Bézout gives A a+B b=1. After substituting H and using a(H)=r(H)b(H), b(H) is a unit of U. If b has a root alpha, H-alpha is consequently a unit of U. Thus H-alpha=lambda*s^m. Membership in S forces m>=0; membership in T forces m<=0, because s^m=u^(-m). It follows that m=0 and H is constant, impossible. Hence b is constant, proving

    E=C(H),       P=phi(H),       E intersect U=C[H] subset I.

This is the exact overlap-unit argument; using only regularity on a generic fibre would not prove it.

## 2. Gluing, nonzero forcing, and the direct centralizer

If Q_S in S and Q_T in T satisfy the same equation D(Q_S)=F=D(Q_T) in K, then their difference is in U and killed by D. Section 1 gives Q_S-Q_T in C[H] subset I. Subtracting or adding this common-ring element proves both Q_S and Q_T lie in I. The forcing F need not be constant for this conclusion, but it must be the same transported element of K.

The coordinate sign and power are correct:

    J_(c,u)(P,Q)=J_(c,u)(s,t)*J_(s,t)(P,Q)
                =u^(n-2)*J_(s,t)(P,Q).

Indeed s=1/u and t=u^n(c-beta(1/u)), so the determinant in the ordered variables (c,u) is u^(n-2).

For F=kappa in C^*, the source identity is

    phi'(H)*J_(s,t)(H,Q_S)=kappa.

Both factors are polynomials in S, whose units are C^*. Since H is nonconstant and characteristic is zero, phi'(H) constant forces deg(phi)=1. Therefore E=C(P), E intersect U=C[P], and ker(D:S->S)=C[P]. In particular Q_S-Q_T is a polynomial in P. Every polynomial addition in P preserves the equation and membership in I.

Only a source polynomial mate with nonzero constant Jacobian is needed for the last centralizer statement; a second primitive is unnecessary. This supplies worker-3's centralizer premise directly from the audited generator proof. Neither a polynomial-dependence theorem nor the cited external centralizer theorem remains a dependency.

## 3. Full mates at fixed complete P and the sharp degree boundary

Use precisely worker-3's definition of M(P): the complete polynomial P is fixed; p=deg_t(P)=dh and q=deg_t(Q)=dk; d is positive, h,k>=2 are coprime; A0,B0 are fixed nonzero leading coefficients; W=Q^h-lambda*P^k has fixed degree w and nonzero leading coefficient G0; D=hq-w>=1 and delta=p+q-1-D>=2. Here q denotes a source polynomial degree, not the separate chart-cover parameter called q=1 in the packets. Every Q is in the literal I and has full J(P,Q)=kappa_Q in C^*.

Assume Q0 in M(P). For any Q in M(P), put a=kappa_Q/kappa_0. Then J(P,Q-aQ0)=0, so Section 2 yields Q-aQ0=f(P). If a!=1, the left side has t-degree q and leading coefficient (1-a)B0. A nonconstant polynomial f(P) has degree p*deg(f), and a constant f cannot have positive degree q. But p does not divide q: dh divides dk would imply h divides k, contrary to coprimality and h>=2. Thus a=1. Equality of the Jacobian constants is proved, not assumed.

Now Q-Q0=f(P). For nonzero f of degree j>=0, fixed B0 gives jp<q. In

    DeltaW=(Q0+f(P))^h-Q0^h,

the term with i copies of f(P) has t-degree (h-i)q+i*jp, strictly decreasing with i. Its first term is therefore the unique highest one, with degree and coefficient

    L_j=(h-1)q+jp,
    K_j*lc(f),       K_j=h*B0^(h-1)*A0^j != 0.

The same w AND the same G0 are preserved exactly when L_j<w, equivalently

    jp<q-D=delta-p+1
    <=> p(j+1)<=delta
    <=> j<floor(delta/p)=N.

The integer rounding is exact, including N=0 and delta divisible by p. A nonzero constant f has j=0 and is not permitted when N=0. Zero f is always permitted. Conversely, every polynomial of degree <N has jp<q, satisfies the strict residual bound, remains in I, and preserves the nonzero Jacobian. This proves the asserted equality of sets, not just containment:

    M(P)=Q0+C[P]_<N,

where C[P]_<N denotes {f(P):deg(f)<N}. Independence of 1,P,...,P^(N-1) gives exact affine dimension N. If no Q0 exists, the fibre is empty. Also C[P,Q0+f(P)]=C[P,Q0] by subtracting f(P).

For moving G0 but fixed w, the permitted bound becomes L_j<=w, giving M=floor((delta+1)/p) coefficients before the cancellation condition. The inequality also implies jp<=q-D<q, so it preserves the prescribed leading Q term. If p does not divide delta+1, M=N and every such shear preserves G0 as well as w. If p divides delta+1, there is one extra coefficient a_j at j=M-1, with L_j=w. The new leading residual is G0+a_j*K_j; lower coefficients of f have no effect on it.

The claim that cancellation removes ONE affine hyperplane requires proportionality as functions of s, not merely equality at a point. Here is its proof. The full Jacobian identity gives

    J(P,W)=h*kappa_0*Q0^(h-1).

Since (p+w-1)-(h-1)q=delta>0, its coefficient at t^(p+w-1) vanishes:

    w*A0'*G0-p*A0*G0'=0.

The strict top power relation B0^h=lambda*A0^k gives B0'/B0=(q/p)*A0'/A0. At the equality degree, w=(h-1)q+jp, so

    K_j'/K_j=((h-1)q/p+j)*A0'/A0
              =(w/p)*A0'/A0=G0'/G0.

Thus G0/K_j is a nonzero constant in C. Exactly the hyperplane a_j=-G0/K_j drops the degree below w. Outside it the degree is w. This proves the full equality stratum and its exceptional cancellation, including the N=0, M=1 case. These moving-G0 fibres are affine spaces with that hyperplane removed at the boundary; they should not be described as entire affine spaces there.

## 4. Complete formal shear action and endpoint restrictions

Set z=1/t, A=z^p P and G=z^w W, so A(0)=A0 and G(0)=G0. Work on one fixed algebraic branch of A0^(1/p) in the same source formal field, and put xi=z*A^(-1/p)=P^(-1/p). This is an invertible formal parameter change since A0 is nonzero as an element of C(s). No pth-power polynomial assumption on A0 is made.

Define Bhat=xi^q Q0, E=xi^w W, b=Bhat(0) and e=E(0). Then

    b=B0*A0^(-q/p),       b^h=lambda,
    e=G0*A0^(-w/p),       e!=0.

Consequently b is constant on the chosen branch. The leading-coefficient identity proved in Section 3 shows e is constant as well. Put ell=log(E/e), as a formal power series with zero constant term. Exact identities give

    ell=log(G/G0)-(w/p)*log(A/A0),
    Bhat^h=lambda+xi^D E.

To see directly that the relevant coefficients really are the homogeneous constants, differentiate at fixed xi. P is then fixed, and the chain rule yields

    (partial_s Q0)|xi=-kappa_0/P_t,
    (partial_s Bhat)|xi=-kappa_0*xi^q/P_t.

Since P_t=p*A0^(1/p)*xi^(-(p-1))*(1+O(xi)), differentiation of E=xi^(-D)(Bhat^h-lambda) has order delta=p+q-1-D in xi. The same holds for partial_s ell, because e is constant and E is a unit. Thus every coefficient of ell below order delta is killed by the coefficient-field derivation. The constants of the finite algebraic coefficient extension of C(s) are C, so these coefficients are complex constants C_r. This proves the needed resonance interpretation without trusting an unfrozen predecessor.

For f(X)=sum_(j=0)^(N-1) a_j X^j, P and xi stay fixed under the actual polynomial target shear. Its whole transformed series, including all nonlinear and higher-order changes, is exactly

    E_f=xi^(-D)*((Bhat+sum_j a_j*xi^(q-pj))^h-lambda),
    ell_f=log(E_f/e).

All exponents q-pj are positive and the leading e is preserved by Section 3. Varying only a_j first changes ell at

    r_j=q-pj-D=delta-p(j+1)+1,
    1<=r_j<delta,
    [xi^r_j](ell_f-ell)=(h*b^(h-1)/e)*a_j.

Indeed the first binomial term has that order; every term with two or more new factors has strictly greater order, and passage to log divides the first change by e. The same conclusion holds after previously chosen legal shears, since b,e are unchanged. Order the distinct r_j increasingly. The coefficient at each such index is linear in its new parameter with the same nonzero diagonal and independent of parameters entering at higher indices. Successive choices therefore set all C_(r_j) to zero, uniquely. When N=0 this normalization is vacuous.

This uniqueness is for the unrestricted fixed-G0 fibre. It does not say the other resonant constants are zero or independent: they are determined by the full P and the chosen normalization, with their changes governed by the displayed all-order identity. It also does not authorize a shear that violates additional endpoint values.

For those values retain the distinct marked lines s=0 in S and u=0 in T. Define P_src=P(0,t) and P_miss=Pbar(0,c) using the fixed chart embedding. Requiring Q to have exactly the restrictions of Q0 on both lines is equivalent to

    f(P_src)=0,       f(P_miss)=0,       deg(f)<N.

If either restricted P is nonconstant, substitution C[X]->C[t] or C[c] is injective, so f=0. If both are constant, let a_1,...,a_r be their distinct values (r=1 or 2). The factor theorem gives exactly f divisible by product_i(X-a_i), a space of dimension max(0,N-r). Repeated values impose one condition, not two; there is no requirement of derivative vanishing. A fixed bottom row adds the independent condition f(P(s,0))=0 in the same way. These are equalities of full polynomial restrictions, not tests at selected endpoint points. The normalization above is permissible with such constraints only when its uniquely required f satisfies them.

## 5. Controls, universal identities, and the existence boundary

Worker-1's unbounded rational control can also be checked symbolically for arbitrary d>=4. Set R=s^(d+1)(s-1)^(d-1), Z=R*t^d, L=s(s-1)t, and P_*=Z^2. The identity

    J(Z,L)=(s(s-1)*R'-d*(2s-1)*R)*t^d=-Z

follows immediately from R'/R=(d+1)/s+(d-1)/(s-1). Hence

    Q_*=Z^3+1/(2Z)-kappa*L/(2Z^2)

has J(P_*,Q_*)=kappa. Expanding its square gives exactly the five-term residual displayed in worker-1. Z,L are polynomials in both selected charts, since substitution c=s^3 t+s gives

    Z=(1-u)^(d-1)*(uc-1)^d,       L=(1-u)*(uc-1).

Thus P_*,Q_* belong to I[P_*^(-1)], but Q_* does not belong to I. The term -kappa*L/(2Z^2) has strictly greater pole order than 1/(2Z) on each of the generic source divisors t=0,s=0,s=1, giving respectively 2d-1,2d+1,2d-3. In the chart it similarly gives orders 2d-3 at u=1 and 2d-1 at uc-1=0. On u=0, Z=(-1)^d, so Q_* is regular at every point of that line. These facts preserve, rather than erase, the failed affine membership conditions.

At t=infinity, W=Q_*^2-P_*^3 has leading term R^2*t^(2d) and next term -kappa*R*s(s-1)*t^(d+1). Therefore p=2d, q=3d, w=2d, D=4d, delta=d-1 and the asserted leading profile follow for every d>=4. This is a rational degree computation, not an application of a polynomial-source theorem to the rational pair.

The inverse formulas s=Z/(Z-L^d), t=(Z-L^d)^2/(Z*L^(d-1)) show K=C(Z,L), and D_(P_*)=-2Z^2*partial_L. Its constants are C(Z), so every rational mate differs from Q_* by f(Z) in C(Z). At generic t=0 the Laurent expansion of f(R*t^d) contains only exponents divisible by d, whereas the nonzero forced term of Q_* has exponent 1-2d. That exponent is not divisible by d and cannot be cancelled. This proves a fixed-P_* exclusion only; the simpler compositeness obstruction in Section 2 agrees with it. It proves nothing about all lower-array deformations of P_*.

The source-only primitive for P=t and the chart-only primitive for P=c omit one of the gluing hypotheses; they are not counterexamples. Worker-3's hostile example P=t^8, Q=t^12+t^6, Qtilde=Q+t is in both rings and keeps w=18,G0=2, but its Jacobian is zero and Qtilde-Q=t is outside C[P]. It correctly demonstrates the necessity of nonzero forcing. The positive bounded centralizer control P=s+t^2,Q=t is a source Keller pair only, not a claimed realization of the strict chart class.

## 6. Exact computational evidence

Both frozen executables were read before execution and run once, unmodified, with `timeout 120s python3 -B` followed by their absolute frozen paths. Both exited 0; neither timed out. They perform exact SymPy arithmetic and no network, git, or source writes.

- `worker-1/verify.py`: PASS for the positive full-ring inhomogeneous gluing example and determinant transition; source-only/chart-only exact-J controls; d=4,5,7 rational identities, chart embeddings, inverse field maps, leading residual terms, generic source pole orders, and rejection of the denominator mutant.
- `worker-3/verify_kernel.py`: PASS for the independent bounded total-degree kernel matrix of a source Keller pair; the full-membership zero-J hostile control; five power-degree profiles and the equality cancellation boundary; the complete generating identity and selected triangular coefficients; endpoint evaluation ranks including repeated values.

The control matrix has an independent behavioral oracle: direct differentiation and linear algebra on all polynomials of total degree <=6, with four independent commuting powers of P. The other checks compare direct substitutions, Jacobians, powers, or evaluation ranks with the proposed formulas. The formal series example is not a strict-chart Keller realization. The endpoint rank oracle treats constant endpoint values; the nonconstant case rests on injectivity of polynomial substitution. Universal validity comes from Sections 1–5, never from the finite samples, their logs, or repository-state checks.

CONDITIONAL SUFFIX THAT SURVIVES: Separate full polynomial primitives of the same Hamiltonian equation glue automatically in the literal q=1 common-field rings. Given a full nonzero-J mate at fixed complete P and the fixed leading data, all other full mates, their exact degree cutoff, their induced formal resonances, and their endpoint restrictions are classified above. Every permitted shear preserves the literal target subring C[P,Q]. Earlier necessary Kummer/forcing/integrality consumers may still be applied when their own hypotheses hold on that same source; this review does not independently certify those predecessor results.

UNNECESSARY DEPENDENCIES: The external centralizer theorem and polynomial-dependence citation are unnecessary. Root-multiplicity profiles, a pth-power polynomial leading coefficient, and Kummer genus are also unnecessary for this classification. The moving-G0 proportionality and the constant nature of the relevant resonance coefficients follow directly from full J, as shown above. The overlap theorem uses the given two polynomial charts and their unit group, not any claim of actual-chart admission.

NON-CLAIMS: No existence of M(P), no existence of either local polynomial primitive, no finite termination of a formal solution, no dimension bound while P varies, and no forced vanishing of all later resonant constants. No universal exclusion of the surviving G>=3 profiles follows from the fixed composite-P control. No cancellation on a generic fibre replaces affine polynomiality. No q>1 transfer, actual chart admission, reciprocal integrality, W16 conclusion, or JC2 conclusion is established. In particular, uniqueness when delta<p is conditional uniqueness, not an existence theorem or contradiction.

REOPENING CONDITION: For further progress, supply a proof or counterexample of full polynomial image compatibility for an allowed complete P-array, retaining every source/chart membership condition and any prescribed endpoint values. A profile-wide exclusion requires an obstruction uniform over all permitted lower-array deformations. A q>1 application requires its actual field embedding, unit/regularity argument, and actual source-degree adapter. Additional finite jets or independent formal constants alone supply none of these inputs.
