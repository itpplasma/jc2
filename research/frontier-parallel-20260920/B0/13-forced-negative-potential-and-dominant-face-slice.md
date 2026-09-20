# B0 — Forced negative potential and a dominant-face rational slice

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **NOVELTY-UNRESOLVED**. All arguments used below are supplied in this file. No CAS, gate, Lean, or independent-review execution is claimed. B0 remains open.

Continuation source: actual main `ca84cd0aa0225c1e4ce393f0b46733ab253516e3`. The changed AGENTS, workflow, PLAN B0 slice, and the arriving detailed potential-membership review were read. Pre-write main was refreshed to `b7fa714bcdd382c4bdcf29d478c34945f61e54f5`; its comparison changes no B0 mathematical input. The B0 directory was listed before creating this new path. Writes remain in the assigned B0 directory.

## 0. Contract and source fidelity

CLAIM: the canonical potential of every centered literal RNS Keller pair has a genuinely negative angular monomial. Moreover, every strictly dominant negative-weight Hamiltonian face of the potential has a rational Hamiltonian time; when its weight `rho` is nonzero, the time's poles lie on that face's zero fiber. A finite target-degree bound constructs the latter witness.

SOURCE: the original polynomial plane, not a toric completion. Let

    P=H^r+U, Q=beta H^s+V, H=x^u y^v,
    u,v>0, u!=v, 1<r<s, gcd(r,s)=1, beta!=0, J(P,Q)=1,

with the literal closed RNS rectangles minus their northeast corners. First replace P,Q by P-P(0,0), Q-Q(0,0). This is an explicit invertible target translation, preserves the rectangles and leading forms, and is the only coordinate operation in the proof. All subsequent P,Q,S,X refer to this SAME centered pair.

INPUTS: the canonical one-form/Euler identities are rederived below and are also the reviewed core of note 07. The source reduction is consumed only when this necessary theorem is applied to a degree-sum-minimal hypothetical counterexample. We do NOT use the unreviewed full rectangle theorem for S in note 01, the primitive-field theorem, a one-seed membership premise, or a classical plane-kernel classification.

CONSUMER: reject a potential with no negative angular support; then reject any remaining dominant negative face that has no rational Hamiltonian time. Packet 14 supplies an explicit all-parameter test for the latter condition. This is a native potential restriction, not a claim that the full spectral annihilator vanishes.

FIRST OPEN IMPLICATION: exclude the remaining negative faces and their complete polynomial continuation, or prove the canonical potential has finite X-orbit. Negative faces with a rational time are not yet excluded.

## 1. Canonical identities and a central top term without note 01

Put C=r+s and define the polynomial S, up to a constant, by

    dS=rP dQ-sQ dP-C x dy.

This exists because the displayed polynomial one-form is closed. Define

    X=(rP Q_y-sQ P_y) partial_x-(rP Q_x-sQ P_x) partial_y
     =C x partial_x-J(S,-).

Direct differentiation gives

    X(P)=rP, X(Q)=sQ.                                     (1)

Since P(0,0)=Q(0,0)=0, S has no linear terms and X vanishes at the original source origin.

Let d=gcd(u,v), p=u/d, q=v/d, M=x^p y^q. Thus H=M^d, p,q are positive coprime and unequal.

**Lemma 16.1.** The ordinary degree e of S exceeds two. Its highest ordinary homogeneous part is gamma M^ell for some gamma!=0 and integer ell>=1.

Proof. If e<=2, X is a linear vector field. The invertible linear parts L1=P_1,L2=Q_1 form source coordinates and satisfy X(L1)=rL1, X(L2)=sL2. In these linear coordinates, a polynomial eigenfunction of eigenvalue r is a scalar multiple of L1. An eigenfunction of eigenvalue s is a scalar multiple of L2, because r does not divide s. This follows termwise from ri+sj=r or s with i,j>=0. Equation (1) would make P,Q linear, contradicting their RNS degrees.

Hence e>2. In the highest ordinary degree of X(P)=rP, the only possible term has degree e+deg P-2 and is -J(S_e,H^r); it must vanish. The monomial formula shows ker J(H^r,-)=C[M], NOT necessarily C[H]. Homogeneity therefore makes S_e a single nonconstant power gamma M^ell. QED.

This lemma uses the exact RNS leading form and the finite source linear frame. It requires none of note 01's statements about every positive weight or the potential's complete rectangle.

## 2. An all-order escape formula

Define the rational angular degree of a source monomial by

    n(x^i y^j)=(p j-q i)/(p-q).

It has n(M)=0, n(xy)=1, and J shifts n by -1. The level-zero part of any polynomial belongs to C[M]. No integrality is assumed for the other levels.

