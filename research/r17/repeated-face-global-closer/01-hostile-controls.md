# R17-RF — hostile controls fixed before discovery

17 September 2026. This second checkpoint follows gap-map commit `3b53d7e3e243523693caab824dfd4345da4dcf50`. Terminal verdict: **OPEN**.

The provenance aliases and exact sibling pins are defined in `00-ingest-and-gap-map.md`. A control is not a polynomial JC2 counterexample unless it is a characteristic-zero polynomial pair on the original A2 with exact nonzero constant Jacobian and certified noninvertibility. None below is claimed to be such a pair.

No numerical or symbolic replay by this worker is claimed in this initial register. The identities below are fixed from the ingested packets; the planned independent checker will report exactly which it actually replays. Existing author proofs and existing finite checks retain their distinct evidence labels.

## C01 — complicated embeddings and ramified projections of automorphism fibres

For all d>=2 and k>=2, put

    P=x+y^d,
    Q=y+P^k.

This is an actual polynomial Keller automorphism, with

    B(U,V)=V-U^k,
    A(U,V)=U-(V-U^k)^d.

All four inverse identities must be checked separately. Although the coordinate fibres are isomorphic to A1, their original x-projections and their plane embeddings can be complicated; they must not be described as positive-genus coordinate fibres.

The simpler Q=y case has P=p => x=p-y^d and dx/P_y=-dy. The x-projection is ramified of degree d while the Q-coordinate is unramified. A Newton or trace calculation that rules out projection ramification alone already fails here.

Source: U2/00-frontier and AS/01 at the pins in the gap map. Label: **NEGATIVE-CONTROL**.

## C02 — leading-perfect-power data are not the full Keller identity

Abhyankar's recorded control is

    C=x^2*y*(y+1)^3,
    D=x*y*(y+1),
    J(C,D)=C.

It defeats a leading-perfect-power argument that omits the full native bracket and its constant row. It is NOT a Keller pair. Original provenance: Abhyankar, 1994, Lemma 3.5 / Remark 1 as recorded in AGENTS and the repository's literature audit. The explicit polynomial identity, not an unexamined wider literature claim, is the control to replay.

Label: **NEGATIVE-CONTROL**.

## C03 — the old three-high-row repeated-root RNS control

Fix u=2,v=4,r=2,s=3,beta=1 and

    a=(y^2+1)^2,
    p0=a^2, p1=y^2+1, p2=0,
    q0=a^3, q1=(3/2)*a*p1, q2=3/8,
    b=x^2.

The old row truncation passes despite a not dividing p1. The subsequent corrected third row exposes the pole recorded in R/09; it is not a solution of the complete native system. This is the exact reason one must retain the next equation, not a counterexample to the corrected all-row theorem.

A replay will distinguish: highest native coefficient equations, corrected row identities, and the full expanded Jacobian. A few zero high coefficients may never be reported as J=1.

Source: R/07–09. Label: **NEGATIVE-CONTROL**.

## C04 — exact rational RNS, all coprime r,s, with unavoidable poles

For u,v>=1, u!=v, r,s>1 and H=x^u*y^v, define

    P=H^r,
    Q=H^s+[kappa/(r*(u-v))]*x^(1-r*u)*y^(1-r*v).

Then J(P,Q)=kappa in C(x,y), but the added term has negative native exponents. It therefore does not lie in the allowed Q rectangle or in C[x,y]. The weighted Wronskian can be a multiple of y in this rational model, so the polynomial hypothesis in AS/01 is essential.

A second exact rational control, closer to a repeated mixed face, is

    C=x*(1+x*y), Z=y/(1+x*y), J(C,Z)=1,
    P=C^r,
    Q=C^s+Z/(r*C^(r-1)).

Its finite rational poles must be retained, even when every relevant differential identity holds in the original field.

Sources: AS/01 and R/12. Label: **NEGATIVE-CONTROL**.

## C05 — original-field finite ramification and non-diagonal polar coefficients

For e>=2,

    P=x+x^(e+1)*y,
    q0=1/(e*x^e),
    J(P,q0)=1.

At Q-a=t^e one has a larger inverse-different lattice but

    O^vee*dQ=O*dt.

Thus there is no differential principal part created by the strict lattice inclusion alone. The rational q0 has an actual affine pole; no claim of a polynomial mate is made.

The stronger AS/04 all-index family fixes d>=2,k>=1,c!=0,

    z=x-a, t=z^k*y,
    P=a+z*(1+c*t^d),
    I(t)=sum_{j=0}^{k-1} binom(k-1,j)*c^j*t^(d*j+1)/(d*j+1),
    Q0=kappa*I(t)/(P-a)^k.

