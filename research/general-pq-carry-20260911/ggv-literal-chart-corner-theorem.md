# The GGV corner theorem in the literal chart: at d=4 only the triple root survives

13 September 2026. **PROVED HERE at the literal-chart scope, with GGV
arXiv:1401.1784v3 as QUOTED-CHECKED external input: Astra one-shot with
the primary source (lane L-A; 338 exact SymPy assertions); independent
Astra-max adversarial audit PASS (lane R-A; fresh oracle with 386 exact
assertions; recorded in `chris-wave-independent-reviews-20260913.md`).
The audit confirms that no unaudited AUTHOR PROOF premise is used: the
only repository inputs are the independently reviewed front-end sections
(rectangle, monic corner, the coefficient condition [x^p y^(3p-1)]P=0)
and the independently audited strict signed-strip endpoint of the
root-trace note (section 4.2, equation (13)). Controller check: the two decisive GGV inputs were
verified verbatim in the arXiv:1401.1784v3 text: Theorem 7.11 ("Let (P,Q)
be a standard (m,n)-pair ... We have either v_(1,1)(A_0)>20, or
A_0=(4,12), (rho,sigma)=(4,-1), gamma=3 and en_(rho,sigma)(F)=(3,9)",
stated without algebraic closure) and Proposition 6.1(9)
(v_(1,1)(en_(rho,sigma)(P))<=v_(1,1)(en_(1,0)(P)) for every standard
pair), exactly as GGV use them in the proof of Corollary 7.12.**

**Theorem (literal-chart corner theorem).** Let P,Q be an actual polynomial
Keller pair in the literal (alpha,beta)=(1,3) chart with p=4m, q=4n,
gcd(m,n)=1, monic top forms (xy^3)^p, (xy^3)^q, rectangle, unique
signed-strip endpoint and [y^(3p-1)]P=0. Then

    [x^p]P=y^(3p),  [x^q]Q=y^(3q),
    ell_(4,-1)(P)=x^m(xy^4-lambda_0)^(3m),  ell_(4,-1)(Q)=x^n(xy^4-lambda_0)^(3n)

for some lambda_0!=0; hence the effective-root cubic is C=(A_p^(1/p))_+=y^3
and all thirteen squarefree leading strata of
`squarefree-cubic-leading-data-d4.md` are excluded for an actual Keller
pair at d=4. The proof bypasses the existential Corollary 7.13: the chart
data make (P,Q) an (m,n)-pair in L (v_(1,-1)(en_(1,0)P)=-2p<0, ratios
m/n, m>1 because p does not divide q); Proposition 5.20 standardizes it by
a y-translation tau alone; Proposition 6.1(9) gives
v_(1,1)(A_0)<=(p+3p)/m=16, so Theorem 7.11 forces the corner (4,12),
direction (4,-1), gamma=3; Propositions 6.1 and 6.4 give the face
c_P R^m with R=x r(xy^4), deg r=3, and gamma=3 makes r a cube; the face
inequality 4i-j<=4m at i=p forces [x^p]P(x,y+tau)=y^(3p); depression forces
tau=0 (without depression the conclusion is a translated triple root, still
excluding every squarefree stratum). The successor condition
(-1,1)<Succ(1,0)<(-1,0) is automatic from the unique signed-strip endpoint
(t_P=min(3p-j)/(p-i)>1), and Proposition 4.7's normalization is affine with
diagonal linear part for a gcd-minimal pair, preserving root
multiplicities. The remaining upper face ell_(-2,1)(P)=(y(xy^2-lambda_1))^p
(so lambda_1=c) and the full direction set {(4,-1),(-2,1),(-1,0),(0,-1)}
follow after target translations; the axis degree deg_x P(x,0)=m<=p-2 is
recovered afterwards, not assumed.

Two input corrections recorded by the lane: the thirteen strata satisfy
C=(A_p^(1/p))_+ and not A_p=C^p (e.g. H2b has C=y^3-(b^2/2)y,
A_p=y^(2p)(y^2-b^2)^(p/2)); and deg_x P(x,0)<=p-2 was proved in the
repository for the triple-root model only. Neither is used by the proof.
Controls: C1 (weak strip without the endpoint has Succ=(-1,1)), C2
(squarefree C^p with all support bounds but nonconstant Jacobian), C4
(the full GGV polygon with J=-2HH_y nonconstant: the shape is not a
terminal contradiction). Consequence: gcd(deg P,deg Q)!=16 now reduces to
the cusp problem in the triple-root chart (g=1) and in the g=2 Type I
chart (whose [x^p]P is automatically y^(3p)). JC2 remains OPEN.

Frozen lane files: candidate SHA256 `31fe95b9bac5bc28aa5feba8de594fc8d93b74aad9d7e57d6c014c776d428d9e`, checker SHA256 `39d133c6d75a6463abc8cb1c2bc4c77beb1784720d9f212020236cbbed7c444b` (copied
verbatim as `check_ggv_literal_chart_corner.py`).

The lane text follows unchanged.

---

# Literal cubic chart versus GGV normalization: bounded independent audit

Started 2026-09-13 18:54 UTC. Repository branch `chris`; repository is read-only throughout this lane. All created files stay in this directory. No delegation.

## Frozen working packet (before computations)

MODE: REVIEW, followed by the cheapest exact FALSIFY check if needed.

TERMINAL CLAIM: Original unrestricted plane Jacobian conjecture over C, with all four polynomial inverse identities, or a genuine plane Keller counterexample. This lane cannot promote either without full evidence.

LANE CLAIM: For a degree-sum-minimal counterexample in the repository's literal chart with (alpha,beta)=(1,3), gcd(p,q)=4, transport GGV v3 Corollary 7.13 to the literal coordinates by explicitly tracked transformations preserving root multiplicities of [x^p]P, and thereby deduce [x^p]P=y^(3p), equivalently C=y^3.

ESTABLISHED (input, to verify against local sources): monomial top forms (xy^3)^p and (xy^3)^q; literal rectangle and signed strip; [x^p]P=C(y)^p for monic cubic C; deg_x P(x,0)<=p-2; gcd(deg P,deg Q)=16; GGV's B minimizes degree gcd, while its special corner is obtained after an existential normalization.

