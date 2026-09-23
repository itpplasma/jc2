# Smooth residue-one multiplicity-two cusp germs: exact index and local degree

23 September 2026. Connector contribution. **AUTHOR-PROOF; independent Luna review required.** No authoritative status is changed.

Frozen research base: `15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5`.

Target: the explicit local question in `research/coord-20260922/w11r2-row8c-source-bezout-size/proof.md`, first gap and section 5: can a smooth germ with a single smooth ramification curve, residue one over an ordinary cusp, have normal index e=18 and local degree 23? The theorem below answers NO: its local degree would have to be 27. It also gives an all-index statement for every multiplicity-two plane branch, without invoking a monodromy census or a global central fibre.

This is a local analytic theorem. Its application to an original Keller normalization is stated separately. It does not by itself close row 8c, R5, R6, R7, or JC2. No independent review is claimed.

## 1. Exact contract

Let f=(P,Q):(S,z)->(T,p) be a finite holomorphic germ between smooth complex surfaces. Suppose its ramification divisor is exactly (e-1)R, where e>=2 and R is a smooth irreducible curve germ. Equivalently, in source coordinates with R={u=0},

    Jac(P,Q)=u^(e-1) J(u,v),       J(0,0) != 0.              (1)

Suppose the image branch B=f(R) has multiplicity two and its normalization is parametrized in suitable analytic target coordinates by

    t -> (t^2,t^(2s+1)),       s>=1.                       (2)

Finally assume that R->B^nu has LOCAL DEGREE ONE at z. This is an essential hypothesis, stronger than just saying R is smooth. In the actual normalization application, global residue degree f_j=1 supplies it. It may also hold at individual points of a component of higher global residue degree.

Let

    d_z=dim_C C{u,v}/(P,Q)

be the local degree of the finite germ, and let b_z=d_z-e, since the local residue degree is one.

**Theorem C.** There is an integer l>=1 such that

    e=(s+1)l,       d_z=(2s+1)l,       b_z=s l.            (3)

In particular, for an ORDINARY cusp (s=1),

    e=2l,          d_z=3l,             b_z=l=e/2.          (4)

Thus e is even and the local degree is exactly 3e/2. The claimed germ (e,d_z,b_z)=(18,23,5) cannot exist: e=18 forces (d_z,b_z)=(27,9).

The source coordinates used in the proof put P=v^2+u^l while preserving R={u=0}. The theorem is not a classification of the full germ up to analytic equivalence; only the displayed numerical data and its initial form are claimed.

The image may be one branch at a point of a larger global branch divisor. The theorem is applied to ONE actual local finite summand whose only ramification curve is R. It does not require that other global summands have no branch through p.

## 2. Normalizing the image and splitting P without moving R

Multiplicity-two plane branches admit (2) by the following elementary argument. Choose a generic target coordinate of order two on the branch and absorb its unit by a square root into the normalization parameter t. Write the other coordinate as its even part A(t^2) plus its odd part. Birationality of the normalization implies the odd part is nonzero; otherwise both coordinates would be functions of t^2. Subtract the convergent analytic function A(P) from Q. The odd part is t^(2s+1) V(t^2), with V(0)!=0. Divide Q by the target unit V(P). These are analytic target coordinate changes. They give (2) exactly. Singularity of the branch ensures s>=1.

By local residue degree one, extend t to a source coordinate v along R and choose a transverse equation u of R. We have

    P(0,v)=v^2,           Q(0,v)=v^(2s+1).               (5)

Here and below, changing analytic coordinates only multiplies J by a unit and preserves its divisor (e-1)R.

We give the parameter-Morse splitting explicitly. Since P_vv(0,0)=2, the holomorphic implicit function theorem supplies a(u), with a(0)=0, such that P_v(u,a(u))=0. Taylor expansion around this critical section yields

    P(u,v)=h(u)+(v-a(u))^2 U(u,v),       U(0,0)=1.

A holomorphic square root of U gives the new coordinate w=(v-a(u))*sqrt(U). On u=0 the identities P(0,v)=v^2 and a(0)=0 give U(0,v)=1, so w(0,v)=v. Hence the change preserves (5), not merely its orders, and

    P=w^2+h(u).