The primitive is rational with J(P,Q0)=kappa. At the actual components of P=a, its leading polar vector is

    (0, kappa*B_(d,k)*tau_1, ..., kappa*B_(d,k)*tau_d),
    B_(d,k)=d^(k-1)*(k-1)!/product_{j=1}^{k-1}(d*j+1),
    1+c*tau_i^d=0.

Adding a rational h(P) adds one common polar coefficient and cannot cancel this non-diagonal vector. This is a genuine example of the kind of additional ORIGINAL-SOURCE global object a new argument would need. It is a solved sector, not a universal RNS adapter.

Sources: D1 via current PLAN/C0; AS/04. Labels: **NEGATIVE-CONTROL** and **AUTHOR-PROOF** for the all-family classification quoted there.

## C06 — local symplectic conductor gluing is possible

In T=C[[u,v]], for n>=1 and a!=0, take two inverse sheets

    f1=u,       g1=v,
    f2=u+v^n,   g2=v+a.

Both have df_i wedge dg_i=du wedge dv. Their x-functions meet along v=0 to order n while their y-values remain distinct. The local algebra

    T[[X]] / ((X-f1)*(X-f2))  subset T x T

has a nontrivial conductor with branch generator v^n. This is a local reducible normalization model, not one global polynomial map on A2. It refutes 'local symplectic gluing is impossible', but does not refute a correctly proved global original-plane prohibition.

Source: CG/01. Label: **NEGATIVE-CONTROL**.

## C07 — Briancon/Oka support and critical-point control

Write the polynomial in its printed variable order as

    h=x^2*(1+x*y)^4+3*x*(1+x*y)^3
      +(3-8*x/3)*(1+x*y)^2-4*(1+x*y)+y.

For the RNS-oriented degree rectangle use P(x,y)=h(y,x), exchanging simultaneously. The unswapped top is x^6*y^4; the swapped top is x^4*y^6. A prose occurrence of x^4*y^6 next to the unswapped formula must not be used as a coefficient identity.

The repository's exact witness checker verifies the swapped rectangle, pure extreme rows, signed strip, and the unit ideal (P_x,P_y). The polynomial has no affine critical point. A nonconstant resultant in a chosen projection does not contradict this: roots at infinity or degree degeneration contribute to the eliminant.

This control refutes a theorem using only the old support conditions, including repeated outer degeneracy, plus a claimed forced affine critical point. It does NOT satisfy a full polynomial Keller mate hypothesis supplied by the repository. Any successful criticality argument must use native information beyond this P-only filter.

Sources: `research/counterexample-target-20260910/literature/check_witnesses.py`; `LITERATURE-VERDICT.md` at `879244f58acf37e707e49a9a08210c16cbfd2ef5`; Artal Bartolo, Cassou-Nogues and Luengo Velasco, Cours de l'institut Fourier S24 (1993), 11–23, presenting Briancon's example. The repository cites Oka, Kodai Math. J. 6 (1983), 419–433, especially Corollary 6.2 and Remark 6.4. The new worker has not yet obtained a readable primary PDF for those two papers and does not claim a fresh primary proof audit.

Label: **NEGATIVE-CONTROL**. The planned native checker will independently replay the concrete polynomial/ideal facts rather than relying on the report's prose.

## C08 — a mixed remainder destroys the RB affine-critical-point inference

Let

    P0=x*y^3-y^2-y,
    P1=P0(x,y+x),
    Rextra(x,z)=3*z^2+3*x^2*z+x^4-2*z-x^2-x.

The exact identities in the LR packet are

    P1=P0+Rextra(x,x*y),
    P1_x-P1_y=(x+y)^3,
    P1_y(x,-x)=-1.

Consequently P1 has no affine critical point. Its remainder is polynomial in exactly the tempting allowed variables x,xy. Dropping its derivative terms to reuse RB would prove a false claim.

This particular P1 still has no polynomial mate: the legal inverse source shear sends it to P0, a solved family. A new argument may therefore seek a legal reduction rather than criticality, but must actually construct that move and prove decrease for GENERAL remainders; this example does not supply it.

Source: LR/05 at f7847086c1bced4256bab30366d9df0bdf971b2e. Label: **NEGATIVE-CONTROL**.

## C09 — complete native polynomial support and all nonconstant equations, but kappa=0

The strongest all-but-constant-equation model already in AS/01 is

    Z=x^2*y^3+x+y+1,
    P=Z^2,
    Q=Z^3+Z.

