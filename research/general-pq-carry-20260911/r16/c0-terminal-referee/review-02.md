# R16-C0 independent hostile mathematical review, checkpoint 2

2026-09-16. Reviewer: GPT-6 Astra Pro, separate controller run from the producer runs. These are worker review labels, not an integration or formal promotion on main. Each result below has exactly one label. All terminal applications remain subject to the separate open input nodes in live-proof-dag.yaml.

## Source pins

U2 = 041f533d5d13027f2395a35e04ce250125de9e8d, directory research/general-pq-carry-20260911/r15/u2-arbitrary-degree-fibre/continuation/.
U3 = 37655a543d261b321dd391a0781c17f41e774f79, directory research/general-pq-carry-20260911/r16/u3-universal-descent/. Notes 01-03 were read at its unchanged parent 8e872d24a6ae9cf24128dec473e0ce15901d3a6c; note 04 at U3.
P1 = b91484183ef88ad999f395a528b1a02dda18b2c6, directory research/general-pq-carry-20260911/r15/p1-residue-principalpart/.
P2 = 2fd3e4eb3de015eceb3ce58624512eb6134c6e3a, directory research/general-pq-carry-20260911/r15/p2-resolved-boundary/.
PN = 7574fda5ad0636b89e988bd2ee53bc2959aa42d2, directory research/oneshot-plucker-newton-20260916/.
BC = 22d4f70d076d5e85e0618c957a982adfb118cffd, directory research/oneshot-continuation-20260916/.
X2 = a4a52d98d2058675f488e89827dcbbd79e2d388f, research/general-pq-carry-20260911/r14/x2-plane-construction/04-native-poisson-producer.md.
Other exact worker heads are in branch-sha-table.md. A source citation here names mathematical input, not automatic endorsement of its full packet.

## R01 — Native surface decoder

Label: INDEPENDENT-PASS.

For integer n>=2 put D=1+x^n y, q=xD, w=D^n, and r=sum_{j=1}^n binom(n,j)x^{n(j-1)}y^j. Multiplying the finite binomial expansion shows x^n r=D^n-1 and q^n r=w(w-1). Differentiation gives

    J(q,w)=n q^n,
    J(q,r)=n(2w-1),
    J(w,r)=n^2 r q^(n-1).

For the quotient bracket {q,w}=q^n, {q,r}=2w-1, {w,r}=n r q^(n-1), the chain rule therefore gives J(F(phi),G(phi))=n{F,G}(phi). No quotient denominator enters the native polynomials. For even n, D(1,0)=1 and D(-1,-2)=-1, so both points map to (q,w,r)=(1,1,0). Consequently any actual F,G in this quotient with {F,G}=1 gives native P=F(phi)/n,Q=G(phi), J=1 and the specified collision.

The field computation C(x,y)=C(q,D), C(q,w)=C(q,D^n) shows that this decoder has degree n. This proves a sufficient construction, not coverage of arbitrary hypothetical counterexamples. No F,G is produced by this review. Source: X2 sections 1-3. Exact native differentiation and even-n collisions were independently executed.

## R02 — Constant quadratic separator obstruction

Label: INDEPENDENT-PASS.

Source: PN note 01 and verify_separator_short.py, Git blob 1d147e13abd66ad2ec09b6941bc95fc3f11a61ca. In B2 use z=2w-1, z^2=1+4q^2r, and V=B2/C. Let beta(f wedge g)={f,g}, K=ker beta and xi=q wedge(zr)-3z wedge(qr). The short certificate lists thirteen explicit kernel vectors and the identity

    18 xi^2 = 36 xi K -9 AB +6 CD +18 EF -6 GH +12 IJ +4 L^2 +56 M^2.

All symbols on the right other than xi are the certificate's two-vectors in ker beta. The original checker was byte-verified and replayed. Independently, the referee checked each kernel membership using the ambient three-generator bracket reduced by z^2-1-4q^2r, rather than the author's rational-chart formula. An independent six-term exterior-coordinate oracle checked all 330 coordinates in its eleven-dimensional ambient subspace. It also checked beta(xi)=1 and xi^2!=0.

Applying any linear functional annihilating xi wedge K and K wedge K to this finite identity forces it to annihilate xi^2. This proves the stated impossibility even for infinite-support functionals. It proves neither that the affine fibre beta^-1(1) contains a decomposable vector nor that it does not. A nonlinear Pluecker system is still unsolved.

## R03 — U2 componentwise extension and global dual

Label: INDEPENDENT-PASS.

