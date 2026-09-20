# B0 — Exact finite spectral test and native potential restrictions

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **NOVELTY-UNRESOLVED**. The degree estimate is derived by elementary generic-fiber counting. The spectral consumer and potential-symmetry theorem are at their displayed scopes, not unrestricted JC2.

Pre-write main: `5455817afd53d44a90f2d570f4c7abb1c32de3f0`. The live comparisons since `3ef2fdaed607ae64038e1971c0cc4561f825087f` changed coordination instructions and other lanes but no B0 mathematical dependency. The changed AGENTS, workflow section and B0 PLAN section were reread. Note 08 was remotely verified at `64d33aaa40b2cec1c32ce92a9f84aa428a031df7`, blob `e602832d2688a5d919011b02513b631db7c9cea6`.

## 1. A universal target-expression degree bound

Let P,Q in C[x,y] satisfy J(P,Q)=1. Put

    A=C[P,Q], K=C(P,Q), L=C(x,y), mu=[L:K],
    D=max(deg P,deg Q).

**Theorem 13.** If f=F(P,Q) is a nonconstant polynomial and e=deg f, then

    mu*deg F <= D*e.                                        (1)

The target polynomial F is unique by evaluation injectivity. The theorem does not assume that an inverse exists, and does not assume that the fiber F=0 avoids the nonproper set.

### Proof: construct one common source on which to count

There is a nonzero target polynomial h such that, after inverting h, the source algebra is finite free of rank mu over the target algebra. One elementary construction first clears denominators in monic algebraic equations for x and y over K, making both integral over A[1/h]. The resulting algebra is finite; inverting one further nonzero polynomial makes it free of its generic rank. Because J(P,Q)=1, all its closed fibers are reduced. Thus every target point in U={h!=0} has exactly mu distinct finite source preimages.

Write N=deg F. Choose a complex scalar lambda so that F-lambda is squarefree and has no component in h=0. Only finitely many lambda are forbidden. For the first condition, a repeated factor must divide both F_Z and F_T, which have only finitely many possible nonconstant common irreducible factors; each such factor can divide only one fiber. For the second, each of the finitely many irreducible factors of h can divide at most one F-lambda.

Consequently the intersection of F-lambda=0 with h=0 is finite. Choose a generic affine target line l=0 avoiding those points, avoiding the finitely many points at infinity of the curve, and transverse to its smooth locus. A reduced plane curve of degree N meets such a line in N distinct affine points. This last fact follows by choosing a generic projection direction and then a generic parallel line: the restricted one-variable polynomial has degree N and nonzero discriminant in characteristic zero.

Each of these N target points lies in U and therefore has mu distinct preimages. The source equations

    f-lambda=0, l(P,Q)=0

have exactly mu*N distinct common zeros, and no common curve. The latter also follows directly from the noncontraction argument in note 07: a common source curve would map to one of the finitely many target points, contradicting the nonzero Jacobian.

Two coprime source polynomials of degrees e and D'<=D have at most e*D' distinct common zeros. For completeness, choose an auxiliary invertible linear source coordinate that separates the finitely many common zeros and makes both polynomials have their full total degree in the other variable. The resultant in that variable is nonzero, vanishes at each distinct projected common zero, and has degree at most e*D'. To check the bound directly, the coefficient of y^i in a degree-e polynomial has x-degree at most e-i; the Sylvester determinant index sums give at most e*D' in every determinant term. This is the elementary affine Bezout bound. The auxiliary linear change is used only for counting; ordinary degrees are invariant, and no RNS coordinate change is imposed on the source pair.

Therefore mu*N<=e*D'<=e*D. This proves (1). QED.

The generic translation f-lambda is important: counting preimages of F=0 without it could undercount sheets when that curve lies in the excluded target locus. That unsupported shortcut is not used.

## 2. A specified finite polynomial test, not an existential orbit condition

Center the target at the image of the original source origin, so P(0,0)=Q(0,0)=0. This is an invertible target translation and preserves the RNS rectangles when they are present. Let r,s be positive integers with r<s, and let

    X=rP J(-,Q)+sQ J(P,-).

By note 07, f belongs to A if and only if some nonzero constant-coefficient polynomial in X annihilates f.

For an integer N>=0 define the finite set and squarefree polynomial

    Lambda_N={ri+sj : i,j>=0, i+j<=N},
    chi_N(t)=product_(lambda in Lambda_N) (t-lambda).         (2)

**Theorem 14.** For every nonzero source polynomial f of degree e,

    f in A  iff  chi_(D e)(X) f=0.                          (3)

If mu is separately known, D e may be replaced by floor(D e/mu). A convenient, possibly larger test is

    f in A  iff  product_(j=0)^(s D e) (X-j) f=0.            (4)

These are identities in the COMPLETE original polynomial ring, not identities modulo a finite jet ideal.