FIRST GAP (provisional): Does the literal chart already satisfy the standard-pair successor condition, or can GGV's normalization achieve it while preserving the multiplicity partition of roots of C?

FALSIFIER: An explicit support-compatible polynomial pair with squarefree C for which the successor condition fails, together with an exact calculation showing that the necessary GGV normalization is not a multiplicity-preserving change of C. Such a non-Keller control does not refute a claim quantified only over genuine Keller counterexamples.

FORBIDDEN INFERENCES: Existence of some normalized minimal pair does not imply normalization of every literal chart with preserved leading-coefficient root data; a non-Keller control does not refute a Keller theorem; finite computations are not universal proofs; degree-gcd minimality is distinct from degree-sum minimality; no zero coefficient or root strata may be silently discarded.

CHECK: Primary-source audit of Definitions/Propositions 4.3,4.7,5.20, Corollaries 5.21,7.9,7.12,7.13 and Remark 7.14; exact support geometry and translations; independently specified SymPy checks of illustrative controls.

## Named predictions, stated before computing

PREDICTION S (successor): The literal chart does **not** automatically satisfy (-1,1)<Succ_P(1,0),Succ_Q(1,0)<(-1,0). The side condition is about the bottom/right Newton boundary, which is not determined by the monomial total-degree top form.

PREDICTION T (transport): GGV v3 plus the established literal-chart facts do **not** by themselves prove that only the triple-root stratum survives in the literal coordinates. The first obstruction is expected to be normalization/transport, rather than a failure of GGV's theorem.

These are audit predictions, not established results. Subsequent sections will record whether they survive.

## Audit checkpoint, before any symbolic Newton computation

The initial predictions require revision. Three source facts were missed by the previous dictionary:

1. GGV Definition 3.4 orders successors **counterclockwise**. The successor of (1,0) is the next upper-left edge normal, not a lower-right edge normal. The full front end includes the unique signed-strip endpoint, not merely its weak inequality.
2. The construction is expanded in GGV's **endnote 14**, embedded in the TeX proof of Proposition 4.7. After a coordinate flip, the extra operation is a y-translation; in the original orientation it is an x-translation (with harmless simultaneous signs in their displayed composition). Bad intermediate slopes are ruled out, not removed by an unspecified nonlinear shear. The proof of Proposition 4.7 further forces its initially chosen automorphism to be affine for a gcd-minimal pair.
3. More decisively, **Theorem 7.11 applies to every standard (m,n)-pair**. Proposition 5.20 first standardizes our pair using only a y-translation. Theorem 7.11 and Proposition 6.1(9) then force the (4,-1) corner and its face directly, without using the existential Corollary 7.13 or its successor normalization.

### Two corrections to the proposed input dictionary

The requested equality A_p=[x^p]P=C^p is not a repository fact for the thirteen strata. The actual definition is

    a=A_p^(1/p), monic at y=infinity; C=a_+.

For example H2b has

    C=y^3-(b^2/2)y,
    A_p=y^(2p)(y^2-b^2)^(p/2), b!=0,

so A_p != C^p. The root multiplicities of C and A_p are different data. Both are transported explicitly below. The equality C^p=A_p will also be examined as the stronger hypothetical input requested in the question.

Likewise deg_x P(x,0)<=p-2 is proved in `opposite-terminal-cluster-and-simple-face-exclusion.md`, section 4, **for the actual triple model with A_p=y^(3p)**. It is not a general squarefree-chart premise. This lane will not use it circularly to prove the triple-root conclusion. If imposed independently in the stronger hypothetical input A_p=C^p, it forces C(0)=0.

### New named predictions, still before computations

PREDICTION U (upper boundary): for support S in the rectangle with U=(p,3p), [y^(3p)]P=x^p, and unique equality in j-i<=2p, put

    t=min_{(i,j) in S, i<p} (3p-j)/(p-i).

Then t>1 and Succ_P(1,0)=primitive(-t,1), so the successor condition is automatic. The weak strip without its unique endpoint can have t=1. The analogous statement holds for Q.

PREDICTION R (direct regular-corner proof): for the actual Keller chart, after the y-translation of Proposition 5.20, Proposition 6.1(9) gives v_(1,1)(A_0)<=16. Theorem 7.11 forces A_0=(4,12), direction (4,-1), gamma=3, and en(F)=(3,9). Consequently

    ell_(4,-1)(P)=x^m(xy^4-lambda_0)^(3m), lambda_0!=0.

The bound 4i-j<=4m forces the translated A_p to be y^(3p). Original depression then forces the translation parameter to vanish. Thus PREDICTION T is expected to be false: the bridge is repairable and all thirteen actual squarefree leading strata are excluded at the lane's stated scope.

PREDICTION C1 (weak-strip control): for p=8, q=12,

    P0=x^p*y^(3p)+x^(p-2)*y^(3p-2)+y+1,
    Q0=x^q*y^(3q)+x^(q-2)*y^(3q-2)+x+y+1,

the rectangle, monomial top forms, depression, and axis degree bounds hold, but Succ(1,0)=(-1,1). Their signed-strip endpoints are not monomials. This falsifies the weak-support version of automatic strictness, not the actual-chart version.

PREDICTION C2 (squarefree non-Keller control): let C=y^3-y, R=xC-y, p=8, q=12,

    P=R^p+1, Q=R^q+x+1.

They have the literal rectangles, monomial top forms, strict signed-strip endpoints, depression, degree ratio 2:3, degree gcd 16, and the stated axis bounds. Their successors are both (-2,1). A_p=C^p has three roots each of multiplicity p, so no y-translation makes the pair standard: the best v_(1,-1)(st_(1,0)) is zero. Their determinant is exactly -p R^(p-1) R_y, not a nonzero constant. This is a control on support-only inferences; it cannot refute the Keller-dependent Proposition 5.20.

