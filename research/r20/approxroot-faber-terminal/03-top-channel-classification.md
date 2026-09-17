# Complete classification of the quotient channel

17 September 2026. AUTHOR-PROOF; independent review pending. Checkers: verify_canonical_channels.py and the forthcoming verify_controls.py. Main refreshed at e262301b6d0c5362bbb776b189bbce4ae1033252 before this checkpoint.

## 1. The actual classification, without a centralizer assumption

For ANY monic D in C[X,Y] of Y-degree n>=2, define Psi_k=(D^(k/n))_+, 0<=k<n. Then, for deg_Y E<n,

    deg_Y J(D,E)<n
      iff E=b_0(X)+sum_(k=1)^(n-1) c_k Psi_k,
          b_0 in C[X], c_k in C.                         (1)

Proof. Expand E uniquely in the monic triangular basis Psi_k, with coefficients b_k(X). The independent Faber calculation of note 02 gives

    J(D,E)=sum b_k J(D,Psi_k)-D_Y sum b_k' Psi_k.

Every first-sum term has Y-degree <=n-2. If the largest k>=1 with b_k'!=0 exists, the second sum has degree n-1+k>=n, uniquely at that k. Therefore all b_k' vanish for k>=1. Conversely those vanishings leave only first-sum terms of degree <=n-2 and -b_0'D_Y of degree n-1, proving the bound. This is an if-and-only-if classification at arbitrary n, not a sample or an inference from a stronger centralizer condition.

The formula works for primitive, composite, coordinate and noncoordinate D, and for reducible or irreducible fibres. These distinctions are not needed for the TRUE highest equation. In particular compositeness is not its only surviving obstruction.

## 2. Actual ordinary degree and support, not a substituted rectangle

In the legal RNS frame x=X+Y,y=Y, the monic approximate root has total degree n=u+v and top homogeneous part (X+Y)^u Y^v. To see the degree bound, solve the monic root coefficients downwards: the coefficient of Y^(n-j) has X-degree <=j, since P has total degree rn. Their homogeneous recursion is the formal root of the top homogeneous part, which is exactly (X+Y)^u Y^v. Consequently R=P-D^r and S=Q-beta D^s have total degrees <=rn-1 and sn-1 respectively.

Monic division by a polynomial D of total degree n does not increase total degree: subtracting c(X)Y^a D cancels a term of degree deg_X c+a+n and adds only terms no larger. Repeated division of S therefore gives

    deg_total e_j <= (s-j)n-1, j<s.                       (2)

In particular deg E<=n-1. Since deg Psi_k<=k, (1) and this ordinary degree bound give deg b_0<=n-1. The full degree-window solution space of the top equation has dimension 2n-1, independently of compositeness.

For literal RNS support, no extra free coefficients are asserted automatically admissible. Here is an exact, finite supported classification for fixed P: use (1) with deg b_0<=n-1; use arbitrary coefficients for lower e_j in the monomials X^aY^b with b<n and a+b<=(s-j)n-1; form Q=beta D^s+sum e_jD^j; substitute X=x-y,Y=y; and set every coefficient outside 0<=deg_x<=su, 0<=deg_y<=sv to zero. Also retain the prescribed northeast coefficient. These are explicit affine-linear equations in the displayed parameters, with coefficients determined by the actual D. Their solution set is EXACTLY the top-channel solutions with the genuine support bounds: necessity is (1)-(2), and sufficiency is substitution plus (1). This is a parameterization of the supported top equation, not a solution of the remaining Keller equations.

## 3. Hostile native control: even primitive D and no affine critical points do not centralize E

Let u,v>=2, alpha!=0, r>=2 and s>r. Set

    H=x^u y^v, D=H-alpha,
    P=D^r+x, Q=D^s+x D^(s-1).

Both P and Q satisfy their FULL literal native RNS rectangles and northeast coefficients. After the legal monic shear D is the genuine r-th approximate root, since the remainder x has Y-degree one <(r-1)(u+v). The coefficient E=x obeys the canonical bound and

    J(D,E)=-v x^u y^(v-1) != 0,
    deg_total J(D,E)=u+v-1.

Thus the true top quotient is zero. Moreover P has no affine critical point: P_y=0 forces D=0 or x=0 or y=0; in each case P_x=1, using u,v>=2. When gcd(u,v)=1, D is noncomposite: a hypothetical outer composition degree would divide both leading monomial exponents. Nevertheless E is noncentralizing. When gcd(u,v)>1, the same construction supplies a composite D with exactly the same quotient behavior.

These are NOT Keller pairs. Exactly

    J(P,Q)=J(D,x) D^(s-2) [r D^r-s D-(s-1)x],

a nonconstant polynomial. They refute the implication from the top equation, native support, primitivity and critical-point-freeness to J(D,E)=0; they do not refute an implication using ALL remaining Keller equations. That missing hypothesis is visible and indispensable.

The simpler actual Keller calibration D=Y^n+X, E=Y gives J(D,E)=1, while the quotient is zero and D is a coordinate. It likewise separates quotient-zero from centralizing without any composite root.

## 4. Exact no-go and next constructive test

The proposed step 'solve the top channel by a centralizer theorem, then remove the only obstruction by proving D noncomposite' is REFUTED at its first implication, by section 3. The primary route is not thereby globally refuted: the lower scalar Faber equations and support constraints remain untouched. Computing further automatic high channels alone would be a reformulation of note 02, not a descent.

PREDICTION BEFORE COMPUTATION for a different, legal mechanism: suppose D=phi(h), deg phi=k>=1, h has primitive mixed monomial leading form x^a y^b with gcd(a,b)=1, and P=phi(h)^r+R has t=deg_total R>=1. Put d=a+b. If

    ceil(s/r)*t < d,

then every polynomial Keller mate Q of degree <=skd should belong to C[h,R]. The predicted proof is to eliminate nonresonant scalar Faber columns by ordinary leading degree, and to show every resonant column has a finite expression in h,R because no negative h-power can carry back into the polynomial part under this STRICT inequality. Polynomiality would then force J(h,R) to be a unit and Q=lambda*h+H(P), yielding explicit legal target moves (P,Q)->(P,h)->(h,R) with a strictly smaller ordinary degree sum.

The smallness bound is NOT an established consequence of RNS. The experiment will test a scoped theorem, including composite phi, not assume it universally. A negative-tail term crossing into nonnegative Y-degree, a surviving nonresonant column of the same degree, or disagreement with direct Jacobian expansion kills the proposed proof. In particular the equality case is an explicit hostile test; no <= replacement is preregistered. The final proof or failure is to be recorded in note 06, with its checker, before any descent claim.

OPEN