Source: U2 note 01. Put T=zL, L(0)!=0, deg L>=1; use B=C[u,v,z]/(uv-T), u=x,z=xy,v=yL(xy). In B[u^-1], the finite expansion sum u^k h_k(z) is in B exactly when T^-k divides h_k for each k<0. This follows by reducing uv=T, and keeps the literal polynomial subring distinct from its localization.

For a nonzero root alpha of T, define Lambda(H)=(I(alpha)-I(0))/alpha, where I'=h_0. Weight-zero brackets are k(fg)' with the product divisible by T for k!=0. Thus Lambda kills every bracket but Lambda(1)=1. This is the n=1 surface, not B_n with n>=2.

Suppose Pbar in B restricts nonconstantly to EVERY omitted component E_alpha: u=0,z=alpha. At its generic point v is transcendental and a unit, t=z-alpha is a uniformizer even for a repeated root of T, and D(t)|E=-v p_alpha'(v)!=0. If a mate Q had pole t^-N b(v), DQ would have the noncancelled leading term -N b D(t)t^(-N-1), contrary to DQ=kappa. Original polynomiality supplies regularity at the remaining component E0. In the finite Laurent expansion, terms of equal smallest t-order have different powers of the transcendental v, so they cannot cancel. Absence of poles therefore gives all the individual divisibilities T^-k|h_k. Hence Q lies in B and Lambda contradicts its nonzero constant bracket.

This checks the repeated-root and componentwise steps; it does not assume normality or infer extension from an aggregate residue. Surface membership and nonconstant restriction to every omitted component are indispensable guards.

## R04 — U2 one-unsaturated-row theorem, all powers

Label: INDEPENDENT-PASS.

Source: U2 notes 03 and 05; external nonproper-line theorem below. For m>j>=1, S=yL(xy), consider exactly

    P=S^m+y^j M(xy)+sum_{i=1}^{m-1}S^i C_i(xy)+R(x,xy).

If the designated row is divisible, R03 applies. Otherwise set B=z^j M, choose a nonzero root alpha with ell=ord_alpha T and h=ord_alpha B<j ell, and put delta=m-j, e=m ell-h, N=m ell delta. In the exact equation F=x^m(P-p), substitute x=tau^e,z=alpha+tau^delta Z. The other negative rows have strictly positive excess (m-i)(j ell-h), and the parameter row has excess m(j ell-h). The initial polynomial is Z^h(U(alpha)^m Z^(m ell-h)+V(alpha)); every nonzero root is simple and constant in p.

The implicit recursion therefore divides only by a nonzero complex constant and gives Z in C[p][[tau]], convergent for each fixed p. This is not an arbitrary formal branch with algebraic coefficients. Direct differentiation of the original equation gives P_y=x^(1-m)F_z and

    ord_tau(dx/P_y)=m(j ell-h)+(m-j)-1>=2.

An actual polynomial Q has a Laurent expansion with a finite principal part. Since dQ=-kappa dx/P_y is regular, every negative term of Q vanishes; its constant term q0(p) belongs to C[p], since only finitely many implicit coefficients are needed. The branch escapes in the original plane because alpha!=0. For every p it yields the finite target limit (p,q0(p)). The resulting closed graph is an irreducible component of the nonproper set, not merely a parametrized subset. The checked external theorem excludes it for an everywhere-etale polynomial plane map.

This passes the entire stated family with unbounded m and mate degree. It does not cover several interacting unsaturated rows, arbitrary weights or arbitrary Keller input by an unproved source transformation. The arithmetic and literal differentiation have exact regression checks; finite ranges are not the proof.

## R05 — U2 arbitrary repeated block

Label: INDEPENDENT-PASS.

Source: U2 note 06. For P=y(yL(xy)-1)^r+D(x), r>=2, put A=(r+1)L+r zL', B=L+zL'. Native differentiation gives P_y=(yL-1)^(r-1)(yA-1). On x=zA,y=1/A, the numerator of P_x is

    C=A^(r+2)D'(zA)+(-1)^(r-1)r^r B^(r-1)L'.

If D'=0 the nonempty curve yL=1 is critical. Otherwise, writing d=deg L>=1 and n=deg D', deg C=(r+2)d+(d+1)n. A common root of C and A must be a repeated root of L; at a root of multiplicity ell>=2, its multiplicity in C is exactly r(ell-1). If L has N distinct roots, the total forbidden multiplicity is r(d-N), strictly smaller than deg C by 2d+(d+1)n+rN. An admissible root A!=0 therefore exists and gives a finite native critical point. This checks denominator zeros rather than discarding them. Constant L, arbitrary R(x,xy) in place of D, and arbitrary additional negative rows are outside the theorem.