If h were identically zero, Jac(P,Q)=-2w Q_u would be divisible by w. This contradicts (1), because w and u are independent coordinates and J is a unit. Therefore h(u)=c u^l times a unit for some finite l>=1. Taking an l-th root of that unit and rescaling u gives

    P=v^2+u^l,       R={u=0},       Q(0,v)=v^(2s+1),     (6)

where we rename w as v. All coordinate changes are local biholomorphisms. No auxiliary surface or new global Keller map has been introduced.

## 3. The weighted Hamiltonian calculation

Assign weights wt(u)=2 and wt(v)=l, so wt(P)=2l. Set

    D=Jac(P,-)=l*u^(l-1)*d/dv - 2v*d/du.

It shifts weight by l-2. This includes l=1, when the shift is -1.

### Lemma H1: polynomial kernel

    ker(D:C[u,v]->C[u,v])=C[P].                         (7)

Indeed C[u,v]=C[u,P] direct-sum v*C[u,P], using v^2=P-u^l. Write H=A(u,P)+v B(u,P). Holding P fixed, direct differentiation gives

    D A=-2v A_u,
    D(v B)=l u^(l-1)B+2(u^l-P)B_u.                    (8)

The first term is odd in v, the second even. If DH=0, A_u=0, so A belongs to C[P]. If B is nonzero of u-degree a over C[P], the second expression has highest u-degree a+l-1 and leading coefficient (l+2a) times the leading coefficient of B. The remaining -2P B_u term has smaller u-degree. Since l+2a!=0, D(vB) cannot vanish. Thus B=0. This proves (7) for every l>=1.

### Lemma H2: pure transverse monomials in the image

For e>=1, the equation

    D H=u^(e-1)                                        (9)

has a polynomial solution H if and only if l divides e. In that case, writing e=n l, its weighted-homogeneous solution of weight 2e-l has nonzero restriction

    H(0,v)=c*v^(2n-1),        c!=0.                    (10)

It suffices to take the weight-2e-l component. By (8), the odd-output part forces A=A(P), which does not affect (9). B has weight 2(e-l). If e<l, there is no such nonzero B. Otherwise write e=n l+r, 0<=r<l, and n>=1. Every possible B of this weight is

    B=sum_(j=0)^(n-1) c_j P^j u^(e-(j+1)l).

Substitute into (8). The pure u^(e-1) term and successive powers of P force

    c_0=1/(2e-l),
    c_j=2(e-j l)c_(j-1)/(2e-(2j+1)l),   1<=j<=n-1.   (11)

Every displayed denominator and numerator is positive, so every c_j is nonzero. After these coefficients are matched, the only leftover is

    -2r*c_(n-1)*P^n*u^(r-1).

If r>0 it is nonzero and cannot be canceled by any remaining monomial of the required weight. If r=0, the last derivative is zero, all equations hold, and at u=0 only the last term survives:

    (vB)(0,v)=c_(n-1)*v*P^(n-1)=c_(n-1)*v^(2n-1).

There is no kernel ambiguity at this weight: (2n-1)l is not a multiple of 2l. This proves (9)-(10). Multiplying the right side by any nonzero scalar only rescales the solution and leaves its nonzero restriction unchanged.

### Apply the lemma to an arbitrary analytic unit J

Expand Q into weighted-homogeneous polynomial pieces and let Q_w be its first nonzero piece. It cannot lie in ker D. Otherwise (7) makes it a nonzero multiple of P^a, whose restriction at u=0 has the nonzero even power v^(2a), contrary to (6). The constant case is excluded by Q(0,0)=0. Therefore the leading part of DQ is DQ_w, of weight w+l-2.

The leading part of (1) is J(0,0)u^(e-1), of weight 2e-2. Hence

    w=2e-l,            DQ_w=J(0,0)u^(e-1).

Lemma H2 forces e=n l and Q_w(0,v)=c v^(2n-1), c!=0. Comparing with the EXACT restriction (6) gives 2n-1=2s+1, hence n=s+1. Thus

    e=(s+1)l,          w=(2s+1)l.                       (12)

Nothing in this argument assumes J is constant, assumes Q weighted-homogeneous, or discards higher analytic terms. Only their strictly larger weights are used.

## 4. Compute the full local degree, not only the initial orders

The analytic algebra C{u,v}/(P) is free of rank two over the discrete valuation ring C{u}, with basis 1,v and v^2=-u^l. By Weierstrass division, write the class of Q as

    A(u)+v B(u).

