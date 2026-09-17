# Finite-coordinate Pluecker certificates cannot close the producer

Date: 2026-09-16. Continuation of a39c3ad685426d581eb3fe31d63bca00b6ee1621.
Status: proved algebraically below; not a JC2 proof or a producer exclusion.

Let B=C[q,w,r]/(q^2 r-w(w-1)), V=B/C, and beta:Lambda^2 V -> B be beta([f] wedge [g])={f,g}. Give q,w,r weights 1,0,-2. Use the normal-form basis [q^a r^b w^epsilon], epsilon in {0,1}, excluding the constant. For a finite subset S of this basis, let pi_S:V -> span(S) be the coefficient projection.

## Theorem: exact linear solutions pass every finite-coordinate Pluecker test

For every finite S there exists xi in Lambda^2 V such that beta(xi)=1 and (Lambda^2 pi_S)(xi) is decomposable or zero. The same xi passes every Pluecker equation supported in S. In particular there is no finite-coordinate functional Psi:Lambda^4 V -> C whose value Psi(xi wedge xi) is a fixed nonzero constant on the affine space beta^(-1)(1).

Here finite-coordinate means Psi is zero on all basis four-vectors except a finite set. The theorem does NOT rule out functionals with infinitely many nonzero basis coefficients, nor support bounds proved by a separate global argument.

PROOF. Put z=2w-1. For N>=1 define

    G_N=(z/2) sum_(k=1)^N (-1)^(k+1) binom(2k,k) q^(2k-2) r^k,
    c_N=(-1)^(N+1)(2N+1)binom(2N,N),
    h_N=c_N q^(2N)r^N.

The exact recurrence from the preceding packet gives

    {q,G_N}=1+h_N.

For any weight-zero h define the two-vector

    sigma(h)=-2[hzr] wedge [q]-[hqz] wedge [r]+4[hqr] wedge [w].

Directly, or by the proved Euler splitting, beta(sigma(h))=h. Consequently

    xi_N=[q] wedge [G_N]-sigma(h_N)

satisfies beta(xi_N)=1 EXACTLY, without truncation.

Every wedge term of sigma(h_N) has one factor among h_N z r, h_N q z, h_N q r. In their normal-form expansions all monomials have total normal degree a+b+epsilon >=3N+1. For S contained in total normal degree <=M, choose 3N+1>M. Then

    (Lambda^2 pi_S)(xi_N)=pi_S([q]) wedge pi_S([G_N]).

This is decomposable or zero, proving the first assertion. If Psi has finite coordinate support, enlarge S to contain every basis vector appearing in that support. The displayed identity implies Psi(xi_N wedge xi_N)=0, proving the second assertion. QED.

## The previously suggested quadratic separator is therefore impossible

One suggested route was a finite-coordinate Psi with

    Psi(xi_0 wedge xi_0)!=0,
    Psi(xi_0 wedge K)=0,
    Psi(K_1 wedge K_2)=0 for all K,K_1,K_2 in ker(beta),

where xi_0=[q] wedge [(2w-1)r]-6[w] wedge [qr]. These identities would make Psi(xi wedge xi) a nonzero constant on beta^(-1)(1). The theorem rules this out for EVERY finite-coordinate Psi. This route must not be represented as an available all-support certificate search.

More generally, no contradiction involving the exact linear equation beta(xi)=1 and only finitely many basis-coordinate Pluecker equations exists: xi_N is an explicit exact witness satisfying that finite set. This does not produce a finite-support solution of ALL Pluecker equations. The correcting terms escape to higher basis coordinates as N increases.

## Scope and self-audit

1. xi_N is finite-support for each N; no infinite tensor is called polynomial.
2. beta(xi_N)=1 is exact, not a finite-prefix identity.
3. Only the projection of xi_N is decomposable. xi_N itself is not asserted decomposable.
4. The normal-form basis uses w exponent at most one. Thus the high-coordinate estimate does not overlook reduction of w^2.
5. This is a no-go theorem for a proposed method, not evidence for either truth or falsity of JC2.

Exact SymPy replay checked the bracket correction and all total-normal-degree windows M<=3N for N=1,...,8 (116 windows). The displayed proof, not these checks, covers every N and every finite coordinate set.