PREDICTION C3 (multiplicity controls): affine substitution (x,y)->(u x+r,v y+s), uv!=0, sends A_p to u^p A_p(vy+s), preserving its root multiplicity partition. After monic normalization, it sends the actual C=(A_p^(1/p))_+ to v^(-3) C(vy+s), preserving C's root multiplicity partition separately. Translation alone cannot standardize C^p for squarefree C; it can standardize a double-plus-simple C^p by moving the double root to zero; and it can standardize each of the thirteen actual A_p by moving a root of normalized multiplicity lambda_i>1 to zero.

PREDICTION C4 (full-shape non-Keller control): with lambda_0=lambda_1=1, set

    R0=x(xy^4-1)^3, R1=y(xy^2-1),
    H=R0+R1^4-x^4*y^12,
    P=H^2+1, Q=H^3+x+1.

Their Newton polygons are 2 and 3 times conv{(0,0),(1,0),(4,12),(0,4)}, their positive faces are the displayed GGV powers, and A_p=y^(3p). Nevertheless J(P,Q)=-2 H H_y is nonconstant. Thus the triple-root shape is not a terminal contradiction.

PREDICTION F (face eigenform): for L!=0 and z=xy^4, the polynomial

    F=xy (z-L)(5L-4z)/(5m L^2)

satisfies [F,(x(z-L)^3)^m]=(x(z-L)^3)^m and has (4,-1)-degree 3 and endpoint (3,9). This independently checks the face's stated eigenform arithmetic; it is not a proof of the universal corner classification.

## Read-only provenance

Repository base at source freeze: `0d8332cf80518223059c15e86b6bb1981ba982cf`. No repository patch is produced.

- `AGENTS.md`: `1eb93951851efcf5169cd90e67a2bd777fbb6148c8ca15936526782f439b289c`
- `docs/target.md`: `046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab`
- `PLAN.md`: `690779241955c253684b5b08c93115a5d9c47a50ff593fed365e71542a055bb2`
- `docs/proof-graph.yaml`: `ca5428396eb49df3bb86790384d1a3c9c6f360538d2f2249f90c23843a28c5bf`
- `research/general-pq-carry-20260911/unrestricted-minimal-source-front-end.md`: `900daedb078161b766e7014f38c28cc8196322b81c947abf4a6e624c20d21637`
- `research/general-pq-carry-20260911/ggv-normalization-dictionary.md`: `d5ce8d56ca6b0ef22cf4c480294c5f516aaaf66e8c85998529c49c9f58e847a9`
- `research/general-pq-carry-20260911/gcd16-corner-normalization-and-controls.md`: `ecdd1cb0643f5dc38861c81b8f9f5b1d7986ccd5d99818d9fb2c1b4fd8f04edf`
- `research/general-pq-carry-20260911/squarefree-cubic-leading-data-d4.md`: `ab76553fe8a09372208087f1874993a83b9ef02af3134a0199e7a2964d164157`
- `research/general-pq-carry-20260911/literature-calibration-20260913.md`: `49f87fb0969b63deebe55412ae9c0dcb542c359ad02668af8dc65d585209713c`
- `research/general-pq-carry-20260911/horizontal-cubic-double-root-exclusion.md`: `18d65b9b376f724ebd26ba40d384652c3949aee834240c802d9eec08cc3e4c39`
- `research/general-pq-carry-20260911/opposite-terminal-cluster-and-simple-face-exclusion.md`: `b200a6dc85e781bc1f9639ab05823ef733af7b23798351bdc9e41efaa95b9627`
- `research/general-pq-carry-20260911/integral-characteristic-magnus-contact.md`: `31051fcec2b4564988a11b850162c3b95efa99797bf97ae65fc2771ab0f7ead4`

Primary-source downloads: [GGV v3 PDF](ggv-v3.pdf), [exact TeX](ggv-v3.tex), [layout text](ggv-v3.txt).

- `ggv-v3.pdf`: `8b4267512c438c7ceda7e30cb63c225a554cf0d2195dc6325e9d1e42ab520c60`
- `ggv-v3.tex`: `b4908fd596d555c745b3bdce9613e64c056052d7237efc1419d9c24c0e6004d5`

## Primary-source statements: QUOTED/CHECKED, not proved here