## R06 — Literal two-ended rows and endpoint determinants

Label: INDEPENDENT-PASS.

Source: U3 note 01. In B2 write F=sum q^k H_k(w), G=sum q^l K_l(w), with the compulsory T^ceil(-k/2) negative-row divisibility. The exact full bracket coefficient is

    sum_{k+l+1=s}(k H_k K_l'-l H_k' K_l)=kappa*[s=0].

At positive extrema b,d and negative extrema -A,-C, the unique extremal rows vanish. Factorization yields the stated top and bottom common powers. If h=gcd(A,C), the order inequalities at both simple roots of T force T^ceil(h/2) to divide the common bottom factor; the assertion follows from integer valuations, not a changed grading.

In the s=0 row evaluated at j=0,1, only index pairs (1,-2),(-2,1) survive. Thus, with U2=H_-2/T,V2=K_-2/T,

    H_1(j)V2(j)-U2(j)K_1(j)=kappa/T'(j).

This retains every other row by proving that its contribution vanishes there. The equations are necessary, not sufficient. They do not imply b|d or d|b. The positivity/two-sidedness input used to discuss extrema remains the explicitly imported X1 halfspace theorem; it is not silently re-proved by these equations.

## R07 — Fixed-grading termination, conditional application

Label: CONDITIONAL.

Source: U3 note 03 and U4 working packet. Under JD for EVERY actual B2 pair and the imported halfspace theorem, d=mb permits the legal target operation G -> G-cF^m. It preserves the literal ring and bracket, reduces d, and leaves d'>0. The positive integer maxwt(F)+maxwt(G) strictly decreases. The symmetric step handles b=md. Thus the consumer itself is valid. Its JD antecedent is not supplied.

This fixed-grading proof does not need width decrease or a bound on the growing negative tail. It also cannot be reused for arbitrary changing source coordinates without a common invariant. Dividing two integer weights by their gcd is not a polynomial coordinate change; (2,3) is not universal coverage of minimal pairs. Even a proved no-pair theorem on B2 would need a new original-plane coverage theorem to imply JC2.

## R08 — Actual finite-w end order

Label: INDEPENDENT-PASS.

Sources: BC note 02 and U3 note 02. For a normalized geometric generic F=p branch q=t^-a,w=W(t,p), the exact two-form equation gives

    G_t=kappa*a*t^(a(n-1)-1)*W_p.

If F has positive maximal q-weight b and w is finite, the constant-term equation in t forces W(0,p) to be a constant root of the top coefficient. Hence ord_t(W_p)>=1; F_w W_p=1 excludes W_p=0. A rational function G has only finitely many negative Laurent powers. The displayed derivative then makes G finite and its first nonconstant order satisfies

    e=a(n-1)+ord_t(W_p)>=a(n-1)+1>=2.

This holds for such ends of a HYPOTHETICAL actual surface pair, including repeated roots and arbitrary lower rows. It does not construct a pair and does not prove universal FE. For w=t^-c V the correction -c appears and the bound is unavailable. Rational examples in the falsifier registry show why maximal-weight divisibility is not the finite-end invariant.

## R09 — Arbitrary-plane geometric generic integrality and ramification inventory

Label: INDEPENDENT-PASS.

Source: U3 note 04; primary Riemann-Hurwitz reference below. This also repairs the constant-field guard on the D1 consumer. Let K=C(P), and let L0 be its relative algebraic closure in C(x,y). The normalization A of C[P] in L0 is finite and embeds in C[x,y] by integral closedness. Restriction to a line on which P is nonconstant embeds its function field in C(t), so its smooth completion is rational. Its units are constant because they embed as units of C[x,y]. A smooth rational affine curve with only constant units has exactly one omitted point, hence A=C[R] with R an actual polynomial. Writing P=h(R), a zero of h' would produce an affine critical point if deg h>1. Thus h is linear and L0=K.

The characteristic-zero generic P-fibre is therefore geometrically integral; geometric base extension does not discard a nontrivial constant subextension of the original generic degree. Let its smooth projective completion have genus g, let Q have degree d and s>=1 poles, and let E be the finite-Q missing points. The affine source has no Q-ramification, the pole contribution is d-s, and Riemann-Hurwitz gives

    sum_{v in E}(e_v-1)=2g-2+d+s.

All geometric missing points are retained, including e_v=1. If the left side is zero, g>=0 and d,s>=1 force g=0,d=s=1. The statement is an exact inventory for every polynomial plane Keller pair, not a proof that its left side vanishes. No normalization of a singular boundary parametrization was substituted for these indices.

