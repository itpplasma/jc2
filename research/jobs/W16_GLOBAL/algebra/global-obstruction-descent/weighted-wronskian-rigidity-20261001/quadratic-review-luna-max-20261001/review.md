# Independent proof audit: quadratic Wronskian constraint

**VERDICT: REPAIR.** The source-derived mechanism and stated quadratic-W conclusion are valid after one omitted coefficient check in the resonant affine case. This is a local proof gap with an exact repair below, not a counterexample to the theorem.

**Reviewed scope.** Actual P,Q in C[x,y], monic in x, degrees n,m >= 3, nonzero constant Jacobian, and deg_x(n P Q_x - m P_x Q)=2. The result is the necessary complete-source normal form and exclusions in `quadratic-wronskian.md`; it is not a JC2 proof or a selector making W quadratic.

**Frozen provenance.** Base commit `59931eba75f7e7ea4071541b0c08499de1d602f3`; candidate SHA-256 `199a400860a93404ba701d15851dc3a51bcad42b41093b5405c762914b425c00`; verifier SHA-256 `335c4c4975a1d5db20927763f7a09eb3a62bb9788cdf1aecd44d7b859d52e7ef`; addition patch SHA-256 `1297b2b8cff71909d9ff22d669a798594ce90062982c4686899655aee35b844d`. The base exists locally and the patch contains the candidate plus verifier. The mathematical-contract and target inputs match the hashes in the packet freeze file.

## Reconstructed argument

Simultaneous depression is valid: the x^(n+m-2) coefficient of W is m A1 - n B1, hence the triangular source change x_old = x - A1(y)/n removes both next coefficients and preserves J, the x-degrees, and the x-degree of W. With depressed outputs, the identities V_x - W_y = (n+m)kappa and E(P)=n kappa P, E(Q)=m kappa Q are correct. Since P_y,Q_y have x-degree at most n-2,m-2, the x^(n+2) and x^(n+1) coefficients of E(P) successively force a'=b'=0 for W=a x^2+b x+c(y). Completing the square and scaling x, followed if needed by x_old=sqrt(t)x, y_old=t y+u, are polynomial source isomorphisms. They give the displayed field while transporting the original eigenvalue cofactors n kappa,m kappa; they do not silently replace the original scalar by the rescaled source Jacobian.

At any zero of the transported field, P=Q=0, and the invertible source Jacobian conjugates dE to diag(n kappa,m kappa). Thus every equilibrium has determinant K=n m kappa^2 != 0, without assuming the Keller map is surjective. If H=d^2+c alpha^2 vanished identically, the graph x=-d/alpha over alpha != 0 would be a curve of equilibria, contradicting that determinant.

For a regular root of H, the constructed equilibrium gives H'=-K alpha, so the root is simple and is a root of G=H'+K alpha. At a vertical root, the two points x=+/-sqrt(-c(beta)) both exist; their determinants force c(beta)!=0, d'(beta)=0, and -2c(beta)alpha'(beta)=K. Therefore H has exactly a double root there, and G'=0 as well. These cases exhaust the roots over C, proving H divides G and then deg H <= deg alpha+1. The residue check is consistent: the residues of alpha/H are -1/K at regular roots and -2/K at vertical roots, summing to -deg(H)/K.

The low-degree exclusions reconstruct. For alpha identically zero, any nonconstant d has a root whose two fiber determinants cannot both equal K; hence d is a nonzero constant, and the polynomial shear reduces the field to translation in x plus lambda eta partial_eta. For constant c, the bound makes d constant and a quadratic shear gives lambda X partial_X + k0 partial_eta. In both zero-free cases, the leading coefficient of an eigenfunction forces its cofactor ratio to lambda to be a nonnegative integer, contradicting n/(n+m), m/(n+m) in (0,1). For nonconstant affine c, the bound forces constant d; the unique equilibrium has linearization with eigenvalues alpha,beta, where {alpha,beta}={n kappa,m kappa}. The stated polynomial shears correctly diagonalize the equal and nonresonant cases, bounding the lower-weight eigenfunction's x-degree by two. In the beta=2 alpha resonance, the displayed shear gives E=alpha X partial_X +(2 alpha eta-X^2) partial_eta.

The degree cancellation is correct: for s=deg c >= 2, deg(c alpha^2)=3s-2, whereas deg H <= s, forcing s even and deg d=3s/2-1. The s=2 coefficient expansion, both divisibility cases, and the individual two-point vertical determinant check are correct; the double-fiber control specifically shows why the log-derivative equation alone is insufficient. For s=4, the normalized quartic and its forced d give exactly the five displayed H coefficients. In the B!=0 case, H has degree four and H|G forces G=0; coefficient comparison leaves only K/lambda^2 in {-4,4,-12}. In the B=0, Delta!=0 case, H has degree three and G=(4K/(lambda Delta))H, yielding K/lambda^2=-3. These all contradict K/lambda^2=nm/(n+m)^2 in (0,1/4]. The remaining B=Delta=0 case is H=0, already excluded.

## First gap and exact repair

The first unsupported implication is in the last sentence of the beta=2 alpha case: absence of a linear eta term in the cofactor-2 alpha eigenfunction alone does not by itself imply its whole gradient vanishes. Write its linear part as a10 X + a01 eta. For

    (E-2 alpha)f = alpha X f_X + (2 alpha eta-X^2) f_eta - 2 alpha f,

the coefficient of X is -alpha a10, so a10=0 since alpha!=0. The coefficient of X^2 is -a01: the diagonal contribution from X^2 is zero, and the only other contribution is -X^2 partial_eta(a01 eta). Thus a01=0 too. The cofactor-2 alpha output has zero differential at the equilibrium, contradicting invertibility of d(P,Q). This closes the resonant case without strengthening hypotheses.

## Scope after repair

With that coefficient check inserted, the asserted result follows, including even s>=6, deg d=3s/2-1, deg H<=s, all-root divisibility, and the vertical-fiber conditions. An immediate extra corollary is that if a residual case has deg H=s, then deg G<=s-1 and H|G force G=0. No argument here excludes all residual even s>=6, forces a quadratic W for an arbitrary Keller pair, bounds deg_x W generally, or proves JC2.

The exact verifier ran successfully under the task's 120-second/1-GiB limits. It checks identities and source controls; it is corroboration, not the universal proof. No candidate or authority file was changed.

Requested invocation provenance: gpt-6-luna, MAX. Serving identity was not independently verified.