Source: J. A. Guccione, J. J. Guccione and C. Valqui, *On the shape of possible counterexamples to the Jacobian Conjecture*, [arXiv:1401.1784v3](https://arxiv.org/pdf/1401.1784v3), 30 May 2016. Pages below are the PDF's printed page numbers. The original wording is available in the downloaded PDF and unchanged TeX. Short prose fragments in quotation marks are verbatim; the displays below give the complete quantified mathematical statements in transcription. This distinguishes source text from the proofs supplied by this lane.

Conventions (sections 1–3): K has characteristic zero; section 5 onward assumes algebraic closure unless explicitly stated otherwise. Here K=C. L=K[x,y], whereas L^(l)=K[x^(1/l),x^(-1/l),y]; in particular L^(1) is Laurent, not plane polynomial. For support S,

    v_(rho,sigma)(P)=max_{(i,j) in S}(rho*i+sigma*j),
    ell_(rho,sigma)(P)=sum_{rho*i+sigma*j=v_(rho,sigma)(P)} P_ij*x^i*y^j,
    Dir(P)={(rho,sigma) primitive integral: #Supp(ell_(rho,sigma)(P))>1}.

The endpoint order and the successor order follow the counterclockwise orientation (Notation 1.6, Definition 3.4). GGV's B is the minimum of gcd(deg P,deg Q) over counterexamples, or infinity if none exists. A minimal pair is a counterexample attaining B (section 4, p. 14). Corollary 6.6, p. 34, gives B>=16.

### Definition 4.3 (section 4, p. 15; TeX lines 1524–1534)

Verbatim label: “a standard $(m,n)$-pair”. The complete definition is:

    m,n in N, gcd(m,n)=1, m,n>1;
    P,Q in L^(l) (respectively P,Q in L).

    (P,Q) is an (m,n)-pair iff
      [P,Q] in K*,
      v_(1,1)(P)/v_(1,1)(Q)=v_(1,0)(P)/v_(1,0)(Q)=m/n,
      v_(1,-1)(en_(1,0)(P))<0.

    An (m,n)-pair is standard iff
      P,Q in L^(1) and v_(1,-1)(st_(1,0)(P))<0.

Standardness does not include a successor condition. Polynomial membership in L, when needed later, must be checked separately.

### Proposition 4.7 (section 4, pp. 16–18; TeX from line 1665)

Verbatim opening: “Let $(P,Q)$ be a minimal pair.” Its quantified assertion is

    for every minimal pair (P,Q), there exist coprime m,n in N
    and phi in Aut(L) such that (phi(P),phi(Q)) is an (m,n)-pair,
    deg phi(P)=deg P, deg phi(Q)=deg Q, and
    (-1,1)<Succ_phi(P)(1,0),Succ_phi(Q)(1,0)<(-1,0).       (4.5)

The condition m,n>1 comes with being an (m,n)-pair.

The initial construction invokes van den Essen, Corollary 10.2.21, to obtain

    (a,b) in Supp(phi(P)) subset [0,a] x [0,b], 1<=a<=b. (4.6)

This implies ell_(1,1)(phi(P))=lambda_P*x^a*y^b. Theorem 2.6 excludes a=b. The proof supplies the proportional Q rectangle in (4.12). It then proves degree preservation. The successor construction, hidden by the main-text reference to an endnote, is reconstructed below from **endnote 14, pp. 66–67, TeX lines 1681–1791**.

### Proposition 5.20 (section 5, p. 29; TeX from line 2997)

    for every (m,n)-pair (P,Q) in L^(1), there exists phi in Aut(L^(1))
    such that (phi(P),phi(Q)) is standard,
    deg phi(P)=deg P, deg phi(Q)=deg Q,
    en_(1,0)(phi(P))=en_(1,0)(P).

    If (-1,1)<Succ_P(1,0),Succ_Q(1,0)<(-1,0),
    the same strict inequalities hold after phi.
    If P,Q in L, phi can be chosen in Aut(L).

The proof uses the identity when already standard. Otherwise its final explicit coordinate formulas are

    phi(x)=x,  phi(y)=y+lambda,  lambda in K*.

It additionally preserves both ordinary top forms and, when both old successors are less than (-1,0), preserves the two successor directions themselves. The Keller hypothesis is part of the words (m,n)-pair throughout; this is not a theorem about arbitrary polynomials with the same support.

### Corollary 5.21 (section 5, p. 29; TeX from line 3058)

Verbatim hypothesis: “If $B<\infty$”. The full assertion is

    B<infinity => there exist a Jacobian pair (P,Q) and coprime m,n>1:
      (1) (P,Q) is a standard (m,n)-pair in L;
      (2) gcd(deg P,deg Q)=B and (P,Q) is a counterexample;
      (3) st_(1,1)(P)=en_(1,0)(P);
      (4) (-1,1)<Succ_P(1,0),Succ_Q(1,0)<(-1,0).

Its proof invokes Propositions 3.7, 4.7 and 5.20. This is existential and cannot by itself be applied to an arbitrary supplied pair.

### Corollaries 7.9 and 7.12; Remark 7.14 (section 7)

Corollary 7.9, p. 45:

    for every standard (m,n)-pair in L,
    (a,b)=(1/m)en_(1,0)(P) lies in N x N and gcd(a,b)>2.
    In addition, B!=ell and B!=2ell for every prime ell.

At our right endpoint this gives gcd(4,12)=4>2; it does not select a root multiplicity partition.

Corollary 7.12, p. 47, over any characteristic-zero field:

    B=16 or B>20.

This statement concerns the global minimum B, not every individual degree gcd.

Remark 7.14, p. 49, introduces its finite lists with “submit without proof”. It provides no additional proved premise here. With its notation B0=(1/m)st_(1,0)(P), B1=(1/m)en_(1,0)(P), the lists include (4,12) but do not replace Theorem 7.11.

### Theorem 7.11 and the necessary regular-corner input (sections 5–7)

Theorem 7.11, p. 45 (proof pp. 46–47), **is universal over standard pairs**, without a minimality or successor hypothesis:

    for every standard (m,n)-pair, with the starting data defined
    above Proposition 6.4, either

      v_(1,1)(A0)>20,

    or

      A0=(4,12), (rho,sigma)=(4,-1), gamma=3,
      en_(rho,sigma)(F)=(3,9).

Definition 5.5, p. 21, requires a regular corner (A,(rho,sigma)) to have

    (rho,sigma) in ((1,-1),(1,0)],
    A=(a/l,b)=(1/m)en_(rho,sigma)(P),
    b>=1, b>a/l, and (rho,sigma) in Dir(P).

Proposition 6.1 and Definition 6.2, pp. 30–31, give the unique type-II.b starting corner of a standard pair. The facts used here are

    sigma<0,
    v_(rho,sigma)(P),v_(rho,sigma)(Q)>0,
    v_(rho,sigma)(P)/v_(rho,sigma)(Q)=m/n,
    [ell_(rho,sigma)(P),ell_(rho,sigma)(Q)]=0,
    v_(1,1)(en_(rho,sigma)(P))<=v_(1,1)(en_(1,0)(P)).    6.1(9)

The discussion preceding Proposition 6.4 defines A0=(1/m)en_(rho,sigma)(P), A0'=(1/m)st_(rho,sigma)(P), and gamma=m_lambda/m, where m_lambda is the selected nonzero-root multiplicity of the (rho,sigma) face polynomial in z=x^(-sigma/rho)y. Proposition 6.4 supplies polynomial common face roots and A0,A0' in N0^2. These are inputs from GGV, not claims verified by our finite examples.

### Corollary 7.13 (section 7, pp. 47–48; TeX from line 4831)

Verbatim opening: “If $B=16$, then there exist”. Its full quantified content is

    B=16 => there exist coprime integers m,n>1,
    a standard (m,n)-pair (P,Q) that is a minimal pair,
    and lambda_0,lambda_1,lambda_P,lambda_Q in K*, such that

      Dir(P)=Dir(Q)={(4,-1),(-2,1),(-1,0),(0,-1)},        (7.23)

      R0=x(xy^4-lambda_0)^3,
      ell_(4,-1)(P)=lambda_P R0^m,
      ell_(4,-1)(Q)=lambda_Q R0^n,                     (7.24)

      R1=y(xy^2-lambda_1),
      ell_(-2,1)(P)=lambda_P R1^(4m),
      ell_(-2,1)(Q)=lambda_Q R1^(4n).                 (7.25)

    The (4,-1)-homogeneous F of Theorem 2.6 has
      en_(rho,sigma)(F)=(3,9), where (rho,sigma)=(4,-1).

Its proof starts with a pair satisfying Corollary 5.21. It makes no further source change. To obtain all four directions, the final step adds constants to P,Q if necessary. Those target translations preserve every positive-degree leading coefficient.

A minor source typo must not be propagated: late in the proof the text writes powers mu^m R1^m after having proved that the face is a 4m-th power. The displayed statement (7.25), the immediately preceding 4m-th-power conclusion, and the endpoint (4m,12m) all require the exponent 4m. This lane uses (7.25) and reconstructs that step directly below.

## PROVED HERE: the geometry available before GGV's exclusion

Write p=4m, q=4n. The chart gives q>p and p not dividing q. Thus gcd(m,n)=1 and n>m>1. The rectangle and the nonzero upper-right monomial give

    deg P=4p=16m, deg Q=4q=16n,
    deg_x P=p=4m, deg_x Q=q=4n,
    en_(1,0)(P)=st_(1,1)(P)=(p,3p),
    en_(1,0)(Q)=st_(1,1)(Q)=(q,3q).

In particular v_(1,-1)(en_(1,0)(P))=-2p<0 is automatic. Together with the actual nonzero constant Jacobian these facts already make the literal pair an (m,n)-pair in L. They do not yet establish standardness.

Put A_p=[x^p]P and nu=ord_0(A_p). Then exactly

    ell_(1,0)(P)=x^p A_p(y),
    st_(1,0)(P)=(p,nu), en_(1,0)(P)=(p,3p),
    standardness <=> nu>p.

The direction (1,0) is in Dir(P) precisely when nu<3p. These formulas need no assumptions on intermediate coefficients of A_p.

### The successor and the whole direction set are different questions

Let S=Supp(P), U=(p,3p), and consider all (i,j) in S with i<p. There is at least one: otherwise x^p divides P, so x^(p-1) divides both partial derivatives of P and hence divides its Jacobian with Q, impossible since p>=8. Because [y^(3p)]P=x^p, all those j are strictly less than 3p. Define

    t_P=min_{(i,j) in S, i<p} (3p-j)/(p-i).

The first supporting normal reached counterclockwise after (1,0) is exactly

    Succ_P(1,0)=primitive(-t_P,1).                     (S)

Proof: for weights (-t,1), the value at U minus the value at (i,j) is (3p-j)-t(p-i). It is positive until the smallest displayed ratio is reached. For all preceding first-quadrant weights U remains the maximum by the rectangle. This also fixes the orientation unambiguously.

The weak strip gives t_P>=1. The **actual source endpoint** gives strictness: substituting w=xy,

    x^(2p)P(x,w/x)=sum P_ij*x^(2p+i-j)*w^j,

so its specialization w^(3p) at x=0 means that the only support point with j-i=2p is U. Therefore t_P>1. Finiteness gives

    (-1,1)<Succ_P(1,0)<(-1,0).

The proof for Q is identical. This is automatic in both the triple and squarefree candidate strata of the full actual chart. The weaker list consisting only of the rectangle, weak strip, top forms, depression and axis bound does not suffice: C1 is its exact counterexample.

Before applying the Keller-dependent corner theorem, the **entire** Dir(P) is not determined by A_p and these bounds. Lower coefficients can insert additional edges. Equation (S), the right endpoints, and the stated forbidden interval are all that follows without using further conditions. The explicit controls below exhibit different full direction sets with the same top corner. After the direct theorem and the checked upper-face argument, the full direction set is determined up to target constants.

### The stronger hypothetical input A_p=C^p requested in the question

For C=(y-e1)(y-e2)(y-e3) with three distinct roots,

    nu=p if one ei=0, and nu=0 otherwise.

After y->y+tau, replace ei by ei-tau; hence nu can only be 0 or p. Standardness is impossible by y-translation. Thus an actual Keller pair satisfying this stronger squarefree input is already excluded by Proposition 5.20; these are not the thirteen repository strata.

For C=(y-e)^2(y-f), e!=f, nu is 2p, p, or 0 according as the origin is the double root, the simple root, or neither. Translation by tau=e gives standardness; translation by tau=f does not. A depressed double-plus-simple cubic has 2e+f=0 and no zero root, so A_p=C^p would violate the separately imposed axis bound. For C=(y-e)^3, translation by e gives nu=3p; the depressed triple is already C=y^3 and standard.

Depression of the stronger squarefree input gives e1+e2+e3=0. If the axis bound is also imposed, C(0)=0, so up to nonzero root scale it is C=y(y^2-b^2). The additional condition A_(p-1)(0)=0 is required for degree at most p-2. Both hold in control C2.

### The thirteen actual squarefree-C strata

Here A_p=product(y-b*s_i)^(p*lambda_i), not C^p. Every lambda_i is nonnegative, none equals one, and their sum is three. Thus at least one lambda_i exceeds one. Moving its root to zero is exactly the standardizing translation permitted by Proposition 5.20; no roots merge. At least two lambda_i are positive in each of the thirteen rows.

The following table is valid for arbitrary admissible p,q, and arbitrary b!=0. The Q endpoint is obtained by replacing p by q.

| Stratum | nu/p in printed coordinates | One translation tau/b | New nu/p |
|---|---:|---:|---:|
| H2a | 0 | -1 | 5/2 |
| H2b | 2 | 0 | 2 |
| H2c | 0 | 1 | 3/2 |
| H4a | 0 | -1 | 11/4 |
| H4b | 0 | -1 | 9/4 |
| H4c | 0 | 7 | 5/4 |
| H4d | 5/2 | 0 | 5/2 |
| H4e | 0 | -1 | 9/4 |
| H4f | 0 | -2 | 2 |
| H4g | 0 | 5 | 5/4 |
| H4h | 0 | -1 | 7/4 |
| H4i | 1/2 | 1 | 5/4 |
| H4j | 3/2 | 0 | 3/2 |

For every row st_(1,0)(P)=(p,nu) and en_(1,0)(P)=(p,3p). H2b, H4d and H4j are standard as printed; H4i has a zero root but is not standard. Exact numerical instantiation at p=8,q=12 checks this table; the arbitrary-p,b statement follows from the displayed factorization, not from those instantiations.

## PROVED HERE: tracking Proposition 4.7's actual normalization

### Endnote 14 is an explicit construction

Start with GGV's subrectangular pair (Pbar,Qbar). Set psi1(x)=y, psi1(y)=-x. In the flipped coordinates the top corner is (b,a), with b>a. If the predecessor of (0,1) is already below (1,0), the extra map is the identity. Otherwise Theorem 2.6 and Proposition 2.11 give

    ell_(1,0)(P1)=mu*x^b*(y-lambda)^a.

The map tau(x)=x, tau(y)=y+lambda makes that face monomial. GGV then **exclude**, rather than transform away, predecessors in [(1,-1),(1,0)): the boundary direction uses their reference [4] (Cassou-Noguès), and the strict interval is excluded by the polynomial eigenform and its endpoint arithmetic. No nonlinear shear is inserted to eliminate those slopes.

Their displayed composition back to the original orientation is

    psi1 o tau o psi1 : (x,y) -> (-x+lambda,-y).

The simultaneous signs arise because they use psi1 twice, not psi1 inverse. Composing away those signs gives a pure x-translation. As written, the effect is exactly

    [x^p]P(-x+lambda,-y)=(-1)^p A_p(-y).

It preserves the entire multiplicity partition of A_p. For the literal chart the aligned top y-coefficient is already x^p, so the corresponding flipped leading x-coefficient is already monomial and this translation step is unnecessary. The full source endpoint independently excludes the boundary direction; this lane does not need to import the Cassou-Noguès theorem separately.

### The initial automorphism is affine in the minimal case

Here is a short proof of the stronger consequence implicit in GGV's proof. Suppose a source automorphism phi gives proportional positive rectangles with corners m(a,b), n(a,b), where a,b are positive integers and gcd(m,n)=1. Set psi=phi^(-1), M=deg psi(x), N=deg psi(y). Then M,N>=1. The unique corner monomial of each transformed component strictly dominates every other monomial after applying psi, because their x- and y-exponents are separately bounded. Therefore

    deg P=m(aM+bN), deg Q=n(aM+bN).

The original gcd is aM+bN and the transformed gcd is a+b. If the original pair realizes B, both pairs are counterexamples and

    B=aM+bN >= a+b >= B.

Since a,b>0, equality forces M=N=1. Thus psi and phi are affine. This argument uses only GGV's displayed two rectangles and minimality, and avoids even the coordinate-degree divisibility theorem invoked in its longer proof.

In our chart B=16 because gcd(deg P,deg Q)=16 and GGV gives B>=16. The homogeneous linear parts of phi(x),phi(y) must take the two distinct factors x,y of (xy^3)^p to the coordinate factors of another monomial. Unique factorization forces a diagonal or antidiagonal linear part. The latter exchanges the multiplicities p and 3p and contradicts GGV's a<b orientation. Hence

    phi(x)=u*x+r, phi(y)=v*y+s, uv!=0.

For every polynomial with deg_x P=p,

    [x^p]phi(P)=u^p A_p(v*y+s).                        (A)

The lower x rows cannot contribute to x^p. Roots e of A_p become (e-s)/v with their multiplicities unchanged. After monic normalization, its Laurent root and cubic positive part transform as

    a_new(y)=v^(-3)a(v*y+s),
    C_new(y)=v^(-3)C(v*y+s).                           (B)

Every negative Laurent power remains negative at infinity under an affine substitution, which proves the second equality even when a is algebraic. Thus root multiplicities of A_p and of C are each preserved, without identifying the two partitions.

This directly defeats the previous dictionary's generic-shear objection at the relevant scope. An arbitrary shear can change a leading coefficient, but it cannot be the normalization between these positive subrectangular gcd-minimal pairs. Formula (A), not invariance under all polynomial automorphisms, is the needed claim.

## PROVED HERE: direct regular-corner theorem, independent of Corollary 7.13

**Theorem.** Let P,Q be an actual polynomial Keller pair in the literal (alpha,beta)=(1,3) rectangle, with p=4m, q=4n, gcd(m,n)=1, m,n>1, monic top forms (xy^3)^p,(xy^3)^q, and [y^(3p-1)]P=0. Then

    A_p=y^(3p), B_q=y^(3q),
    ell_(4,-1)(P)=x^m(xy^4-lambda_0)^(3m),
    ell_(4,-1)(Q)=x^n(xy^4-lambda_0)^(3n),             (T)

for some lambda_0!=0. In particular C=(A_p^(1/p))_+=y^3. This theorem does not assume the axis degree bound, the thirteen-stratum classification, the successor condition, or degree-sum minimality.

**Proof.**

1. The degree ratios and en_(1,0) computed above make (P,Q) an (m,n)-pair in L. Proposition 5.20 supplies a single tau with Ptau=P(x,y+tau), Qtau=Q(x,y+tau) standard. It allows tau=0. The rectangle, monic corner, two degrees and right upper endpoints are unchanged.

2. Let (A0,(rho,sigma)) be the starting regular corner of this standard pair. Proposition 6.1(9) gives

       v_(1,1)(A0)
       <= (1/m)v_(1,1)(en_(1,0)(Ptau))
       = (p+3p)/m = 16.

   Therefore the alternative v_(1,1)(A0)>20 in Theorem 7.11 is impossible. We obtain, for this very translated pair,

       A0=(4,12), (rho,sigma)=(4,-1), gamma=3,
       en_(4,-1)(F)=(3,9).

   This is a universal theorem applied to a verified input, not an existential representative being identified with our pair.

3. Propositions 6.1(2)–(4) and 6.4 give a polynomial (4,-1)-homogeneous R with

       ell_(4,-1)(Ptau)=c_P R^m,
       ell_(4,-1)(Qtau)=c_Q R^n,
       en_(4,-1)(R)=(4,12).

   Integer support and homogeneity force

       Supp(R) subset {(1,0),(2,4),(3,8),(4,12)},
       R=x*r(T), T=xy^4, deg r=3.

   Gamma=3 means that the selected nonzero root lambda of the face of Ptau, written with z=x^(1/4)y, has multiplicity 3m. It follows that r(z^4) has multiplicity three at z=lambda. The derivative of z->z^4 at lambda is 4lambda^3!=0, so r(T) has a triple root at T=lambda^4. Since deg r=3,

       R=c*x*(xy^4-lambda_0)^3, lambda_0=lambda^4!=0.

   Absorb c into c_P,c_Q. Monicity of the original upper-right coefficients forces both resulting leading constants to be one. This proves the translated version of the two faces in (T). The fourth-root coordinate is used only to read a root multiplicity; no plane automorphism, polynomial descent or change of the actual pair is inferred from it.

4. Every monomial x^i y^j of Ptau satisfies 4i-j<=4m. At i=p=4m this gives j>=12m=3p. The rectangle gives j<=3p. Therefore

       A_p(y+tau)=[x^p]Ptau=y^(3p).

   Hence A_p(y)=(y-tau)^(3p). Its coefficient of y^(3p-1) is -3p*tau. The original depression gives zero, so tau=0. The identical face bound for Qtau gives B_q(y+tau)=y^(3q), and therefore B_q=y^(3q) as well. The face identities are now literal original-coordinate identities, proving (T). Finally the monic Laurent p-th root of A_p is exactly y^3, so C=y^3. QED.

The only imported mathematical facts in this proof are the stated GGV results and the input chart. No finite checker output is a premise. All lower coefficients, Magnus constants, zero coefficient strata, Kummer degrees and possible cusp parameters remain arbitrary until the universal hypotheses themselves constrain them.

### Consequence for the fourteen leading strata

Every one of the thirteen squarefree rows has at least two distinct roots of A_p with positive multiplicities. Affine translations preserve those distinct roots. The theorem forces a single root of multiplicity 3p, which contradicts every such row. Equivalently their squarefree C cannot become y^3 under (B). Thus **all thirteen squarefree strata are excluded for an actual Keller pair in this d=4 literal chart**, and the triple-root stratum is the only one not excluded by this argument. This is an exclusion of leading strata, not existence of a triple-root Keller pair.

## PROVED HERE: the remaining Corollary 7.13 face and its transport

The preceding theorem gives standardness directly in the original depressed coordinates. Minimality in GGV's sense holds because B=16. The rectangle gives st_(1,1)(P)=en_(1,0)(P), and equation (S) with the unique source endpoint gives the two successor conditions. Thus every condition used from Corollary 5.21 in the proof of Corollary 7.13 is now verified for the literal pair.

For completeness, reconstruct the rest of that proof rather than turn its existential statement into a universal one by assertion. The right face ends at U=(p,3p), the unique total-degree corner. No direction of P or Q lies between (4,-1) and (1,0]. Let

    eta=min(Succ_P(1,0),Succ_Q(1,0)).

Then (-1,1)<eta<(-1,0). Moreover eta<(-3,1). Indeed the actual source endpoint implies Q is integral over C[x,P] (`integral-characteristic-magnus-contact.md`, section 2, whose integrality statement allows arbitrary p:q). Its elementary consequence is P(0,y) nonconstant: otherwise specialization of its monic relation would force Q(0,y) constant too, contradicting the Jacobian. Thus P has some (0,k), k>0, and the ratio in (S) is at most (3p-k)/p<3. The same argument with P,Q exchanged is available; already the P inequality gives the required bound for their minimum.

All weights from (4,-1) through eta have positive value on the corresponding upper-right corner. If eta is initially a direction only of Q, exchange P,Q and m,n for this upper-face argument. Both components are already standard by (T), and applying Proposition 6.1 and Theorem 7.11 to the swapped pair supplies the same ratio en(F)/A0=3/4. We may therefore assume eta is a direction of the selected P. It then lies at or before the last direction with the positivity property in Proposition 7.1. For Corollary 7.2, the initial direction is (4,-1), is a direction of both polynomials, has positive weights, and has proportional upper endpoints (4,12) with second coordinate larger than the first. The ratio en(F)/A0=3/4 is in lowest terms. Its conclusion initially gives an eta-homogeneous H in L^(1). Since H^(4m)=ell_eta(P) is in L, the x-adic valuation satisfies 4m*ord_x(H)>=0. A Laurent polynomial in x with polynomial y coefficients and nonnegative x-adic valuation belongs to L. Thus H is a plane polynomial, with

    ell_eta(P)=H^(4m), st_eta(H)=(1,3).

The other endpoint of H has smaller x-coordinate, is integral and nonnegative, and therefore is (0,k). Since eta<(-3,1), k>0; since eta>(-1,1), k<2. Thus k=1,

    eta=(-2,1), H=mu*y*(xy^2-lambda_1), lambda_1!=0.

The leading coefficient at (p,3p) is one, so the P face is exactly

    ell_(-2,1)(P)=[y(xy^2-lambda_1)]^p.

The other component has the same face and lambda_1. To check this explicitly, write T=xy^2. An eta-homogeneous Q face has form y^q*g(T). The highest weighted bracket vanishes because its weight is p+q+1>0, whereas the constant Jacobian has weight zero. With the P face y^p*f(T), f=(T-lambda_1)^p, its coefficient is

    y^(p+q+1) [q*f'(T)*g(T)-p*f(T)*g'(T)].

Thus (T-lambda_1)*g'=q*g, whence g=(T-lambda_1)^q by the monic top coefficient. This also proves that eta is a direction of both components if it was initially a direction of only one. Equivalently this is GGV's (7.25), whose exponent is p=4m, not m.

The two face inequalities enclose all support in

    conv{(0,0),(m,0),(4m,12m),(0,4m)}

for P, and the corresponding n-scaled polygon for Q. The three nonzero corners occur with nonzero coefficients. If the constants already are nonzero, these are the literal full Newton polygons. Otherwise choose target constants c_P,c_Q such that P+c_P and Q+c_Q have nonzero constants. Then exactly

    Dir(P+c_P)=Dir(Q+c_Q)={(4,-1),(-2,1),(-1,0),(0,-1)}.

Their highest-x coefficients are unchanged. Their axis degrees are m and n, and m<=p-2, n<=q-2 because m,n>1. Thus the axis bounds requested in the question are recovered **after** the triple-root theorem, without circular use.

These target translations, the optional explicit source scalings in (A), and the identity y-translation in the depressed chart are all multiplicity preserving. The full Corollary 7.13 shape is therefore transported at the requested scope.

## Exact hostile controls and what they falsify

All controls use p=8,q=12 only for manageable polynomial expansion. They are not Keller counterexamples and not searches for such counterexamples.

1. **Weak strip does not imply the strict successor inequality.** C1 has all displayed weak support data, depression, and both axis bounds, but the extra point (p-2,3p-2) lies on j-i=2p. Its successor is (-1,1). The full endpoint hypothesis is the premise that kills this control.

2. **Squarefree C^p plus all support bounds does not supply the Keller hypothesis.** For C=y^3-y, R=xC-y, P=R^8+1, Q=R^12+x+1, the exact polygons are

       H(P)=conv{(0,0),(8,8),(8,24),(0,8)},
       H(Q)=conv{(0,0),(1,0),(12,12),(12,36),(0,12)}.

   They have strict source endpoints, successor (-2,1), monic depressed top forms, and degree gcd 16. Their right endpoints have st=(p,p), en=(p,3p). Translation to any of the three roots leaves st on the diagonal. The missing premise is explicitly

       J(P,Q)=-8R^7(3xy^2-x-1),

   which is nonconstant. Hence this control cannot challenge Proposition 5.20. It shows why a support-only proof would fail.

3. **Double and triple controls distinguish standardness from root simplicity.** For C=(y-1)^2(y+2), translating by 1 gives highest-x coefficient y^(2p)(y+3)^p and st=(p,2p), which is standard. Its unshifted axis degree is p, exhibiting the scope error in imposing the triple-model axis bound. For C=y^3 the right face is a single vertex; even then arbitrary non-Keller lower rows need not have GGV's lower-right edge.

4. **The full GGV polygon is not a proof of JC2.** C4 satisfies both GGV face identities and all four directions, but J(P,Q)=-2H H_y is nonconstant. The explicit face eigenform F in Prediction F satisfies its stated identity, which also does not create a Keller mate.

The exact sets of all directions of these controls, their translations, all endpoint data, the thirteen leading-data translations, the affine identities and the two Jacobian identities are computed independently in `check_candidate.py`. The checker's expected polygons are specified from the preceding geometric arguments; it does not test whether repository text matches a patch.

## Audit verdict and first remaining unsupported inference

VERDICT: **REPAIR / PASS at the bounded bridge scope**, using QUOTED/CHECKED GGV premises and the PROVED HERE applicability and transport arguments. This is a single-researcher proof and self-audit; no independent review or repository promotion is claimed.

FIRST BAD BRIDGE IN THE ORIGINAL FORMULATION: identifying A_p with C^p for the thirteen actual strata. Correcting it to C=(A_p^(1/p))_+ preserves the intended question and makes the separate root partitions explicit. The normalization gap itself is closed by the direct Proposition 5.20–Theorem 7.11 argument, and alternatively by the tracked affine normalization.

PREDICTION S: false for the full established literal chart; true only as a warning about the weaker strip data without their unique endpoint. PREDICTION T: false; the triple-root conclusion is provable at the specified scope.

FIRST UNSUPPORTED INFERENCE **AFTER** THE PROVED RESULT: that the surviving actual triple-root model, including all its lower coefficients, active-gcd sectors and possible boundary cusps, cannot satisfy the full Keller identity. Nothing here produces that contradiction, a smaller polynomial Keller pair, or any of the four inverse identities. Thus B!=16 and unrestricted JC2 remain OPEN. No broader gcd-16 coverage theorem is claimed for arbitrary unnormalized pairs beyond the stipulated literal-chart input.

REOPENING CONDITION FOR THE TERMINAL LANE: a theorem excluding or genuinely reducing the full surviving triple-root model with its actual source/global coefficients. More endpoint computation alone is not that theorem.

## Checker execution

Python 3 / SymPy 1.14.0: `python3 -B check_candidate.py` completed with exit status zero and **338 exact assertions passed**. The complete log is `check.log`. The proof is the universal argument above; this finite replay is only verification of the formulas and hostile controls. No repository file was edited and no state-changing git command or other model was used.


## Final proof audit: polynomiality and simultaneous upper-face check

The universal lower-right proof does not need any claim that a Laurent coordinate change is a plane automorphism. Its only actual source substitution is y->y+tau, with polynomial inverse y->y-tau. The auxiliary z=x^(1/4)y is used solely for an unramified local multiplicity calculation at lambda!=0. In the upper-face proof, the Laurent root supplied by Corollary 7.2 descends to a plane polynomial by its nonnegative x-adic valuation, as stated explicitly above. The second component's face follows by the displayed polynomial differential equation, not by silently equating successors.

NEW NAMED PREDICTION G, before the supplementary check: for arbitrary polynomials f,g in T=xy^2 and positive integers p,q,

    [y^p f(T), y^q g(T)]
       =y^(p+q+1) [q f'(T)g(T)-p f(T)g'(T)].

For f=(T-L)^p and g=(T-L)^q the bracket is zero; replacing g by (T-L')^q with L'!=L gives a nonzero bracket. This check targets the simultaneous upper-face inference only.

Supplementary check G completed successfully: the final total is **338 exact assertions**, exit status zero. The repository remains clean on `chris`; only the designated scratch directory contains lane outputs.