It has literal RNS rectangles for (u,v;r,s)=(2,3;2,3), monomial boundary roots, and J(P,Q)=0 identically. Hence every nonconstant native Jacobian coefficient is zero. Both homogeneous endpoint equations hold with kappa=0; they must not be advertised as the kappa!=0 endpoints.

Before replay, the predicted first face of t^6(P(x,t^-1)-p), using x=t*X, is (X^2+1)^2 after removal of the lowest t power. The nonzero roots are repeated. This face statement is an explicit planned check, not a claim of an already executed calculation by this worker.

The power difference is

    Q^2-P^3=2*Z^4+Z^2,

not a small remainder forced by the rectangles. This control must be shown to fail the exact nonzero-constant step of any new theorem. A proposed mechanism that never uses that step cannot distinguish it.

Source: AS/01. Label: **NEGATIVE-CONTROL**.

## C10 — a constant block coefficient is an actual automorphism

For a!=0, c constant, r>=2,

    P=y*(c*y-1)^r+a*x,
    Q=y.

This is polynomial Keller with J=a. Its inverse is

    B(U,V)=V,
    A(U,V)=(U-V*(c*V-1)^r)/a.

The nonconstant-L condition in RB/MC is indispensable. Repeated roots of a face polynomial or an inner factor do not alone force a critical point.

Source: U2/continuation/06 and C0 F10. Label: **NEGATIVE-CONTROL**.

## C11 — the two-ended integer squeeze already fails at the correct resultant

The retained exact model is

    W=t^2-v^(-2),
    A=W^2+v*t,
    B=W^3+(3/2)*v*t*W+(3/8)*v^2.

The historical audit distinguishes

    Res_t(A,B)=-(3*v^8+256)/4096,
    Res_t(dA/dt,dB/dt)=-1728*v^5.

The Laurent-unit statement concerns the second resultant. Its weight is (n-1)(m-1); the available two-end common-derivative-factor drop is only 2(n-1). The corrected integer interval is not empty. A new contact/resultant mechanism must beat the actual missing quadratic-versus-linear bound or use different data, not rename the old squeeze.

Source: CX/two-ended/handle sections 6–7. Label: **NEGATIVE-CONTROL**.

## C12 — source geometry and coordinate moves cannot be suppressed

The P2 forced-minimal identity-map family has E^2=-k for unbounded k while saturating the known UPPER bound; it maps to infinity, not a genuine finite nonproper component. It prevents importing a lower bound without the missing finite-image property.

The C0 control P=y+x^2, Q=x+P^2 is polynomial Keller. A signed-weight improvement is not automatically ordinary-degree descent. The only U5 source shears available for free are the ones whose complete positive-weight cone proof was read; a Puiseux substitution, blowup, localization, or x=z^e cover is not a polynomial source automorphism.

Sources and exact formulas: Table C, rows 6 and 16. Label: **NEGATIVE-CONTROL**.

## Attack admission matrix

No candidate is called successful by this table. These are obligations to discharge BEFORE proof investment.

| Proposed mechanism | Controls it must explicitly distinguish | Required falsifiable first step |
|---|---|---|
| Repeated face forces affine critical point | C01, C07, C08, C09, C10 | Exhibit native equations yielding a FINITE common zero of P_x,P_y, and identify the exact kappa!=0 use. A toric critical point fails the test. |
| Monomial-axis saturation propagates | C03, C04, C09 | A universal native-row implication, including every mixed correction; no fixed-root linearization with the omitted moving-root term. |
| First face forces literal BP/RB | C07, C08, C09, C10 | An explicit original-ring factorization matching every row of the published consumer; tied unsaturated rows and remainder derivatives retained. |
| Two-edge invariant | C03, C04, C09, C11 | One equation involving shared native coefficients and constant forcing, stronger than the already feasible one-integer resultant bounds. |
| Repeated face forces forbidden conductor property | C04, C05, C06, C12 | An actual finite same-x collision divisor with an additional GLOBAL property; normality or unit H cannot be inserted as the first lemma. |
| New decreasing invariant / successor-face descent | C01, C07, C08, C12 | Legal source/target automorphisms and a well-founded measure proved to decrease on the whole claimed class. A local Newton substitution is not a move. |
| Exact counterexample construction | C02, C03, C04, C09 | Expand the complete native J, retain nonzero kappa and polynomial support, then independently certify collision or noninvertible degree pair. |

The generic projection, source-root cover, coefficient-cover and Keller extension will be named separately in all subsequent calculations. An algebraic parameter dependence appearing at a repeated face is not assumed to be polynomial; it is one of the main potential falsifiers of a graph-propagation mechanism.

OPEN
