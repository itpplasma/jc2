# Additional predictions registered before execution

Date: 2026-09-16. Exact arithmetic only. Supplements the original preregistration at cc767ea4ca670894caaeee58267c0b9bf3040454. No computations in this new suite have been executed at this checkpoint.

## Full radial coefficient identity

For d>=2 and f(q,w)=q^d P(q^-1,w/q), put T=q*f^(-1/d), and let q(T,w)=T*zeta+O(T^2), zeta^d=f(0,w). Predict the exact formal change-of-variable identity

    [T^(k-3)] q^(-3) dq/dT = [q^k] f^((k-2)/d).

For a Keller mate Q the corresponding coefficient identity is

    d/dw [T^(d+k-2)] Qhat = (kappa/d) [q^k] f^((k-2)/d).

The test will independently invert explicit low-degree formal series and compare coefficients, rather than merely implementing both sides by the same formula. The k=2 coefficient must be zero. The degree bounds deg_w([q^i]f)<=d-i are required for the later infinity claim, not for the formal change-of-variable identity itself.

## Sparse resonances

When f(0,w)=[w^u(w-1)^v]^M with gcd(u,v)=1, u!=v, N=u+v and d=MN, predict that only indices k=2+ell*N can have a residue obstruction in C(w,zeta), zeta^N=w^u(w-1)^v. Nontrivial characters have zero residues at the two totally ramified points; the degree bounds make the differential regular over w=infinity. If M divides ell, the resonant coefficient vanishes identically by the q-degree bound. Sample checks are not the proof of this all-index assertion.

For f=R^M+q^(d-1), R=w^u(w-1)^v, M>=2, predict that the FIRST possible nonzero resonant coefficient is at

    j=N-2, ell=M*(N-2)-1, k=(N-2)*(d-1),

and equals binomial(j-1/M,j)/R. Its residue at zero is nonzero. All earlier positive resonant coefficients vanish for this example. This is a control of delayed obstruction, not a universal polynomial theorem.

## Full rational controls

Let C=x*(1+x*y), Z=y/(1+x*y). Predict J(C,Z)=1. For coprime r,s>1, the rational pair

    P=C^r, Q=C^s+Z/(r*C^(r-1))

also has J(P,Q)=1, despite nondivisible radial leading degrees 3r,3s. Q is NOT polynomial; its finite pole must be preserved explicitly. Thus even the exact rational/full formal equation does not supply polynomial completion.

These controls are never reported as polynomial Keller counterexamples. Code, exact output, and source hash will be committed after execution. Mathematical claims remain AUTHOR-PROOF pending independent review; no repository-wide gate or independent oracle review is claimed.
