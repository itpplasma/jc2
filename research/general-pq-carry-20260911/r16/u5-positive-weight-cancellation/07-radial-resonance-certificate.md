# Full radial coefficient tower and the sparse two-line obstruction

Date: 2026-09-16. Status: AUTHOR-PROOF; independent review pending. No historical-priority claim. The first certificate and every subsequent coefficient are necessary consequences of the SAME polynomial mate. They do not construct such a mate. Terminal verdict OPEN.

## 1. Explicit coordinate guard

Let P,Q be a polynomial Keller pair, d=deg P>=2, J(P,Q)=kappa. For this analysis make, if necessary, the explicit LINEAR substitution

    (x,y)=(X+lambda Y,Y), inverse (X,Y)=(x-lambda y,y).

Choose lambda with P_d(lambda,1)!=0. One can choose it among any d+1 distinct complex numbers, since P_d(lambda,1) is a nonzero polynomial of degree at most d. This substitution has determinant one and preserves ordinary degrees and the constant Jacobian. Rename X,Y as x,y. It makes h(w)=P_d(1,w) have degree exactly d.

This is not a nonlinear source step concealed in the induction. Total leading power identities are transported both ways by this invertible linear substitution; all degree comparisons remain unchanged. The rational chart used next is only an expansion device, never a polynomial source automorphism.

## 2. The coefficient identity from the FULL Jacobian

In the auxiliary chart x=q^-1,y=w*q^-1 define

    f(q,w)=q^d P(q^-1,w*q^-1)=sum_(i=0)^d q^i p_i(w),
    deg p_i<=d-i, p_0=h, deg h=d.

Choose zeta^d=h in its actual algebraic function field L=C(w,zeta). Introduce the formal parameter T=P^(-1/d). The implicit equation

    q=T*f(q,w)^(1/d)

has a unique solution q(T,w)=T*zeta*(1+O(T)) in L[[T]]. After writing q=T*zeta*H, the constant term of H is one and the derivative of the cleared equation in H is d, a nonzero constant. This proves the formal recursion without a polynomiality claim.

The actual polynomial mate has a substituted Laurent series Qhat in L((T)), bounded below. It need NOT be a finite series. Since

    J_(q,w)(x,y)=-q^-3,

holding P, equivalently T, fixed gives the exact identity

    partial_w Qhat = -kappa*q^-3 / partial_q P
                   = (kappa/d)*T^(d+1)*q^-3*partial_T q.  (1)

Write Qhat=sum_j c_j(w)T^j. For every k>=0,

    c'_(d+k-2)(w) = (kappa/d) [q^k] f(q,w)^((k-2)/d).    (2)

For j<d-2 one has c'_j=0.

Proof of the coefficient extraction, independent of guessing the inverse series: put T=q*f^(-1/d). Formal change of residue gives

    [T^(k-3)] q^-3 q_T
      = Res_T(q^-3 q_T T^(2-k) dT)
      = Res_q(q^-3 (q f^(-1/d))^(2-k) dq)
      = [q^k] f^((k-2)/d).

All computations take place in a specified formal Laurent field over L; no convergence assertion or rational-to-polynomial descent is used. At k=2 the coefficient is [q^2]1=0; there is no forced logarithm at that index.

Thus EVERY algebraic differential

    omega_k=[q^k] f^((k-2)/d) dw                         (3)

must be exact in L. This is an all-index consequence, not a finite-prefix test. Its separate exactness conditions are still weaker than membership of Qhat in the literal image of C[x,y].

## 3. The first forced coefficient: at most two unequal leading lines

At k=0, (3) is dw/zeta^2. Project an exact primitive onto the character of zeta^-2 under the ACTUAL cyclic group of L/C(w). The character space is zeta^-2*C(w), even when the extension degree is smaller than d or the character is trivial. Hence there is A in C(w) such that

    d(A/zeta^2)=dw/zeta^2,
    d*h*A'-2*h'*A=d*h.                                 (4)

The standalone d in (4) is the integer deg P.

A cannot have a finite pole. At a zero of h of multiplicity m, a pole of A of order k>0 would give a nonzero coefficient -d*k-2*m at order m-k-1 on the left of (4), below the order m on the right. Away from h a pole is likewise impossible. Thus A is polynomial.

Degree comparison, using deg h=d, makes deg A at most two: for deg A=k>2 the leading term on the left has nonzero factor d*(k-2) and degree d+k-1>d. A constant A cannot work. At any root alpha of h, A(alpha)=0; otherwise -2h'A has order m-1. That root of A must be simple, since an order >=2 would put the entire left side above order m. Comparing order m gives

    A'(alpha)=d/(d-2m),                                (5)

so m!=d/2.

Every root of h is consequently a distinct simple root of a polynomial of degree at most two. Returning to the homogeneous form, P_d has one linear factor, or two distinct linear factors with unequal multiplicities. The generic linear chart in section 1 omitted no projective root: deg h=d means the point omitted by this chart is not a root.

For the common leading root H of note 03, write H=L_1^u L_2^v when there are two factors. Then u,v>0 and u!=v. The result does NOT force the reduced exponents r,s to divide each other.

