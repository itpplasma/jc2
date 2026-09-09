# A Stafford-style enlargement: the universal diagonal defect

9 September 2026. Author derivations and exact controls; no independent mathematical review, kernel replay, or historical-novelty claim. ORIGINAL UNRESTRICTED JC2 REMAINS OPEN.

Intake: jc2@7ad974f3b72be59d80886ff1d98c3ae3c06261ae. The checked Stafford38-formal guide (main observed at 213ae2073030c8a897087152a616b8f8c1292df2) uses the fixed quotient A/(dA+x^N dA), Euler surjectivity, filtered support avoidance, and a GENERAL coisotropic-set theorem. This packet tests the analogous change of proof object for JC2; it does not claim that Stafford's theorem already applies.

## 1. Enlarge the coefficient base, not the number of active variables

For a fixed d>=2 let S_d=Q[c_(i,alpha): i=1,2, 2<=|alpha|<=d], and put

    F_i(X)=X_i+sum c_(i,alpha) X^alpha.

Let J_d be the ideal of ALL coefficients of det DF-1 and R_d=S_d/J_d. No reduction of R_d is taken. Its universal pair specializes to every normalized degree-at-most-d plane Keller map over every commutative Q-algebra, including nonreduced bases. An arbitrary constant-Jacobian pair is normalized by subtracting F(0) and multiplying by DF(0)^(-1); this is an affine TARGET normalization and preserves the input degree.

The proposed relative theorem is that this universal map is a polynomial automorphism over R_d, allowing its inverse degree to exceed d. Below we prove that this stronger-looking statement is EQUIVALENT to the original degree-bounded complex-point statement. We do not prove either assertion for general d.

## 2. One canonical finitely presented algebra

First work over any commutative ring A with F in A[X]^n and det DF=delta in A^*. Introduce another n-tuple Z. Choose the telescoping divided-difference matrix M with

    F(X)-F(Z)=M(X,Z)(X-Z),       M(X,X)=DF(X).

Explicitly, M_ij is the difference between F_i(Z_1,...,Z_(j-1),X_j,...,X_n) and F_i(Z_1,...,Z_j,X_(j+1),...,X_n), divided polynomially by X_j-Z_j. Write b=det M and

    B_F=A[X,Z]/(F(X)-F(Z)),       e=b/delta in B_F.

**Lemma D.** The element e is the canonical diagonal idempotent, and

    B_F = e B_F x (1-e) B_F,
    e B_F is isomorphic to A[X],
    K_F := (1-e)B_F is isomorphic to A[X,Z]/(F(X)-F(Z),b).

Here the product means a product of rings with identities e and 1-e. K_F is a FINITELY PRESENTED ALGEBRA, not an asserted finite A-module or finite-dimensional algebra.

Proof. Put h=X-Z and D=F(X)-F(Z). The adjugate identity gives b h=adj(M)D. Since b(X,X)=delta, there is a polynomial row q with b-delta=q h. Consequently

    b(b-delta)=q adj(M)D.

Thus e^2=e in B_F and e h=0. Evaluation on Z=X sends e to one. Multiplication by e identifies eB_F with A[X], since every polynomial times e equals its diagonal evaluation times e. The kernel of diagonal evaluation is (h), and

    (h)=(1-e)B_F:

one inclusion follows from eh=0; the other from 1-e=-delta^(-1) qh. This proves the splitting. It also proves that e is independent of the chosen divided-difference presentation: it is the unique idempotent acting as identity on the diagonal and annihilating (h). All identities commute with arbitrary base change. QED.

The construction does not choose a target fiber or remove any collision component. Over an algebraically closed field, a point of Spec K_F is exactly an ordered pair of distinct source points with the same F-image. At a diagonal point b=delta, whereas at a distinct pair M has a nonzero kernel and b=0.

A deformation or a change of presentation cannot be credited with progress merely because it changes a matrix representing this canonical factor.

## 3. A single unit-ideal certificate, with no prescribed inverse cutoff