The leading solution in (11), now with n=s+1, has modulo P the form

    c_0 J(0,0) u^(s l) v,        c_0=1/(2e-l)!=0.

Reduction by v^2=-u^l preserves weight. Every higher term of Q therefore contributes only higher-weight terms to A and vB. It follows that

    ord_u B=s l,
    2 ord_u A > (2s+1)l,

with ord(0)=infinity. Multiplication by Q on the free rank-two module has matrix

    [ A   -u^l B ]
    [ B      A   ].

Its determinant is A^2+u^l B^2. Its leading term comes only from the second summand, so

    ord_u det=(2s+1)l.

The cokernel length over C{u} equals the valuation of this determinant (diagonal reduction of a matrix over a DVR). Its complex-vector-space length is exactly dim_C C{u,v}/(P,Q)=d_z. This proves d_z=(2s+1)l. Since the local residue degree is one, subtracting e proves b_z=s l and completes Theorem C.

## 5. Sharp models and indispensable hypotheses

For every l>=1 and s>=1, formula (11) with e=(s+1)l gives a polynomial Q and P=v^2+u^l with Jac(P,Q)=u^(e-1). Rescaling Q makes Q(0,v)=v^(2s+1). These finite germs realize (3). Thus the theorem imposes an exact compatibility condition; it does not ban all cusp ramification.

For the ordinary cusp, a simple model is

    P=v^2+u^l,
    Q=v^3+(3/2)u^l v,
    Jac(P,Q)=(3l/2)u^(2l-1).

Its local degree is 3l, and the ramification curve u=0 maps to (v^2,v^3) with residue degree one.

**Residue-degree mutation.** In source coordinates a,b, take

    P=a b,
    Q=-a^2/2-a b^3+b^6/6.

Then Jac(P,Q)=(a-b^3)^2, so the critical curve R={a=b^3} is smooth and e=3 is odd. Its restriction is (b^4,-4b^6/3), so R->B^nu has local degree TWO. This genuine finite cusp germ is outside the contract and correctly violates (4). Smooth ramification alone is not enough.

**Singular-source boundary.** A cyclic quotient point of the actual normalizer does not have the smooth coordinates used in section 2. The theorem makes no assertion about it. Passing to a uniformizing cover can change the local residue degree, so applying (4) upstairs without checking that degree is forbidden.

**Multiple ramification germs.** If the Jacobian has additional curve factors through z, (1) fails. No extension to that setting is claimed.

**Global-source boundary.** The sharp local models are ramified maps, not Keller maps. Their existence neither constructs nor contradicts a global plane Keller counterexample.

## 6. Relation to existing work and literature

The repo's `docs/cubic-ramification-and-residue-cover-bound.md` gives the corank-one calculation for all indices, and the full index-three analysis. For corank one, l=1 in (3): image type (2,2e-1), d_z=2e-1. The result here extends the multiplicity-two, local-residue-one case to arbitrary corank and arbitrary index. It answers the e=18,d_z=23 question explicitly posed by the current w11r2 packet; it is not another low-degree permutation census.

Classical inputs (implicit function theorem, analytic square roots, Weierstrass division, and DVR matrix length) were used in their elementary stated forms. The weighted kernel/image calculations, coefficient recurrence and degree computation are proved above rather than quoted.

Literature context checked: Vik. S. Kulikov, *On rigid germs of finite morphisms of smooth surfaces*, Sbornik: Mathematics 211 (2020), DOI 10.4213/sm9315; and *On irreducible germs of generic morphisms*, Sbornik: Mathematics 217 (2026), DOI 10.4213/sm10347e. The latter's explicit generality assumptions fix generic ramification index two; they do not supply the present all-index claim as quoted. These are related literature, NOT dependencies of the proof and NOT a priority audit. No historical novelty is asserted.

## 7. Review request

Reconstruct (i) the image and parameter-Morse coordinate changes preserving R and the exact restrictions; (ii) both weighted Hamiltonian lemmas, including l=1 and nonconstant unit J; (iii) the DVR norm calculation for the full analytic local degree; and (iv) the source application in the separate note. Check the residue-two control before accepting any removal of the local-degree-one hypothesis. Author computations are not independent review. The conclusion remains AUTHOR-PROOF until such a review is supplied.
