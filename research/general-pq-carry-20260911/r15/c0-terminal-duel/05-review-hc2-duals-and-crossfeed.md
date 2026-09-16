# Independent HC2 certificate review and cross-feed to X1

R15-C0, 2026-09-16. Pin: `c733b8b7e16a0b5d122f58c00891bd4675d518f7`, `r15/hc2-poisson-elimination/01-symbolic-certificates.md` under `research/general-pq-carry-20260911/`.

Verdicts: INDEPENDENT PASS for the fixed-q/fixed-r all-depth dual formulas and formal-lift identities; INDEPENDENT PASS for the homogeneous and a*w+h(q) exclusions at their stated scopes; INDEPENDENT PASS / EXACT COMPUTATION for the complete seven-nonconstant-monomial shared support, uniformly for integer n>=2. The support remains bounded. Terminal verdict OPEN.

## 1. Reconstructed all-depth duals

Write normal monomials q^i*r^j*w^e, e=0,1. Put

    a_j=(-1)^j*(j!)^2/(2j+1)!,
    b_j=(-1/4)^j*(1/n)_j/(1/2+1/n)_j.

The reviewed Lq,Lr vanish unless i=n*j, and take values a_j/2^e and b_j/2^e there. In particular both send 1 to 1.

For a monomial with e=0, {q,-} is j*q^i*r^(j-1)*(2w-1), and {r,-} is -i*q^(i-1)*r^j*(2w-1); each dual cancels because w has half the value of 1. With e=1, monic reduction gives

    {q,q^i*r^j*w}=j*q^i*r^(j-1)*w+(2j+1)*q^(i+n)*r^j,
    {r,q^i*r^j*w}=-i*q^(i-1)*r^j*w-(2i+n)*q^(i+n-1)*r^(j+1).

For Lq the only nontrivial case is i=n(j-1), and cancellation is j*a_(j-1)/2+(2j+1)*a_j=0. For Lr it is i=nj+1, and cancellation is (nj+1)*b_j/2+(2nj+n+2)*b_(j+1)=0. The factorial/rising-factorial formulas satisfy these for ALL indices. At j=0, terms with the formal negative r exponent have coefficient zero and are absent; no boundary case is inverted. Thus the duals kill every polynomial image and prove the unbounded fixed-coordinate exclusions.

For F=h(q), {F,G}={q,h'(q)G}; similarly for r. This gives the claimed polynomial-in-one-coordinate exclusions without pretending that Lq is multiplicative.

## 2. The two workers have exactly the same q-lift

Let c_K=(-1)^K*binom(2K+1,K), and d_K=(-4)^K*(1/2+1/n)_K/(1+1/n)_K. Applying the preceding monomial formulas to HC2's sums gives

    {q,Gq_K}=1+(4K+6)c_K*(q^n*r)^(K+1),
    {r,Gr_K}=1+(4nK+2n+4)d_K*(q^n*r)^(K+1).

The consecutive-coefficient recurrences cancel every intermediate row; only the stated final row remains. The dual evaluations of both tails are exactly -1.

Crucially, with N=K+1, HC2's Gq_K is IDENTICAL to X1's G_N at `af0f0c9ab63836ebe7fc5320d4df21618c7962b8`. This follows from

    (1/2)*(-1)^(K+2)*binom(2K+2,K+1)=c_K.

This is one recurrence obtained in two languages, not two independent routes toward polynomial existence. It verifies their compatibility and supplies an exact cross-worker oracle. In particular Lq is not q-adically continuous: it is nonzero on (q^n*r)^j for arbitrarily large q-adic orders. There is no contradiction between a separating dual on the polynomial ring and a solution in its q-adic completion.

X1 handoff: use the two explicit duals above as proved all-depth identities, not as a numerical conjecture. The exact q-lift agreement confirms that further finite q-thickenings cannot supply the missing polynomial termination. The r-lift and Lr provide the corresponding independent r-Hamiltonian control. Neither dual is a universal annihilator for arbitrary mixed F.

P1/P2 handoff: the surface base coordinate q in this construction must not silently be identified with the target coordinate Q on an original generic P-fibre. For F=q on the surface, localization in q already supplies a primitive; the obstruction is extension over the two components at q=0. The native decoder is a degree-n field map, not an isomorphism of those generic source models. Transfer requires actual source identification and finite-base extension data.

## 3. Complete bounded Pluecker certificate

The shared normal-form support is (1,w,r,rw,q,qw,qr,qrw). Constants do not affect the bracket. On the seven nonconstant monomials use p_ij=A_i B_j-A_j B_i, in the author's lexicographic indexing. Recomputing every monomial bracket yields the stated seven row consequences, with a=p11,b=p12 and

    A=(n+1)/(n-1), B=(n+3)/(n-1), C=2(n+2)/(n-1).

The three actual Pluecker quadrics reduce to E1=-a-A*b-C, E2=B*b, E3=-a^2-a*b-2*a-b. Direct polynomial arithmetic gives

    E3-(a+2-C)E1+[(a+1)-A(a+2-C)]E2/B
      =-12(n+2)/(n-1)^2.

The right side is nonzero for every integer n>=2; all divided constants are nonzero on this domain, and no unknown coefficient is inverted. Thus the full support has no bracket-one pair over C. The proof does not need p18 or assume generic full rank, so it retains the n=2 rank specialization.

The independent implementation uses formal q exponents a+b*n and checks every possible integer n>=2 exponent-collision specialization of the raw rows (there are none for these raw monomial rows). It also re-solves the selected coefficient consequences at n=2,3,4,6. A coefficient-rank specialization at n=2 is distinct from an exponent collision and is not removed. A separate Laurent q,w differentiation implementation checks the monomial brackets.

The certificate uses decomposability, i.e. the single-pair Pluecker equations. Removing them would only ask for a sum of brackets and would not prove the claimed bounded exclusion.

## 4. Additional scopes and duplicates

For F=a*w+h(q), a constant nonzero, hold F fixed in C[q,q^-1,F]. The equation gives G=q^(1-n)/(a(n-1))+H(F), with H polynomial in F. The q pole cannot be cancelled by H(F) in B_n. This argument passes. The homogeneous theorem passes by the shifted-weight equation and endpoint T-divisibility, but is contained in the independently reviewed stronger X1 halfspace theorem. Neither merits reopening a homogeneous-only producer.

## 5. Execution

`python check_hc2_duals.py` exits 0, with 831 exact checks. This includes symbolic all-n row extraction and ideal identity, separate Laurent bracket reconstruction, and finite monomial/dual-tail calibrations. The all-index proofs above establish the unbounded scope; finite tests do not.

Python 3.13.5, SymPy 1.14.0. Script SHA256 427f9b149d36ed48c665a29fe53512b1b66056847b30d26f518793e19b7f6ef8. Output SHA256 30f5a537dcf3e1b3f70e87410f256b093e81c51c8b082ec22252447430322759.

No actual bracket-one candidate, arbitrary mixed-F no-pair theorem, full repository gate or formal build has been verified at this pin. The handoffs are committed controller records, not a claim of direct delivery to an agent process.
