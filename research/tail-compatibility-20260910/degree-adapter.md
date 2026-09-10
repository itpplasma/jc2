# General-degree adapter and forced next-tail constraints

10 September 2026. Independent author derivation; review pending. Primary source inspected: Guccione–Guccione–Valqui, *A system of polynomial equations related to the Jacobian Conjecture*, arXiv:1406.0886v3 (7 April 2024), Theorem 1.9 and its proof, Remark 1.16, https://arxiv.org/html/1406.0886. Scratch PDF/text: /tmp/ggv1406.pdf and /tmp/ggv1406.txt. Recurrence convention agrees with /tmp/jc2-magnus-recurrence/recurrence.md. No repository edits.

## A. Exact upstream degree requirements

Theorem 1.9 requires C=x+Σ_(ell>=1) C_-ell(y)x^-ell, C^n=P polynomial, Q=Σ_(i=0)^(m+n−2)ν_i C^(m−i)+F polynomial, ν_0=1, neither n|m nor m|n, total degree C=1, total degree F=2−n, and x-leading F=y x^(1−n). The theorem asserts this is equivalent to a counterexample, and its proof obtains [P,Q]=n.

For the recurrence write

 P=x^n+Σ_(j=2)^n p_j(y)x^(n−j),
 B(t)=1+Σ_(j=2)^n p_j(y)t^j,
 h_k(α)=[t^k]B(t)^α,
 T_k=Σ_(i=0)^(m+n−2)ν_i h_(m−i+k)((m−i)/n).

The finite degree condition deg_y p_j<=j is equivalent to total degree C=1: one direction follows by multiplying C^n; the other follows termwise from the binomial series C=xB(x^-1)^(1/n), since every monomial in h_k has p-weight k, with weight(p_j)=j. Its x term ensures equality rather than only an upper bound.

## B. The first n−1 tails suffice, including every later degree bound

Assume p_j∈C[y] with deg p_j<=j, arbitrary complex constants ν_i with ν_0=1, and

 T_k=0 (1<=k<=n−2),          T_(n−1)=−y.                         (B1)

Set S=Σν_i C^(m−i), Q=S_+ (its nonnegative x powers), and F=Q−S. These are well-defined, Q polynomial, and

 F=Σ_(k>=n−1)f_k(y)x^-k,       f_k=−T_k,       f_(n−1)=y.

Because S is a sum of powers of C and P=C^n, [P,S]=0. Therefore [P,Q]=[P,F]. The left side is polynomial. On the right, the x-degree zero coefficient is n, while every other term has strictly negative x-degree: P_x leads with n x^(n−1), F_y leads with x^(1−n); the depressed condition gives deg_x P_y<=n−2. Consequently

 [P,Q]=[P,F]=n.                                                (B2)

This argument does NOT use the bounds deg p_j<=j. Those bounds are used below to recover the prescribed TOTAL degrees n,m and 2−n, and hence upstream nondividing total-degree hypotheses.

For k>=n let f_l=0 when l<n−1. Extracting x^(n−1−k) from (B2) gives the exact differential recurrence

 n f_k' = −Σ_(j=2)^n { (n−j)p_j f_(k−j)' +(k−j)p_j' f_(k−j) }.  (B3)

Assume inductively deg f_(k−j)<=k−j+2−n. Each nonzero summand on the right has degree <=k+1−n. Thus deg f_k'<=k+1−n and deg f_k<=k+2−n; an arbitrary integration constant obeys that bound since k>=n. The initial coefficient f_(n−1)=y obeys it too. It follows for ALL k that

 deg f_k<=k+2−n,                total degree F=2−n.             (B4)

The equality is witnessed by yx^(1−n). Also total degree P=n, and every term of Q has total degree<=m, while its leading x^m coefficient is 1, so total degree Q=m.

Hence, with the standing nondivisibility assumptions retained, (B1) and the FINITE bounds deg p_j<=j imply every requirement of Theorem 1.9. No further independent infinite-tail or total-degree conditions are required. Conversely, the theorem gives exactly such data. For fixed n,m this is a finite polynomial system in p_(j,l), 0<=l<=j, and ν_i, obtained by substituting p_j=Σ_(l=0)^j p_(j,l)y^l into (B1). There are (n²+3n−4)/2 coefficients p_(j,l), before any further elimination. The tail T_k has degree at most m+k, so coefficients up to that degree suffice.

