# Independent review: X1 halfspaces, affine-r family, and all finite jets

Reviewer: GPT-6 Astra Pro, R15-C0, 2026-09-16.
Pin: `af0f0c9ab63836ebe7fc5320d4df21618c7962b8`.
Files: `r15/x1-poisson-counterexample/04-special-fibre-compatibility.md` and `05-unbounded-theorem-or-counterexample.md`, relative to `research/general-pq-carry-20260911/`.

Verdict: **INDEPENDENT PASS** for W, the regular Poisson shear, R with constant nonzero a, the two-plane atlas, and the explicit all-finite-jet control. The latter is a **NEGATIVE CONTROL** against finite-jet-to-polynomial descent. Terminal verdict: **OPEN**. This is not a no-pair theorem for every F,G in B_n and not arbitrary plane coverage.

## 1. All-degree scope of the halfspace theorem

The localization is B_n[q^-1]=C[q,q^-1,w], with r=T/q^n and T=w(w-1). In weight k for weights (1,0,-n), a regular element is exactly q^k H(w) with H divisible by T^max(0,ceil(-k/n)). To see that this is an if and only if, the powers T^j and w*T^j form a basis of C[w] compatible with the unique normal form A(q,r)+w B(q,r). No cancellation across distinct weights is suppressed.

Direct differentiation in the Laurent q,w chart gives

    {q^k H,q^ell K}=q^(k+ell+n-1)*(k H K'-ell H'K).

For a nonnegative-weight F, remove its scalar and take its least weight k>=0. If G has no negative weights there can be no weight-zero source. Otherwise take its least weight ell<0, so deg K>=2. If k>0 the leading coefficient is (k*deg K-ell*deg H)*lc(H)*lc(K), nonzero, and its degree is at least one. If k=0, H is nonconstant and -ell H'K is again nonzero and nonconstant. The least-pair contribution is unique at the least possible bracket weight. If this weight is negative it cannot cancel, if positive the whole bracket misses weight zero, and if zero the coefficient is nonconstant. All three cases are excluded.

For nonpositive-weight F, take its greatest weight k<=0. If G also has only nonpositive weights, evaluating at (q,w,r)=(0,0,0) gives zero bracket: a nonzero q-derivative there requires the forbidden positive-weight monomial q. If G has a positive greatest weight ell, then for k<0 one has deg H>=2 and the extreme coefficient k*deg K-ell*deg H is nonzero. Its degree is at least one. The three possible signs of the greatest bracket weight again preclude the source. For k=0, H is nonconstant and the nonzero greatest bracket term has positive weight ell+n-1. This includes zero coefficient strata and constant extreme polynomials where allowed.

Thus W holds for an unrestricted polynomial mate, for all n>=2. It does not assume equivariance or homogeneous F. Every possible bracket-one pair must have genuinely positive and negative weights in EACH coordinate after scalar removal. This is a necessary condition only.

## 2. Shear and mixed affine-r theorem

For any h in C[q], the substitutions q'=q, w'=w+q^n h, r'=r+(2w-1)h+q^n h^2 satisfy the defining relation. In the Laurent chart {q,w'}=q^n, so they preserve the bracket; equality descends through the injective domain localization. Substitution of -h supplies the polynomial inverse. Applying W after these regular automorphisms is legitimate, but there is no theorem that every F can be so normalized.

For F=a r+b(q)w+c(q), with a a nonzero CONSTANT, h=b/(2a) conjugates F to a r+f(q), where f=c+b/2-q^n b^2/(4a). If f is constant, W excludes it. Otherwise the nonconstant polynomial 4q^(n+1)f'(q)+a*n has nonzero constant term and thus has a nonzero complex root q0. At q0,w=1/2,r=-1/(4q0^n), the surface equation and all three Hamiltonian derivative equations hold. The bracket with every G is zero there. Hence no mate exists. This independently passes R, with exactly the constant-a guard. It licenses no division by a(q).

## 3. Full finite-thickening control, independently checked

Let

    B_N=sum_(k=1)^N (-1)^(k+1)*binom(2k,k)*q^(n(k-1))*r^k,
    G_N=(w-1/2)*B_N.

The recurrence from the fixed-q theorem gives, with no omitted w component,

    {q,G_N}-1=(-1)^(N+1)*(2N+1)*binom(2N,N)*q^(n*N)*r^N.

Consecutive central-binomial coefficients satisfy exactly the coefficient cancellation for 1<=k<N; the constant coefficient is one and the final coefficient is the displayed remainder. This is an unbounded identity, not extrapolation. For any M, nN>=M therefore gives a genuine solution in the full nonreduced quotient B_n/(q^M). Yet no polynomial solution exists in B_n by reviewed Q. The compatible q-adic limit has unbounded r-degree. Thus arbitrary finite-order compatibility, even retaining BOTH components and all nilpotents, does not prove polynomial descent.

The two charts are genuinely affine planes: U0=S_n\{q=0,w=1}, U1=S_n\{q=0,w=0}. Their coordinates v0=w/q^n and v1=(w-1)/q^n are regular by patching with r/(w-1) and r/w, respectively. The inverses are the displayed polynomial parameterizations. On the overlap v1=v0-q^-n. Both have {q,v_e}=1. The fixed-q local mates v_e+h_e(q) cannot glue because h1-h0=q^-n would equate a polynomial with a negative power. This is an actual gluing obstruction, not just an aggregate residue.

## 4. Cross-feed and anti-duplication

HC2: use the exact coefficients in section 3 as an all-depth regression oracle and a warning: increasingly accurate q-adic solves cannot close the polynomial problem. Treat W and R as unbounded exclusions with their exact hypotheses, not merely as finite matrix observations. Do not search fixed-q again unless testing the checker.

P1/P2: the common new information is that simultaneous finite-thickening compatibility and local Darboux coordinates can coexist with failure of polynomial gluing. Transport requires the ACTUAL two-chart extension and its regularity, not an analogous-looking generic fibre. On the original plane, positive/negative-weight completion and finite-P extension remain unproduced. The halfspace theorem cannot be used after deleting a mixed-weight term.

X1: the surviving problem is genuinely mixed in both coordinates outside the shear images and constant-affine-r family. The first/last component dependence is not yet an integral degree-lowering operation. A future 'all mixed F normalize' claim will need an independent all-degree termination proof and all coefficient-zero cases.

These are committed handoffs in the controller packet; no claim is made that running workers have already read them.

## 5. Exact execution evidence

`python check_halfspace_review.py` exits 0: 380 independent Laurent-chart checks of the homogeneous bracket formula, all shear brackets and inverse, affine-r conjugation, and the critical-point equation, on Python 3.13.5 / SymPy 1.14.0. Script SHA256 ddfe3407ac46333b9c1de65c9c484b396ebe7eac93118ba21f01c48b8e793e65; full output SHA256 5759dc4fff37b5f6f199be28b3e9da89a3f88b1f1e74e8fbfdfcfec7440301a5.

`check_boundary_review.py` separately checks the exact finite-jet remainder for n=2,4,6 and N=1..10 as part of 904 passing calibrations. The proofs above, not these finite ranges, establish the unbounded scoped results. No terminal candidate or entire-B_n no-pair theorem was returned at this pin. No repository-wide gate, freeze, formal build or main promotion is claimed.
