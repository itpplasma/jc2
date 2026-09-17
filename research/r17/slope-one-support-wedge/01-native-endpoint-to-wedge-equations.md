# Native endpoint equations on the entire allowed wedge

17 September 2026. Checkpoint 2. AUTHOR-PROOF for the displayed coefficient identities; independent review pending. Terminal verdict: OPEN. These are native identities, not a finite-support extrapolation. The exclusion proof is in the next checkpoint.

Normalize beta by the legal scalar target operation. Set

    a=rd, b=sd, N=a+b, d=v-u>0,
    p=sum p_i(z)t^i, q=sum q_i(z)t^i,
    p_0=C^r, q_0=C^s, deg C=u.

Use t=1/y, z=xy only in the original rational function field; this is not a polynomial source automorphism.

## 1. Complete native coefficient window

A coefficient c_ij t^i z^j of p is the original monomial c_ij x^j y^(a+j-i). The face condition, original polynomiality and rectangle give exactly

    0<=i<=rv, max(0,i-a)<=j<=ru.                    (1)

For q the interval is

    0<=i<=sv, max(0,i-b)<=j<=su.                    (2)

Thus p_i has degree at most ru and is divisible by z^max(0,i-a); q_i has degree at most su and is divisible by z^max(0,i-b). An empty interval means the coefficient is zero. These lower bounds are valuations at ZERO, not at an arbitrary nonzero root alpha of C. No degree or valuation bound at alpha!=0 is inferred from them.

Direct differentiation, retaining the canonical density dx wedge dy=t^(-1)dt wedge dz, gives

    E=(a p-t p_t)q_z-p_z(b q-t q_t),
    J_(x,y)(P,Q)=-t^(-N)E.                          (3)

In particular the complete Keller equation is E=-kappa t^N, with the MINUS sign and endpoint N, not N-1. For every native index,

    E_n(z)=sum_(i+j=n) [(a-i)p_i q_j'-(b-j)p_i' q_j]. (4)

The full finite system is

    E_n=-kappa*delta_(n,N), 0<=n<=M,
    M=deg_t(p)+deg_t(q)<=(r+s)v.                    (5)

Each E_n has z-degree at most D=(r+s)u-1. Equations with empty sums are zero; no endpoint coefficient is assumed to lie outside the p or q row cap. In particular N may be smaller OR larger than sv. When n>N, original polynomiality additionally makes E_n divisible by z^(n-N). Equivalently all resulting original Jacobian monomials have nonnegative exponents.

## 2. Fractional power and raw discrepancy entirely in native p_i

Let H=p/C^r=1+sum_(i>=1) A_i t^i, A_i=p_i/C^r. For every rational lambda define the FINITE partition polynomial

    B_n(lambda)=sum_(sum i e_i=n)
       (lambda)_(falling,sum e_i) / product(e_i!)
       * product_i A_i^(e_i).                      (6)

Here e_i>=0, 1<=i<=min(n,rv), and B_0=1. Thus B_n(lambda)=[t^n]H^lambda. This formula includes all mixed partitions and all native zero-coefficient strata.

The raw coefficient at every order is exactly

    R_n=[t^n](q-p^(s/r))=q_n-C^s B_n(s/r).          (7)

For example

    R_1=q_1-(s/r)C^(s-r)p_1,
    R_2=q_2-(s/r)C^(s-r)p_2
                -s(s-r)/(2r^2) C^(s-2r)p_1^2,
    R_3=q_3-(s/r)C^(s-r)p_3
                -s(s-r)/r^2 C^(s-2r)p_1 p_2
                -s(s-r)(s-2r)/(6r^3) C^(s-3r)p_1^3.

Equation (6), rather than these three illustrative rows, is used through N and the whole finite window M.

## 3. Exact triangular conversion: no corrected pole is declared native

The inherited whole generating identity is equivalent to

    q=p^(s/r)+sum_(j>=1) T_j t^j H^lambda_j,
    lambda_j=(b-j)/a.                               (8)

Therefore every corrected coefficient is the explicit triangular expression

    T_n=q_n-C^s B_n(s/r)
            -sum_(j=1)^(n-1) T_j B_(n-j)(lambda_j). (9)

Repeated substitution of (9), using the finite partitions (6), expresses T_n only in p_1,...,p_n,q_1,...,q_n and C. This is a finite recursion, not an assumption that any rational denominator cancels. In particular

    W=C^r*(q_N-C^s B_N(s/r)
            -sum_(j=1)^(N-1) T_j B_(N-j)(lambda_j)). (10)

On the full pre-endpoint native equations the existing generating theorem gives

    d C T_j'-(sd-j)C'T_j=0, j<N,
    rd*(C^r T_N)'=-kappa.                           (11)

Thus W=-kappa z/(rd)+c. A nonzero homogeneous channel is

    T_j=gamma_j C^(s-j/d), gamma_j in C.

It is allowed only when this expression is rational; at every root of C of multiplicity m this requires jm/d to be integral. The zero channel is always allowed. All such channels must be retained in (9)--(10).

Equivalently, choosing consistent rational powers on the allowed strata and writing gamma_0=1,

    q=sum_(j=0)^(N-1) gamma_j t^j p^((b-j)/a)
                           +t^N W/p+O(t^(N+1)).    (12)

For n<N, coefficient n is the sum over 0<=j<=n of gamma_j times [t^(n-j)]p^((b-j)/a), with (6) giving each coefficient. At n=N one adds W/C^r. Formula (12) does NOT say that q-p^(s/r) has all its earlier coefficients zero. The lower gamma_j are exactly the channels omitted by that shortcut.

## 4. A native endpoint flux identity, with its exact limitation

Putting i+j=N in (4) gives b-j=-(a-i), hence

    E_N=S'(z), S=sum_(i+j=N)(a-i)p_i q_j.           (13)

By (1)--(2), p_i q_(N-i) is divisible by z^|a-i|. The term i=a has zero multiplier. Therefore S(0)=0, and E_N=-kappa implies

    sum_(i+j=N)(a-i)p_i q_j=-kappa z.               (14)

This is an original coefficient identity, not W itself. It is not a contradiction alone: allowed native products can have a linear z-term. All earlier equations must still enter. In particular the forced affine numerator may not be treated as an uncancellable single monomial without accounting for those equations.

## 5. Support-dependent terminal functional to test

For an ACTUAL branch of p(t,z)-c t^a=0 through a nonzero root alpha of C, write

    t=tau^e, z=Z(tau), Z(0)=alpha.

The candidate functional on the complete native window is

    L(E)=sum_(n=0)^N sum_(j=0)^D
       [t^n z^j]E /(j+1)
       * [tau^(e(N-n))] Z(tau)^(j+1).              (15)

Only the finite jet of Z through eN is used. It depends on the full polynomial p, the selected original fibre/branch and the support bounds; it is not a function of C alone. All n>N rows receive weight zero for a proved signed-degree reason to be supplied in checkpoint 3, not because corrected series terminate.

The discriminating predictions are L(E)=0 for EVERY q satisfying the ORIGINAL q-wedge, whereas L(-kappa t^N)=-kappa alpha!=0. The proof must establish the actual branch and exact polynomial primitive from both original components. If it succeeds, the complete native equations through the support-dependent endpoint N already contradict the two wedges; later rows cannot repair that contradiction. This is not a fixed-depth prefix theorem.

No slope-one exclusion is inferred from (10), (11) or (14) alone in this checkpoint. The existing polynomial-Q/forbidden-P control remains intact, and all-r control 14 from the primary branch will be checked as a rational, not polynomial, pair.

OPEN