For the universal normalized plane pair define

    K_d = S_d[X,Z]/(J_d, F_1(X)-F_1(Z), F_2(X)-F_2(Z), b).

**Theorem U (reformulation, not closure).** For each d, the following are equivalent:

1. Every complex plane Keller map of degree at most d is a polynomial automorphism.
2. K_d=0.
3. There is an exact identity in the RAW polynomial ring S_d[X,Z]

       1 = A_1(F_1(X)-F_1(Z)) + A_2(F_2(X)-F_2(Z))
           + A_3 b + sum_beta C_beta j_beta,

   where the j_beta are the original Jacobian-coefficient generators.
4. The universal F over the full, possibly nonreduced ring R_d has a polynomial two-sided inverse of some finite degree D_d.
5. Every normalized degree-at-most-d Keller pair over every commutative Q-algebra has a polynomial two-sided inverse, with degree bounded by D_d.

Proof of 1<=>2<=>3. If 1 holds, a complex point of Spec K_d would specialize to an automorphism with an off-diagonal collision, impossible by Lemma D. The weak Nullstellensatz gives K_d tensor_Q C=0; faithful flatness of Q->C gives K_d=0. This is exactly the unit-ideal identity in 3. Conversely, 3 specializes to exclude every off-diagonal collision. The standard characteristic-zero theorem that an injective polynomial self-map of affine space is an automorphism supplies 1. McKean [MK, Corollary 1.5 and its cited BCW input] records the corresponding Bezoutian/injectivity interface. No inverse is deduced from finitely many tested fibers.

Proof of 1=>4. Over a field a plane polynomial automorphism and its inverse have the same total degree. One elementary justification is to pull back a general target line: its inverse parametrization has degree deg(F^-1), while its defining equation is a general linear combination of F_1,F_2 and has degree deg F. The polynomial parametrization extends to P1 without base points and is birational onto this curve, so these degrees agree.

Construct over R_d the normalized inverse jet G_[d] through source degree d by homogeneous recursion; no coefficient division is needed because DF(0)=I. Let E=F(G_[d])-Y and let N be the ideal generated by its finitely many coefficients. Statement 1 and the preceding FIELD degree bound imply that every coefficient of E vanishes at every complex point of Spec R_d. Therefore it is nilpotent. A finitely generated ideal of nilpotents in a commutative ring is nilpotent, so N^m=0 for some finite m. Lemma N below corrects G_[d] to an actual polynomial two-sided inverse over R_d, of degree at most d(d^2)^(m-1). This proves 4. The missing universal theorem has not been assumed through the inverse recursion: statement 1 is the explicit premise which gives nilpotence.

Now 4=>5 is specialization of that single inverse, and 5=>1 is immediate. QED.

Unlike the old degree-d residual's direct membership, statement 3 can hold on the ENTIRE nonreduced coefficient scheme. It has not prescribed an inverse-degree bound valid over fields but false over nilpotent rings. Theorem U does not construct A_i,C_beta for arbitrary d; that remains a terminal task.

## 4. Exact nilpotent repair

**Lemma N.** Let A be any commutative ring, F=X+O(X^2), and G=Y+O(Y^2) a polynomial map. Put H=F composed with G=Y+E. If the coefficient ideal N of E satisfies N^m=0, then F has a polynomial inverse. If deg F,deg G<=d, an inverse has degree at most d(d^2)^(m-1).

Proof. On A[Y] let U(p)=p composed with H and L=U-id. For each r,

    L(N^r A[Y]) is contained in N^(r+1) A[Y].

This is the polynomial identity p(Y+E)-p(Y), applied coefficientwise. Hence L^m=0 and U^(-1)=sum_(r=0)^(m-1) (-L)^r. This inverse linear map is a ring homomorphism: apply the injective ring map U to the two sides of the desired multiplicativity identity. Its values on the variables define a polynomial map V inverse to H in both orders. Thus G composed with V is a polynomial RIGHT inverse to F. Since F has a unique two-sided formal inverse at zero, this same polynomial is also its LEFT inverse. The degrees of (U-id)^r(Y_i) are at most (deg H)^r, giving the stated bound. No field, Noetherianity, or uniform nilpotence exponent is assumed. QED.