This nonclosure is exact. For h=w^u(w-1)^v, g=u+v, u!=v,

    A=g*w*(w-1)/(u-v)

satisfies g*h*A'-2h'*A=g*h. Replacing h by h^r and g by rg gives the same certificate for every r>=1. Hence the first forced coefficient accepts arbitrary common top powers with coprime r,s>1.

## 4. Only sparse indices carry further residue conditions

In the two-line case apply an explicit invertible affine change of the residual variable w to put its two finite roots at 0,1, and absorb nonzero constants. This is a change of notation inside the expansion chart; it does not purport to be a source descent. Write

    h=[w^u(w-1)^v]^M, gcd(u,v)=1, u!=v,
    N=u+v>=3, d=M*N.

Let R=w^u(w-1)^v. The root field can be written L=C(w,zeta), zeta^N=R. It is rational. Indeed, with Z=zeta/(w-1), one has Z^N=(w/(w-1))^u. Choose integers a,b with a*u+b*N=1 and put t=Z^a*(w/(w-1))^b. Then

    t^N=w/(w-1), Z=t^u, w=t^N/(t^N-1).

Thus L=C(t). The points over w=0 and w=1 are totally ramified, and the points over infinity are unramified.

Under zeta -> epsilon*zeta, epsilon^N=1, the coefficient in omega_k transforms by epsilon^(k-2). Its only possible finite poles in w are at 0 and 1. Above infinity it is regular: each coefficient product in (3) has order O(w^-2) before multiplying by dw, because deg p_i<=d-i and deg h=d. Equivalently p_i/h=O(w^-i), while the leading root factor is O(w^(k-2)); the total q-index is k. The differential is therefore regular at every point above infinity.

If k is not 2 modulo N, the residue at each totally ramified point is zero: the point is fixed by the deck group, while its differential belongs to a nontrivial character. On the rational function field C(t), a rational differential with all residues zero is exact, by ordinary partial fractions. Therefore these nonresonant exactness tests hold automatically.

The only possible nontrivial tests occur at

    k=2+ell*N, ell>=1,

and reduce to the rational residues

    R_ell(P)=Res_(w=0) [q^(2+ell*N)] f(q,w)^(ell/M) dw =0. (6)

The other residue is its negative; no other poles occur. The index k=2 itself is identically zero. If M divides ell, the coefficient in (6) vanishes identically: with ell=M*t the polynomial f^t has q-degree at most d*t=ell*N, two less than the requested index. Thus only ell not divisible by M can carry an obstruction.

No finite bound on the remaining ell is established here. No claim that their vanishing supplies a polynomial mate is made.

## 5. Delayed obstructions are genuine, not a small-prefix phenomenon

For the control f=R^M+q^(d-1), M>=2, the first possible nonzero resonance is

    j=N-2, ell=M*(N-2)-1, k=(N-2)*(d-1).

Indeed a nonzero coefficient needs k=j*(d-1); modulo N this requires j=-2 modulo N, whose first nonnegative solution is N-2. Its coefficient is exactly

    binomial(j-1/M,j)/R.

The binomial constant is nonzero, and 1/R has a nonzero residue at zero. Explicitly, its coefficient of w^-1 is (-1)^v*binomial(u+v-2,u-1). Hence this polynomial P has no polynomial mate. This is a control of how late the obstruction can appear, not the universal existence theorem; its first obstructed index is unbounded as N and M grow.

The preregistered exact tests include the first obstructed indices 5,8,27,27 and residues 1/2,2/3,-15/16,5/16 for the four recorded examples. Earlier resonances in those examples vanish exactly.

## 6. Full formal or rational completion is still insufficient

Set C=x*(1+x*y), Z=y/(1+x*y). Direct differentiation gives J(C,Z)=1. C is polynomial and has no critical point: C_y=x^2, while C_x=1 on x=0. But Z has a genuine pole along 1+xy=0, so this is NOT a polynomial Keller pair. U2's original-source line lemma also excludes a polynomial mate for C, because its positive-y coefficient x^2 has a common root.

For any coprime r,s>1 the rational pair

    P=C^r, Q=C^s+Z/(r*C^(r-1))

likewise has exact J(P,Q)=1 and leading radial degrees 3r,3s. The lower rational term decays at radial infinity. Its formal expansion supplies all forced coefficient primitives, but Q still has finite poles and is not polynomial. This is a full-equation negative control, not just a finite-prefix control, and never a polynomial counterexample. The powers C^r also have critical fibres; they are not presented as surviving Keller components.

Thus an argument that only integrates (3), even at every order, can still leave the original polynomial ring. The missing theorem must use the finite polynomial coefficient image, not merely exactness in the algebraic or formal field.

## Executed checks

check_u5.py performs independent Hensel inversion for degrees 2,3,4 through k=6 and compares the resulting coefficients with the residue formula. It checks all 20 unequal-root certificates, four impossible root patterns by an exact polynomial linear system, sparse resonances, and rational controls. The entire combined suite passed 518 exact assertions under Python 3.13.5 / SymPy 1.14.0. Source hash and complete output are in verification.json. These bounded tests are not a universal proof or independent mathematical review.