**Proof.** If f=F(P,Q), Theorem 13 gives deg F<=D e. Each target monomial Z^i T^j occurring in F is an X-eigenvector after evaluation, with eigenvalue ri+sj in Lambda_(D e). This proves annihilation by (2). Conversely chi_(D e) is a nonzero polynomial, so note 07's formal-coordinate spectral proof gives f in A. Formula (4) follows because Lambda_(D e) is contained in the integer interval from 0 through s D e; conversely it too supplies a nonzero exact annihilator. Constants have e=0 and are covered by chi_0(t)=t. The zero polynomial is a separate trivial case. QED.

This proves an a priori FINITE cutoff for an exact membership certificate without presupposing finite orbit. It does not prove that the displayed polynomial actually vanishes for the canonical B0 potential.

### Explicit parameter-only B0 version

Use the centered literal RNS pair and write

    d=gcd(u,v), p=u/d, q=v/d, h=u+v,
    S_x=B_E, S_y=A_E-(r+s)x,
    ell=k-(rs-r-s)d.

Note 01 gives

    deg S=ell(p+q), 1<=ell<=(r+s)d-1,
    D=s h.

Set

    N_B0=s h*((r+s)d-1)*(p+q),
    L_B0=s*N_B0,
    O_B0=product_(j=0)^(L_B0) (X-j) S.                       (5)

Then O_B0=0 is equivalent to S in A, and note 07 constructs all four inverse identities from it. Note 06 excludes an automorphism in the RNS rectangle, so a hypothetical RNS survivor must have O_B0!=0.

The remaining positive proof task can therefore be stated with no unbounded existential search:

    full literal RNS equations => O_B0=0.                    (OPEN)

This is NOT asserted here. Proving it would close B0; defining (5) or calculating a bounded prefix does not. The cutoff grows with the native parameters and concerns full polynomial iterates, so it does not contradict the arbitrary-depth compatible-prefix controls.

## 3. An all-degree finite-orbit family with a genuine source adapter

The new criterion does give an exact exclusion for an unbounded family of CANONICAL potentials, without assuming one-seed membership of P,Q.

Let z=xy and M=x^p y^q, p,q>0, p!=q. Suppose the centered canonical potential of an actual Keller pair has the literal form

    S=a z+Phi(M), a in C, Phi in C[t].                      (6)

Define C=r+s and nu=Cp+a(p-q). For X=Cx partial_x-J(S,-), direct differentiation gives

    X(M)=nu M,
    X(z)=Cz-(p-q)M Phi'(M).                                 (7)

If I={j>=1 : [t^j]Phi!=0}, the vector space

    V=span_C({1,z} union {M^j : j in I})                    (8)

is X-stable and contains S. Thus the explicit polynomial

    t(t-C) product_(j in I)(t-j nu)                         (9)

annihilates S when evaluated at X. Repeated factors in (9) MUST be retained when eigenvalues collide; triangular invariance of (8), not a false diagonalization at resonance, proves the annihilation.

Note 07 now gives S in A and an actual four-identity inverse. Therefore no RNS Keller pair can have centered canonical potential (6).

This covers arbitrary Phi, including missing coefficients, repeated roots, nu=0, resonant j nu=C, and arbitrary nonprimitive H=M^d. It is not a claim that every native potential has form (6). The source adapter is exactly the displayed polynomial expression (6) and invariant space (8). It does not infer pair membership in a saturated algebra from a leading face.

## 4. The full potential symmetry is constrained by the native Keller pair

Continue with the centered RNS pair, so r,s are coprime and both exceed one. Define the potential period

    m(S)=gcd{|i-j| : [x^i y^j]S!=0, i!=j},                 (10)

with m(S)=0 if there is no off-diagonal monomial. Additive constants in S do not affect it.

**Theorem 15.** Every centered RNS Keller survivor has

    m(S)>=1,
    m(S) divides r+s,
    r(u-v) = +1 or -1 modulo m(S).                          (11)

In particular gcd(m(S),u-v)=1. Combining this with the nonzero corner M^ell from note 01 gives

    m(S) divides ell.                                      (12)

Thus a nontrivial period must divide gcd(r+s,ell), and the displayed resonance must hold. This preserves the allowed resonant sector; it does NOT assert m(S)=1 universally.

### Proof of the finite-period statement

Let n>=2 and suppose every monomial of S has i-j divisible by n. For a primitive nth root zeta, the actual polynomial source automorphism

    gamma(x,y)=(zeta x,zeta^(-1)y)

has determinant one, fixes the origin, and preserves S. It commutes with x partial_x and with J(S,-), hence with X.

The formal source coordinates P,Q at the origin diagonalize X. The eigenspace of eigenvalue r in C[[P,Q]] is exactly C P, because r<s. The eigenspace of eigenvalue s is exactly C Q, because r does not divide s. These use the given coprimality and r>1, not a generic eigenvalue assumption.