## C. Explicit next-tail identities useful for elimination

The first two steps of (B3) sharpen the naive degree bounds:

 T_n'=0,                                                      (C1)
 n T_(n+1)'=(n−2)p_2+(n−1)y p_2'.                            (C2)

Thus T_n is a constant polynomial in y, although the generic bound (B4) would only give degree<=2. If p_2=Σ_l a_l y^l, then

 T_(n+1)=c + Σ_l [(n−2)+(n−1)l]/[n(l+1)] a_l y^(l+1).         (C3)

For example its y^3 coefficient is (3n−4)/(3n) times the y^2 coefficient of p_2. The next relation is

 n T_(n+2)'=−n p_2' T_n +(n−3)p_3+(n−1)y p_3',               (C4)

with p_3=0 when n<3. These are exact differential consequences of the finite tails. They can be appended as elimination identities, but do not represent logically independent obstructions or prove incompatibility on their own. All ν parameters remain in T_n and the other tails.

## D. General g>1 restrictions from the degree at infinity

Assume m>n, let g=gcd(n,m), and suppose there is a polynomial solution of (B1). Not all p_j can be constant, since T_(n−1)=−y. Define the positive rational slope

 δ=max_(p_j nonconstant) deg_y(p_j)/j=u/v in lowest terms.

Then δ>=1/n. If the normal-form degree bounds hold, δ<=1. Let a_j be the coefficient of y^(δj) in p_j when δj is an integer and deg p_j=δj, and let a_j=0 otherwise. At least one a_j is nonzero. Define B_∞(t)=1+Σ_(j=2)^n a_j t^j.

Divide T_k(y) by y^(δ(m+k)) and send positive real y to infinity. Weighted homogeneity of h and δ>0 show that every i>0 Magnus term tends to zero. Since δ(m+k)>1 for m>n and k>=1, the prescribed right sides also tend to zero. Hence

 [t^(m+k)] B_∞(t)^(m/n)=0,                 1<=k<=n−1.         (D1)

These first n−1 zeros force ALL subsequent coefficients to vanish. Indeed the recurrence

 r h_r=Σ_(j=2)^n ((m/n+1)j−r)a_j h_(r−j)

at r=m+n has its j=n coefficient equal to zero, while the other h indices lie in the already vanishing range. Induction then gives h_r=0 for every r>m. Thus B_∞^(m/n) is a polynomial. Unique factorization yields

 B_∞=A(t)^(n/g),       B_∞^(m/n)=A(t)^(m/g),
 A(0)=1,       1<=deg A<=g.                                  (D2)

No coefficient is localized: this is an actual complex-polynomial-point necessary condition. The t coefficient of A is zero because B_∞ has no t coefficient.

There is a further useful denominator restriction. Since a_j≠0 implies v|j, B_∞ belongs to C[t^v]. Its unique formal (n/g)-th root with constant coefficient 1 also belongs to C[[t^v]], so the polynomial A lies in C[t^v]. Therefore

 v<=g; and if v=1 then deg A>=2, hence g>=2.                  (D3)

Under δ<=1, the possible positive slopes thus have reduced denominators at most g. In particular for g=2 the only possibilities are δ=1 or δ=1/2. In both cases A=1+c t² with c≠0, giving the exact extremal-coefficient restrictions

 a_(2l)=binom(n/2,l)c^l,       a_(odd)=0.                     (D4)

For δ=1 these refer to coefficients y^(2l) of p_(2l), and every odd p_j has degree<j. For δ=1/2 they refer to coefficients y^l of p_(2l), and deg p_j<=floor(j/2). For larger g, A has degree<=g, zero linear term, and only exponents divisible by v. These restrictions retain all ν; the parameters disappear only from the highest asymptotic layer because they have strictly lower weight.

When g=1, (D2) and the zero linear coefficient force A constant, contradicting nonconstant B_∞. This recovers the coprime obstruction. For g>1, nonconstant A is allowed, and this note does not derive a contradiction from (D2)–(D4). The next-degree equations (C1)–(C4) remain available with all lower ν terms retained.

No claim of arbitrary-degree incompatibility, universal nilpotence certificate, or coefficient-jet equivariance is made.