**Theorem 16 (one-sided potential obstruction).** Suppose a polynomial potential S has only angular levels >=0 and its level-zero component is Phi(M) with Phi'!=0. Set X=C x partial_x-J(S,-), with arbitrary constant C. For a nonzero polynomial f whose least angular degree is nu<0, write f_nu for that complete lowest component. Then, for every integer k>=0,

    min_n(X^k f)=nu-k,
    (X^k f)_(nu-k)
      =[-(p-q)]^k nu(nu-1)...(nu-k+1)
        [M Phi'(M)/(xy)]^k f_nu.                          (2)

In particular f has no nonzero constant-coefficient polynomial annihilator under X. Every polynomial with finite X-orbit has all its angular levels >=0.

Proof. The term C x partial_x has angular shift zero. Each Hamiltonian term from a positive angular component of S has shift strictly greater than -1. The uniquely smallest possible shift is therefore -J(Phi(M),-), of shift -1. On a homogeneous f_nu,

    J(M,f_nu)=(p-q)nu M f_nu/(xy).

The polynomial M/(xy)=x^(p-1)y^(q-1) has nonnegative exponents. Multiplication by Phi'(M) is nonzero and has angular level zero. Thus the displayed lowest component is nonzero for nu<0. At the next iterate its level is nu-1. Induction gives (2). Every factor nu-j is nonzero; ties within f_nu and within Phi are retained as full polynomial products in a domain. Distinct iterates have strictly different least angular degrees, so no nontrivial constant linear combination of them vanishes. QED.

**Corollary 16.2 (actual RNS support restriction).** The centered canonical RNS potential must contain a monomial of negative angular degree:

    min{(p j-q i)/(p-q): [x^i y^j]S!=0}<0.                 (3)

Proof. Lemma 16.1 makes the level-zero component Phi(M) nonconstant. If (3) failed, Theorem 16 would put both P and Q, which are X-eigenfunctions by (1), in the nonnegative angular cone. Exactly one of x and y has negative angular degree. Its linear coefficient would then vanish in BOTH P and Q, contradicting J(P,Q)(0,0)=1. QED.

For p<q, the forbidden missing variable is y; for p>q it is x. This retains both axis orientations. Nonprimitive H uses the primitive M. No hypothesis says that all later seeds lie in one saturated algebra: arbitrary many positive-angular components of S are allowed in Theorem 16. Negative components are precisely the boundary where its unique-lowest-shift proof stops.

## 3. A finite witness for every strictly dominant Hamiltonian face

Here is a changed mechanism for the forced negative face. Instead of assuming it remains in a one-seed algebra, we extract a rational time for its actual Hamiltonian.

Use any rational source weight w=(w_x,w_y), let sigma=w_x+w_y, and use MINIMUM weights throughout this section. Suppose the lowest part h=in_min,w(S) is nonconstant, of weight rho, and

    rho<sigma.

Then delta=-J(h,-) is the strictly lowest-weight part of X, with shift

    epsilon=rho-sigma<0.                                  (4)

The higher parts of S have strictly larger shifts; C x partial_x has shift zero.

Let D=max(deg P,deg Q)>=2, N=2D-2, and

    E_N={F(P,Q): F in C[Z,T], deg F<=N},
    Lambda_N={ri+sj: i,j>=0, i+j<=N}, L_N=|Lambda_N|.

Every f in E_N is annihilated by the exact polynomial

    chi_N(X)=product_(lambda in Lambda_N)(X-lambda).         (5)

This is because the evaluated target monomials are actual eigenfunctions, not because the orbit of an arbitrary source polynomial was assumed finite.

**Theorem 17 (dominant-face slice).** There is f in E_N with f_*=in_min,w(f) such that delta f_*!=0 but delta^j f_*=0 for some 2<=j<=L_N. Consequently there are actual polynomials g,k with

    delta g=k!=0, delta k=0,
    J(h,-g/k)=1.                                          (6)

If rho!=0, the rational time -g/k belongs to C[x,y,1/h]: all its finite poles lie on h=0.

### Step 1: each leading orbit is nilpotent, with an exact bound

If delta^j f_* is nonzero through j=L_N, repeated comparison of lowest weights gives

    in_min,w(X^j f)=delta^j f_*,
    min_w(X^j f)=min_w(f)+j epsilon.

In (5), the top iterate would have a strictly smaller weight than every lower iterate. It could not cancel, contradicting (5). Hence delta^j f_*=0 for some j<=L_N. This conclusion is on the leading Hamiltonian orbit, not local nilpotence of X on the whole source ring.

### Step 2: construct a noncentral leading vector by a dimension argument

We use an elementary kernel bound that avoids an imported plane-centralizer theorem.

For any nonzero polynomial derivation delta on C[x,y], choose an affine line l=0 with delta(l) not divisible by l. Such a line exists: choose a point where delta is nonzero and a linear form whose directional derivative there is nonzero. Restriction to this line is injective on ker(delta). Indeed, if a nonzero invariant polynomial were l^m a with m>0 and l not dividing a, then

    delta(l^m a)=l^(m-1)(m delta(l)a+l delta(a))

would be nonzero modulo l after division by l^(m-1), a contradiction. Therefore

    dim(ker(delta) intersect C[x,y]_(<=E)) <= E+1.           (7)

Evaluation is injective for a Keller pair, so dim E_N=(N+1)(N+2)/2. Every element has ordinary source degree <=ND. An adapted basis for the finite weight filtration of E_N gives exactly that many linearly independent initial polynomials, each still of degree <=ND. If every one lay in ker(delta), (7) would imply

    (N+1)(N+2)/2 <= ND+1.

For N=2D-2 the left side exceeds the right by D-1>0. Thus some f_* is not in ker(delta). This proves the existence required in Step 1. No generic rank or fixed-parameter computation is used.

### Step 3: extract and localize the rational time

Take j minimal with delta^j f_*=0 and put

    g=delta^(j-2)f_*, k=delta^(j-1)f_*.

Then k!=0, delta g=k, and delta k=0. The quotient rule proves (6), including its sign because delta=-J(h,-).

If rho=w(h)!=0, both h and k are w-homogeneous. Write tau=w(k). Euler's identity combined with J(h,k)=0 gives the polynomial differential identity

    rho h dk=tau k dh.                                    (8)

For each irreducible factor, compare logarithmic valuations in (8). Every irreducible factor of k must divide h. If tau=0, (8) makes k constant in characteristic zero. In all cases a sufficiently large power of h is divisible by k, up to a nonzero scalar. Therefore -g/k belongs to C[x,y,1/h]. No division by a raw source seed was used to assign target provenance; this quotient is only a RATIONAL TIME FOR THE FACE. QED.

### Finite witness degree bounds

Let e_h=deg h. Each nonzero application of delta raises ordinary degree by at most e_h-2. Thus the constructed g,k have degrees at most

    ND+(L_N-1) max(e_h-2,0).

This is a finite bound for the explicitly specified face certificate. It is not a fixed-depth native truncation, and it does not make g/k a polynomial mate for the original pair.

## 4. Application to the forced negative angular face

Use w=n from section 2. Its sum is 1. By (3), rho=min_n(S)<0, so rho<sigma=1 and rho!=0. Theorem 17 applies directly and supplies

    R in C[x,y,1/h], J(h,R)=1,
    h=in_min,n(S).                                        (9)

This is the exact source adapter for a new face test: any impossibility theorem for the rational Hamiltonian time of h now excludes that potential face on an actual RNS source. One must still check that h is the literal minimum face of the same S; a freely chosen local center is insufficient.

The negative face is not asserted to be primitive, squarefree, a coordinate, or a target polynomial. All its root collisions and multiplicities remain. Packet 14 will state the explicit resonance-preserving test for an arbitrary negative homogeneous face.

## 5. Controls and finite Luna obligations

1. Check all signs in X=C x partial_x-J(S,-), the degree shift -1 in n, and formula (2), including p>q and nonprimitive H.
2. Audit the affine-linear case e<=2 and the use of coprime 1<r<s in Lemma 16.1. The proof does not use global surjectivity.
3. Check the complete minimum-weight induction in Step 1, including the possibility that delta kills an initial vector early. A claimed nilpotence on every source polynomial would be false; only actual finite target-orbit elements are used.
4. Check the noncharacteristic-line restriction proof and the adapted-basis injection for a signed weight. The space E_N has bounded ordinary degree and finite support even though the signed grading of the whole ring is unbounded in both directions.
5. Check N=2D-2 and L_N, then check delta(g/k)=1 and the support-of-denominator argument (8). Do not replace rational time with a polynomial coordinate.
6. Escape control: p=1,q=2, S=M^2+xy, C arbitrary, f=y. Here nu=-1, Phi=M^2, M Phi'/(xy)=2xy^3. Formula (2) gives successive nonzero lowest components and rules out a finite orbit for y. This S is not asserted to possess a Keller eigenpair.
7. Leading-nilpotence control: h=x^2y, delta=-J(h,-)=x^2 partial_x-2xy partial_y. Then delta(xy)=-h and delta h=0, although delta is NOT locally nilpotent on all of C[x,y]. The rational slice -(xy)/h=-1/x satisfies delta(-1/x)=1. This explicitly prevents upgrading the face conclusion to global local nilpotence.
8. Aperiodic/two-seed RNS prefixes have nonconstant J and do not supply (1) or (5). Adding a genuine negative-angular term to S also removes the unique-lowest-shift hypothesis of Theorem 16; it must be analyzed by Theorem 17, not silently discarded.

No terminal red parent is removed. The formerly unrestricted potential-support search is narrowed by the mandatory negative seed (3), and that seed now has the universally constructed face certificate (9). The remaining question is the full polynomial continuation of the rational-time-compatible negative faces.