Therefore P composed with gamma is a scalar multiple of P, and Q composed with gamma is a scalar multiple of Q. Formal equality implies polynomial equality. Their unique RNS northeast terms give the scalars exactly:

    P o gamma=zeta^[r(u-v)]P,
    Q o gamma=zeta^[s(u-v)]Q.                               (13)

At the source origin, the invertible Jacobian matrix of P,Q conjugates diag(zeta,zeta^-1) to the diagonal matrix of the two scalars in (13). Thus

    {r(u-v),s(u-v)}={1,-1} modulo n.                        (14)

The first congruence makes u-v invertible modulo n. Adding the two congruences gives n|(r+s). Choosing n=m(S) proves (11) when m(S)>=2. The case m(S)=1 satisfies (11) automatically.

If m(S)=0, S is preserved by the entire diagonal torus (x,y)->(t x,t^-1 y). Repeating the argument for all t in C* gives equality of the integer character multisets

    {r(u-v),s(u-v)}={1,-1},

which is impossible because r,s>0 and u-v!=0 give the two numbers on the left the same sign. Hence m(S)!=0.

Finally, the nonzero corner of S has exponent difference ell(p-q), so m(S)|ell(p-q). Since u-v=d(p-q) and gcd(m(S),u-v)=1, also gcd(m(S),p-q)=1; therefore m(S)|ell. This proves (12). QED.

### Why this does not repeat the refuted angular-period argument

The symmetry hypothesis is imposed on the ACTUAL centered canonical S, not guessed for P from a common leading monomial. Its extension to P,Q is proved using their exact polynomial Euler eigen-equations and the one-dimensional formal eigenspaces at a finite source point. All source maps are the explicit determinant-one polynomial gamma above.

Periods that do not fix H need not be impossible: (14) retains their possible resonance. Periods dividing u-v are impossible because then (13) would fix both P and Q while gamma acts nontrivially on the invertible linear source frame. An aperiodic S has m(S)=1 and remains fully open. No inference from the angular-critical ideal is used.

## 5. Precise failure of the unrestricted residue extension

The triangular Euler lemma in note 04 cannot be extended just by replacing its one-variable residue sum by an unqualified sum over finite two-variable zeros.

For any r,s>0 and m,n>=2 define the polynomial vector field

    Y=(r x+n x^m y^(n-1))partial_x
        +(s y-m x^(m-1)y^n)partial_y.                       (15)

Its divergence is r+s. Its only finite zero is the origin: on the axes the equations force the origin, while a point with xy!=0 would require

    x^(m-1)y^(n-1)=-r/n=s/m,

which is impossible for positive r,s. The linearization at the origin is diag(r,s). Consequently the sum of reciprocal Jacobian determinants over finite zeros is 1/(rs), NOT zero.

This is an exact polynomial VECTOR-FIELD control, not a Keller pair. It retains constant divergence, positive finite eigenvalues and a single finite fixed point. It shows precisely that extra boundary terms are needed in a two-variable residue formula. It does not have the separately required polynomial locally invertible eigenpair. The canonical expression associated with (15) is S=-sxy+x^m y^n; its finite orbit is consistent with section 3 and excludes, rather than supplies, an RNS Keller eigenpair.

## 6. First remaining gap and finite review obligations

No red parent is removed. The exact universal gap is (5): prove vanishing of the explicitly bounded full polynomial orbit expression for the actual canonical potential, or obtain a different native support contradiction. Theorem 15 narrows the potential's symmetry strata, and section 3 closes an all-degree normal-form family, but neither proves that arbitrary aperiodic/resonant potentials fall into it.

Fresh Luna obligations:

1. Rebuild the finite-free open-set construction, the generic translate f-lambda, the common-source sheet count, and the resultant proof of (1). In particular do not count only the possibly exceptional fiber F=0.
2. Check the exact cutoff (2)-(4), including constants, repeated eigenvalues in the orbit rather than in chi_N, and all target inverse-jet degree bounds from note 07.
3. Verify the parameter-only expression (5), after recomputing S following the actual target centering. Do not assume that the old ell survives a translation.
4. Verify (7)-(9) for arbitrary Phi; keep collisions and nu=0. The identity is all-order, not just a finite prefix.
5. Audit the eigenspace argument in (13), the unordered character comparison, and the continuous-torus m(S)=0 case. Keep periods satisfying the resonance (14).
6. Check the source polynomial vector field (15), its complete finite zero set, divergence and determinant. It is not a counterexample to any theorem requiring a polynomial Keller eigenpair.
7. Sharp degree-bound control: P=x+y^D, Q=y, f=x=Z-T^D after evaluation has e=1 and deg F=D, attaining (1) for mu=1. This is an automorphism control outside the proper-power RNS class.

No CAS, gate, Lean execution, or independent review was run. The finite obligations are specifications for fresh verification, not claimed receipts. All new results remain AUTHOR-PROOF.