Also, the property K_F=0 is unchanged on replacing A by A/I for ANY nil ideal I. Indeed K_F/IK_F=K_(F mod I) by base change. If this quotient is zero, 1 belongs to IK_F; it is then nilpotent, as a finite combination of commuting nilpotents. Thus K_F is zero. The converse is immediate.

Calibration against the repository's existing exponent obstruction: over Q[eps]/(eps^2),

    F=(x+y^2+2 eps x^2 y, y+eps x^2),
    G=(r-s^2, s-eps(r-s^2)^2).

F has degree three and det DF=1, while its inverse has degree four. Its degree-three inverse jet has residual (2 eps s^5,eps s^4), not zero. Lemma N repairs it exactly. Its Bezoutian is

    b=1+eps(x+u)(y-v).

Using the divided differences C of the ACTUAL inverse, C(F(X)-F(Z))=X-Z. The row q=(0,eps(x+u)) may be used in b-1=q(X-Z) (other valid rows give the same quotient). Therefore

    1=b-q C(F(X)-F(Z))

in this nilpotent ring. This is an exact unit certificate on a specialization where the prescribed inverse cutoff fails. The family is reused from the existing exponent-obstruction packet, not claimed as a new counterexample or construction.

## 5. The off-diagonal factor is exactly the invisible coefficient-adic part

Give c_(i,alpha) weight |alpha|-1. The Jacobian-coefficient relations are homogeneous of that positive weight, so R_d is a nonnegatively graded Q-algebra with degree-zero part Q. Let m be its positive coefficient ideal. Then

    intersection_(N>=1) m^N R_d[X] = 0.

**Theorem K.** In the universal collision algebra B_d,

    intersection_(N>=1) m^N B_d = (1-e)B_d.

Proof. At zero nonlinear coefficients F=X and M=I, so e=1 modulo mB_d. Write k=1-e. Then k is an idempotent in mB_d, and kB_d=m(kB_d), since k times any element is reproduced by multiplying a presentation of k in mB_d. Hence kB_d belongs to m^N B_d for every N. On the complementary factor eB_d=R_d[X], the displayed graded separation proves that the intersection is zero. The product splitting proves the equality. QED.

Thus coefficient-adic separatedness of this PARTICULAR universal collision algebra would prove JC2. Finite presentation of B_d is NOT that separatedness theorem. The next file gives an exact geometric reason that formal completion and naive Nakayama arguments cannot supply it, even for genuine constant-Jacobian families.

## 6. Provenance and exact unresolved statement

[MK] Stephen McKean, Bezoutians and injectivity of polynomial maps, arXiv:2005.09797v3 (18 November 2022), Definition 1.1, Proposition 2.3, Corollary 1.5. Primary HTML was read: https://arxiv.org/html/2005.09797v3 . The determinant construction and its relation to injectivity are established prior art. This note gives its own diagonal-factor derivation and the coefficient-ring adapters, not a priority claim.

[ST] itpplasma/stafford38-formal, docs/proof-guide.md and README.md, main observed at 213ae2073030c8a897087152a616b8f8c1292df2. The guide was read; neither its Lean kernel nor its historical research trajectory was independently replayed. The finite-test induction in later Stafford projects is not substituted for the actual finished Stafford38 architecture.

[EX] jc2@7ad974f3b72be59d80886ff1d98c3ae3c06261ae, research/inverse-certificate-exponent-obstruction-20260909.md; research/strategy-screen-20260909/FOLLOW_THROUGH.md. Their current S8/S9 work remains authoritative.

The universal unit identity in Section 3 and the equivalent separatedness in Section 5 are OPEN for arbitrary plane degree. We have not removed a terminal JC2 branch by proving their equivalence. No current finite normalization, infinity divisor, or polynomial inverse obligation is discarded. The point of the enlargement is a coherent candidate proof object closed under base change, not a claim that generalization itself proves vanishing.
