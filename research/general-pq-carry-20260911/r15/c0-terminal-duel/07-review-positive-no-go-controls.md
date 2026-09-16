# Independent review of the positive workers' decisive controls

R15-C0, 2026-09-16. Terminal verdict OPEN.

P1 pin: `4fe5b2462a9d766400a5f3d0e77877c318ced342`, `r15/p1-residue-principalpart/01-original-source-local-cancellation.md`.
P2 pin: `df856e8eb3ae27b839605dacc6be2636b1078859`, `r15/p2-resolved-boundary/04-forced-minimal-resolution-control.md`.
All paths are under `research/general-pq-carry-20260911/`.

## P1 LC: INDEPENDENT PASS / NEGATIVE CONTROL

The exact original-source map is Theta_v(H)=pp_v(H dQ), with delta=J(P,-)/kappa. The identity Theta_v(delta H)=pp_v(dH) follows without any top-weight truncation. Its r-th pole coefficient is (1-r) times the (1-r)-th Laurent coefficient of H. Thus a higher-row selector is not an annihilator of all source columns.

The sequence

    0 -> PP(s) --d--> PP_Omega(s) --Res--> k -> 0

is exact because d(s^-j)=-j*s^(-j-1)ds for every j>=1, and the characteristic-zero coefficients are nonzero. This proof covers all finite principal parts, not just a bounded jet space. The R14 individual-place surjectivity supplies an H in S_k with any prescribed principal part at one place and zero principal parts at the others. Hence the quotient of the entire derivative-column image in the direct sum of differential principal parts is exactly the finite-dimensional vector of INDIVIDUAL residues.

There is no gap in passing from original polynomial columns to S_k for a k-linear functional: S_k is the k-linear span of R after localization in P, delta vanishes on the coefficient field, and a functional vanishing on all delta(R) vanishes on their k-span. The witness from S_k need not be an individual complex-coefficient polynomial; nonvanishing on its linear combination suffices to detect a failure on at least one original column.

At every finite-Q omitted place, Q-Q(v)=s^e, so Theta_v(1)=pp(e*s^(e-1)ds)=0, including e=1. Both the residue and every higher negative source coefficient vanish. This proves the proposed unrestricted higher-jet dual mechanism fails. It does not say every closed differential has a global primitive, nor does it eliminate a genuinely different endpoint-restricted or finite-P global problem.

The rational-mate control passes independently: P=x+x^2*y, Qrat=y/(1+x*y), J=1, but Qrat is not polynomial. With x=s^-1,y=p*s^2-s, its source differential is ds even though x has a pole at s=0. This refutes using poles of x,y as if they were poles of the constant Jacobian source. The curve control with omitted points +1,-1 gives separate residues +1,-1 and vanishing aggregate trace; summing them is information loss.

## P2 forced cluster: INDEPENDENT PASS / NEGATIVE CONTROL

Take the genuine identity Keller frame P=x,Q=y, h=xy-1, e>=1, k>=2, ell=e*k and lambda transcendental over Q. The polynomial

    G=x^e*((y^e*h)^ell+lambda)+h

is reduced: it is primitive and linear in lambda with coprime coefficients, hence irreducible over Q(lambda)[x,y], and characteristic zero preserves reducedness under extension to C. R(w)=w^ell+w+lambda has distinct nonzero roots, since a repeated root would force lambda algebraic over Q.

Starting over x=0,y=infinity, the chosen centers h=x^j*w are genuine successive base points until j=e. At the resulting selected component the literal original chart is

    x=t, y=t^-1+t^(e-1)*w,
    omega=t^(e-1)dt wedge dw,
    G=t^e*(w^ell*(1+t^e*w)^(e*ell)+lambda+w).

Thus a_E=m_E=e, and ell distinct transverse affine zero branches meet E. At w=infinity, substitute t=z*v,w=1/v. The remaining germ is z^e*v^(e-ell) times a unit. Exactly k-1 forced zero/pole basepoint blowups add e to the negative exponent until it becomes zero; every center lies on E. Consequently E^2=-k, its final neighbor is g-horizontal, m_B=0 and a_B=ell-1. The finite-w roots need no further blowup on E. The P2 comparison corner and the other basepoint clusters are disjoint, so resolving them does not change these numbers. This is not a sequence of gratuitous blowups of an already adapted cluster.

The complete identities are e*(-k)+ell=0, sum CS=-ell/e=-k, and e*(-k)+(ell-1)=-1. Thus no lower bound at fixed e follows merely from minimality, reduced d, the A2 boundary lattice, the full index sum or the equality a_E=m_E.

The mapping guard is decisive: E maps to (0,infinity), not to a finite target curve. It is not P-horizontal, gives no finite-Q generic-P puncture, and the identity map has original degree one. Its arbitrary reduced d is not a nonproperness polynomial of the identity. Therefore this is NOT a counterexample to a theorem retaining the actual finite-image attachment requirement. It falsifies only the numerical/minimality shortcut and the converse 'a=m implies finite-image dicritical'.

## Cross-feed and prohibited reopens

P1's all-column local quotient and HC2/X1's compatible arbitrary-depth formal solutions both block attempts to extract a terminal obstruction from fixed local jets alone. They do not supply a polynomial-extension theorem over the finite base. P2's indices likewise do not supply a lower bound without actual finite-image attachment. Any renewed local-jet, scalar-budget, free-minimality or generic saturation lane must identify a genuinely new antecedent overcoming these exact controls.

`check_positive_controls.py` is an independent implementation and exits 0 with 158 exact controls: P1's residue-only local cokernel, original native derivative rows, rationality guard and separate same-value residues; P2's source/corner charts, map determinant, forced exponents, index/adjunction equations and root discriminant. Its finite ranges supplement the preceding unbounded proof reconstruction.

Python 3.13.5 / SymPy 1.14.0. Script SHA256 c4f9767f73ea32e8e5caaad1d1dc1dd977b9a6a771d2ca849305966a03e17976. Full output SHA256 1b340b183f5f9c11272bb46f2c1d58750a20e3996f5a947503063142bbcf0b49. The authors' separate 2495/6897-assertion counts are not claimed as re-executed by this controller. No terminal degree-one producer, project gate or formal build is claimed.
