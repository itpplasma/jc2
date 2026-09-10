# Gcd-two branches: resonant rational-slice exclusion and actual degree descent

10 September 2026. Author proof, independent review pending. This recovers a restricted classical degree obstruction; no general Jacobian-conjecture proof or novelty claim. Inputs are the finite-tail adapter in degree-adapter.md and the rational homogeneous centralizer argument in the local mixed-layers-and-rational-slice.md. The proof below includes all degree-two resonances explicitly and does not use the g>2 nonresonant formulas from that local note.

## 1. Setup and exhaustive split

Suppose the finite all-parameter tail system has polynomial data with m>n>2, gcd(n,m)=2, and deg_y p_j<=j. The degree adapter gives an actual polynomial Keller pair [P,Q]=n, with total degrees n,m. It also gives δ=max deg_y(p_j)/j equal to 1 or 1/2, and B_∞=(1+c t²)^(n/2) for c≠0.

Write p=n/2, q=m/2. These integers are coprime. In the δ=1 case, the total-degree leading forms are

 P_n=(x²+c y²)^p,             Q_m=(x²+c y²)^q.                 (1.1)

In the δ=1/2 case use weight wt(x)=1, wt(y)=2. The weighted leading forms are

 P_[n]=(x²+c y)^p,             Q_[m]=(x²+c y)^q.               (1.2)

For Q these statements follow directly from its expression as the polynomial part of S=Σν_i C^(m−i). Every i>0 has strictly smaller indicated weight. Taking the leading part of C yields the appropriate root of the displayed P leading form, and its q-th power is polynomial, so no leading terms are lost on taking the nonnegative x part.

## 2. Degree-two rational slice, with every resonance retained

Assume more generally that an actual polynomial Keller pair has top forms P_n=H^p and Q_m=H^q, where H is a nonconstant squarefree homogeneous quadratic and p,q>=1. Let [P,Q]=c0≠0.

First, if a nonzero rational homogeneous function U of integer degree r satisfies [U,H]=0, then r is even and U=aH^(r/2), a∈C*. Euler's identity gives d(U²/H^r)=0. Valuations at either simple linear factor of H give 2 ord_L(U)=r; hence r is even, and unique factorization in C(x,y) gives the claimed expression. This also covers negative r and r=0.

Work in the ring of degree-descending formal series of rational homogeneous functions, with integer degrees bounded above. Define

 T=H(1+(Q−H^q)/H^q)^(1/q).

The binomial expansion is well-defined in that ring because its perturbation has negative degree. It satisfies T^q=Q, leading term H, and [T,Q]=0. All integer powers of T, including negative powers, are legitimate in this formal ring. They are not asserted to be polynomial coordinate transformations.

Start R=P. While its leading degree r is greater than 2−m, the top coefficient of [R,Q]=c0 has positive degree, hence [R_r,H^q]=0 and [R_r,H]=0. The preceding centralizer argument gives r=2k and R_r=aH^k. Subtract aT^k from R. This leaves [R,Q]=c0 and strictly decreases its integer leading degree. At every even r the allowed centralizer term is actually subtracted; no degree-two resonance is discarded.

There are finitely many integer degrees between n and 2−m. The process therefore reaches degree <=2−m. It cannot reach R=0 or a degree strictly less than 2−m, because then [R,Q] could have no degree-zero term. Thus R has leading degree exactly 2−m and

 [R_(2−m),H^q]=c0.

Put U=R_(2−m)H^q. Then U is rational homogeneous of degree two and

 [U,H]=(c0/q)H.                                               (2.1)

There are no poles in U. To check any possible pole line, choose linear coordinates with that line x=0 and set t=x/y, U=y²u(t), H=y²h(t). Equation (2.1) becomes, up to a nonzero coordinate determinant,

 2u'h−2uh'=κh,                 κ≠0.

If u has a pole of order −k, k<0, at t=0 and ord_0 h=e>=0, the left side has order k+e−1 with nonzero leading factor 2(k−e). This is strictly less than e, the order of the right side, a contradiction. Every rational homogeneous denominator factors into lines over C, so U is a polynomial homogeneous quadratic.

Finally send the two distinct linear factors of H to x,y by an invertible linear change. Scalar and determinant factors merely change the nonzero constant in (2.1). For U=ax²+bxy+dy²,

 [U,xy]=2ax²−2dy²,

which has zero xy coefficient and therefore cannot equal a nonzero scalar times xy. This contradiction excludes every squarefree quadratic H in (1.1). The proof is valid at primitive degree two and includes all resonant terms.

## 3. Actual source shear for δ=1/2

For (1.2), apply the polynomial source automorphism

 φ(x)=x,           φ(y)=(z−x²)/c,

whose inverse is x=x, z=x²+cy. Its nonzero Jacobian is 1/c. It sends the two weighted top forms to z^p and z^q.

Every other monomial x^i y^j of P has i+2j<n. After substitution its ordinary total degree is at most i+2j<=n−1, since each term of x^i(z−x²)^j has degree at most i+2j. The leading z^p has degree p<n. Therefore

 deg φ(P)<=n−1.

The identical argument gives deg φ(Q)<=m−1. Furthermore

 [φ(P),φ(Q)]=c^(−1)[P,Q]≠0.

Invertibility or failure of invertibility is preserved by this source automorphism, with the displayed polynomial inverse making the transport explicit. If desired, multiply one target component by c to restore the bracket normalization; this does not change either degree. This is a genuine simultaneous polynomial degree reduction, not a fractional-power operation.

## 4. Exact scope of the conclusion

Every finite-tail candidate in the stated gcd-two degree-normalized stratum either has the impossible δ=1 leading form or admits the explicit simultaneous degree reduction in Section 3. Consequently a counterexample minimal among ALL polynomial Keller counterexamples under total-degree sum cannot have gcd(n,m)=2 after the degree-preserving normal-form changes used by GGV.

The shear may change the gcd of the two resulting total degrees. Thus this argument by itself does not justify an induction confined to the gcd-two stratum or assert that every gcd-two pair has already been proved invertible. Its rigorous output is an actual reduction and exclusion of this branch from a globally minimal counterexample. The general noncoprime branches remain outside this result.
