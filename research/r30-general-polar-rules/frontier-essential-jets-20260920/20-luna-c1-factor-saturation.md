# Luna exact scope: C1 factor leading coefficients

20 September 2026. Exact calculation at `main@240a884f`. No Keller
factorization or JC2 claim is inferred.

## Generic E order lattices

For an integer m, define L_m to be the set of leading coefficients r(t)
for source polynomials rho with nu_E(rho)=m and
rho = s^m r(t) + O(s^(m+1)). The exact normal basis gives

    L_m = C[t] for every m in Z.

For any d >= 0, choose j in {0,1} so that m-d+3j is even, then choose
i,ell >= 0 with i*ell=0 and m-d+3j=2(ell-i). The normal monomial
x^i y^j H^ell K^d has value m and leading coefficient (2w)^d=t^d.
Conversely every normal leading coefficient is polynomial in t=2w. The
same statement holds for m >= 0 inside S=A_nuE.

Therefore the weak generic C1 assertion is true but tautological: if
nu_E(f)=4 and f=product rho_i, then

    u_0(t)=product r_{i,0}(t) in L_4=C[t],
    r_{i,0} in L_{nu_E(rho_i)}=C[t].

No product-section hypothesis is needed for this weak statement.

## Explicit signed-family replay and stronger failure

For the exact family from note 18,

    f_n = rho_{-n} product_{j=1}^{n+4}(K+c_j H),

the generic E leading coefficients are r_{c_j,0}(t)=t and

    r_{-n,0}(t) = t for n=1;
                  1 for n=2 or n>=3 odd;
                 -1 for n>=4 even.

Hence nu_E(f_n)=4 and u_{n,0}(t)=r_{-n,0}(t)t^(n+4) is in C[t]. At the
collision t=V=0, this coefficient vanishes to order n+4 (or n+5 for
n=1), and the order-four class is compatible with
S/(H,K)=C[V,W]/(W^2,VW); f_n has zero class there.

The stronger interpretation of C1, forcing every signed factor to be a
regular conductor section, is false. For odd n >= 3, on the normalization
of C:K=0,

    rho_{-n}|C = z^(-n) + z^(-(n-2)) - 1,
    (K+cH)|C = c z^2.

For even n >= 4,

    rho_{-n}|C = -z^(-n) + z^(-3) + z,
    (K+cH)|C = c z^2.

Thus the negative factor has a genuine pole at C intersect E and is not
regular on Y, while the product has order n+8 at z=0 and is regular in
R_C=C[z^2,z(1+z^4)]. The product conductor/node conditions do not descend
factorwise. The n=1,2 formulas likewise give regular products with negative
factors (orders 12 and 10 on C).

At C_H, the component is disjoint from E and every polynomial factor is
regular on U^2=L^3+2L; it contributes no signed E-lattice condition.

## Completion and failure boundary

For a smooth completion, the valid product bookkeeping is

    div(f)=4 Ebar + sum_i Z_i + Z_f_infinity - P_f_infinity,

with both infinity zeros and poles retained. This product equation does not
imply separate factorwise conductor or infinity regularity: factor poles may
cancel against other factors and against boundary terms.

Exact conclusion: generic C1 (L_m=C[t]) passes, while factorwise conductor
saturation fails on f_n. The first unsupported implication is the stronger
step from product-section/conductor/infinity bookkeeping to regularity of
each signed factor or exclusion of the signed family. The f_n records are
source-polynomial controls, not Keller pairs.