## R10 — Finite-end and zero-different terminal applications

Label: CONDITIONAL.

Under universal FE, R09 gives original generic degree one. Likewise zero different for the finite normalization of K[Q] in the ORIGINAL field makes every finite-Q place unramified in characteristic zero; R09 applies. A finite stable lattice must genuinely be full and finite at all these places before any stable-lattice consumer is usable. A derivation-stable localization or an infinite derivative saturation does not satisfy that premise.

Without the actual-plane geometric-integrality argument, zero finite different would not alone exclude a nontrivial constant-field extension K'/K in K'(Q)/K(Q). Such an auxiliary cover is not a Keller counterexample. R09 supplies the missing constant-field justification for the conditional consumer, not the missing zero-different producer.

## R11 — P1 native transverse identity

Label: INDEPENDENT-PASS.

Source: P1 full note 02. Put D_P=(Q_y partial_x-Q_x partial_y)/kappa and D_Q=(-P_y partial_x+P_x partial_y)/kappa. For H=integral_0^x f(t,y)dt, expand

    D_P(P_x H)+D_Q(Q_x H)=f.

Indeed P_x D_P+Q_x D_Q=partial_x and the coefficient of H is partial_x J/kappa=0. At an individual missing point, the residue of D_Q applied to any native polynomial is zero; the explicit local expression with q=q_v+s^e shows rho_v D_P=D rho_v. This preserves each residue field and does not take a trace or sum over different points.

The complete image classification and higher-moment/global principal-parts prerequisites are recorded as R12 below, not newly passed solely from this identity. Finite-P ramification in the boundary residue field and finite-Q ramification in the original generic fibre are different objects.

## R12 — Full P1 residue image, PN nodal pencil, BC primitive descent

These are three separate results, each with label AUTHOR-PROOF:

R12a: P1's full image equality and polynomial boundary parametrization. Its full note 02 was read, but imported R14 principal-parts and derivative-lattice interfaces were not all independently reconstructed in this run. The local/native identities in R11 have their own narrower pass.

R12b: PN note 04's all-tail necessary nodal-pencil theorem. The full statement and formal-coefficient proof were read; its preceding top-prefix hypotheses were not completely audited here. In particular its two nodal cubics are not curves isomorphic to A1, and they are not proved to exhaust the nonproper set. Consistent necessary data are not a polynomial pair.

R12c: BC note 08's descent of every mate for its new producer. The normalized-trace argument is sound under its stated field-constant and divisorial-saturation hypotheses: for N=[L:K], R=Tr(Q)/N, D(Q-R)=0 and constants contained in K imply Q=R; then A intersect K=B implies Q in B. The producer's image/lift prerequisites were not independently audited, so the whole theorem retains author scope. Even if passed, it concerns that subalgebra, not arbitrary-source coverage.

## R13 — Guarded P2 positive-exit contraction

Label: INDEPENDENT-PASS.

Sources: P2 full notes 02,03,05. The determinant divisor is div(dx wedge dy)=-2P_inf-2Q_inf+R_phi, including contracted components. At a generic noncontracted finite-image boundary component a_E=e_E>0. Adjunction and the zero-fibre intersection equation subtract to give, when m_E=a_E,

    sum_B(a_B-m_B)=c_E+val_D(E)-2.

For c_E>=2 and valency>=1 there is a positive exit a_B-m_B>0. Since B meets the zero fibre, m_B>=0, so a_B>0. If the reduced d contains all relevant finite image curves, B cannot map to such a curve because m_B=a_B there. It cannot map onto a target infinity ruling because the other coordinate is horizontal and a_B is negative by the pole formula. Thus B is contracted to a finite or infinite point.

The contraction conclusion is independently passed with ALL those antecedents. Its converse, impossibility of the attachments, and existence/exhaustion of c_E>=2 configurations for an arbitrary nonautomorphism are not proved. P2's identity-map forced-minimal control has a different selected-image type and does not falsify a genuinely finite-image theorem. Camacho-Sad and the fibre intersection sum here are the same equality, not independent constraints.

## R14 — Original degree one to four polynomial inverse identities

Label: INDEPENDENT-PASS.

Source: P2 note 05 section 4; independently reconstructed without an appeal to an unspecified standard inverse argument. Assume the original field degree is one. Write x and y as reduced rational functions of U=P,V=Q. A nonconstant irreducible factor h of a target denominator has nonconstant pullback h(P,Q) and hence a source curve C in its zero set. A Keller morphism is etale and quasi-finite, so C cannot map to a point; it maps dominantly onto h=0. The coprime numerator is nonzero at its generic image and therefore has zero order on C, whereas the denominator has positive order. The rational pullback cannot be a native polynomial. Thus the denominators of both x and y must be constants, giving A,B in C[U,V].

One may obtain the rational representatives by eliminating x,y over C(U,V) from P-U,Q-V in the degree-one field extension and then reduce their fractions. The preceding argument proves their denominators are constant, rather than assuming that elimination is polynomial.

By construction A(P,Q)=x and B(P,Q)=y. The substitution C[U,V] -> C[x,y] is injective because J!=0 makes P,Q algebraically independent. Substitution in P(A,B)-U gives zero using the first two identities, so P(A,B)=U. The same argument separately gives Q(A,B)=V. These are all four required identities. Original degree one is still unproduced for arbitrary input.

The reviewer executed each identity separately on P=x+y^d,Q=y+P^m, A=U-(V-U^m)^d,B=V-U^m. Those examples calibrate the consumer; they do not prove its missing degree-one premise.

## R15 — Exact local inverse-different obstruction to a proposed obstruction

Label: NEGATIVE-CONTROL.

Source: D1 working packet at 316c89a1b10182bfd4990374e4d6d57e46030a6c; independently reconstructed calculation. At q-a=t^e in characteristic zero, O=k[[t]] has inverse different O^vee=(e t^(e-1))^-1 O. Thus

    O^vee dq = O dt.

These differentials are regular and locally exact. In a trace-dual basis t^-j/e, 0<=j<e, multiplying by dq gives t^(e-1-j)dt. Pole coefficients in the inverse different therefore do NOT automatically create a nonzero differential principal part or residue. This defeats that particular attempted bridge into P1; it does not defeat the stable-lattice route itself or prove a polynomial counterexample.

## R16 — Pre-parameter Newton obstruction on B_n

Label: INDEPENDENT-PASS.

Source: PN note 02. In u=1/q let A=u^b F. For a polynomial blowup H=tau^-N[A(tau^e,alpha+tau^delta Z)-p tau^(be)] with N<be and a nonzero simple p-independent root, the exact bracket gives dG=kappa u^(b+n-2)du/A_w and order e(b+n-1)-N+delta-1>0. The same constant-unit implicit recursion as R04 gives a polynomial limit g0(p).

The explicit decoder s=1+xy^n,q=ys,w=1-s^n,r=sum binom(n,j)x^j y^(n(j-1)) has the same native bracket factor n. Along the constructed branch q tends to infinity while w remains finite; choose s^n=1-w after finite reparametrization, so y=q/s escapes. The alpha=1 case remains valid because the selected nonzero root ensures w is not identically 1 on the punctured germ. This constructs an actual polynomial-plane nonproper graph and the external theorem contradicts the Keller determinant. No assertion that every face has such a simple pre-parameter root is made.

## External facts checked in primary sources

Nguyen Van Chau, Plane Jacobian conjecture for simple polynomials, arXiv:0711.3894v1, Theorem 4, printed page 3. The primary PDF https://arxiv.org/pdf/0711.3894 was opened and page index 2 visually checked: an affine-line component of a polynomial plane map's nonproper set forces a critical point. The preceding page supplies the empty-or-curve nonproper-set setup. R04/R16 construct closed graphs isomorphic to A1 in the actual native map's nonproper set, satisfying that precise hypothesis; no simple-polynomial assumption is imported into this theorem.

Stacks Project, Section 53.12, tag 0C1B, https://stacks.math.columbia.edu/tag/0C1B: characteristic-zero Riemann-Hurwitz and different/ramification terms. R09 uses geometric points, so residue-degree factors are one. No wild-ramification shortcut or boundary-parametrization multiplicity is used.

## Executed evidence and limits

Local command: python verify_referee.py. Final successful run: 2,761 assertions, Python 3.13.5, SymPy 1.14.0. Original short separator replay also exited zero. Referee checker SHA256: 299243e80afebfc461b77a5fc4443d39df6f1f821c934aa226890ea190bf9279. Short certificate SHA256: fd3ad8c629d37c77d8a9fb7ae1a5b0b2eba547ea3b0056613fd1a53570e2e840. Exact files and JSON are to follow in the evidence checkpoint.

The independent proofs above establish their stated scopes; finite tests do not establish universal quantifiers. No full repository gate, Lean build, unrestricted polynomial inverse or actual counterexample was obtained. No read-but-unaudited theorem is promoted. The live DAG keeps every terminal producer open.

OPEN
