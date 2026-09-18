# R28 integrable systems: an all-order native variational gauge

18 September 2026. **AUTHOR-PROOF**, independent review pending. JC2 **OPEN**.
User-directed integrable-systems checkpoint. This does not replace the concurrent
R27 collision/native-chain work. Checker: `check_all_order_variations.py`.

## CLAIM / WHY IT MATTERS / FIRST UNSUPPORTED STEP / FALSIFIER

**Claim.** For every polynomial Keller pair, every finite-order complete
variational system of each constant linear combination of its two target-lift
fields has an invertible polynomial jet gauge over the original source ring.
The determinant of the order-N gauge is `kappa^binom(N+2,3)`.

**Why it matters.** This gives an exact all-order constraint, and prevents
confusing an assumed mate's local differential-Galois solvability with global
polynomial invertibility. It strengthens the old L9 first-variation diagnostic,
but does NOT prohibit computing variational obstructions from P alone before a
mate is assumed.

**First unsupported step.** A local polynomial jet gauge is not a global
single-valued complete time flow, nor a polynomial inverse. Proving native
polynomiality of a mate or excluding finite-time escape remains necessary.

**Falsifier.** The rational Keller pair in section 4 has a nowhere-zero polynomial
Hamiltonian field, rationally rectified variations, and incomplete trajectories.
It deliberately lacks a polynomial second component.

## 1. The commuting frame in the literal source ring

Let B=C[x,y], F=(P,Q), J(P,Q)=kappa in C*. Define

    D_1=(Q_y partial_x-Q_x partial_y)/kappa,
    D_2=(-P_y partial_x+P_x partial_y)/kappa.

Then D_i(F_j)=delta_ij, [D_1,D_2]=0, and all their coefficients lie in B.
For v=(v_1,v_2) in C^2, let V=v_1 D_1+v_2 D_2; thus V(F)=v.
The functions P,Q have Poisson bracket kappa, not zero; it is their vector
fields that commute. No compact Liouville-Arnold torus is assumed.

Writing E=(dF)^(-1), differentiation of (dF)E=I gives the first-variation
identity

    V(E)=(dV)E,                     det E=1/kappa.

Consequently E along a trajectory is already a fundamental matrix over that
trajectory's native function field. This statement uses no inverse map.

## 2. All finite orders, without solving a recurrence

Let xi=(xi_1,xi_2) and work in B[xi]/(xi)^(N+1). On its augmentation ideal use
all monomials of total degrees 1 through N as a basis; its rank is N(N+3)/2.
The complete variational connection is

    nabla = V_z + (V(z+xi)-V(z)).partial_xi.

Define eta=F(z+xi)-F(z). The chain rule gives the exact untruncated identity

    nabla eta = v-v = 0.

Therefore the monomials eta^alpha, 1<=|alpha|<=N, are horizontal after
truncation. Their coefficient matrix T_N in the native xi-monomial basis has
entries in B. It is block triangular by degree, with diagonal blocks the
symmetric powers Sym^j(dF). For a 2 by 2 matrix M,

    det Sym^j(M)=(det M)^(j(j+1)/2).

The exponent sums to

    sum_(j=1)^N j(j+1)/2=binom(N+2,3),

so det T_N=kappa^binom(N+2,3), a unit of B. The adjugate formula gives
T_N^(-1) over B itself. This proves an invertible horizontal jet gauge at
EVERY finite order, uniformly in the degrees of P,Q.

This is the usual linear complete-jet representation of the higher variational
hierarchy, not a claim that the nonlinear time flow is globally polynomial.
After restriction to a solution curve the associated Picard-Vessiot extension
is trivial over its native solution field (with its constants fixed). This is
NOT the target field C(P,Q), and is NOT the splitting field of an inverse-time
polynomial. Keeping those fields distinct is essential.

## 3. What the theorem does and does not retire

A nontrivial variational group computed from a proposed P alone may still
exclude a mate. What is unavailable is a contradiction obtained merely by
examining the variations after a Keller pair is assumed and hoping that a
higher order creates a new group obstruction: the displayed polynomial gauge
already supplies every order. Any successful such argument must introduce a
separate P-only/native constraint incompatible with this necessary gauge.

In particular the theorem does not establish semicompleteness, global
single-valuedness, finite generation of a native derivative module, or any
nilpotence of D_i. Taylor coefficients D_1^a D_2^b(x,y) are polynomial, but their
series need not be shown to terminate by this argument.

## 4. An exact global-escape control

Put h=xy and take

    P=x+x^3 y^2=x(1+h^2),
    Q=h/P=y/(1+x^2y^2).

Direct native differentiation gives J(P,Q)=1. P has no affine critical point:
P_y=2x^3y=0 forces x=0 or y=0, on either of which P_x=1.
The field D_2=J(P,-) is polynomial, and D_2 h=P. On P=p!=0 its trajectory is

    h(t)=h_0+p t,
    x(t)=p/(1+(h_0+p t)^2),
    y(t)=(h_0+p t)(1+(h_0+p t)^2)/p.

These identities solve the native ODE exactly, but x has finite-time poles.
The missing premise is Q in B: Q has poles on the components h=+i and h=-i of
P=0. Variational gauges here lie in the corresponding localization, not in B.
This is a standing rational-mate family/control, not a new no-mate sector.

## 5. Verification and provenance

The checker uses direct polynomial differentiation AND an independently
assembled finite connection matrix through orders 1,2,3 on three explicit
Keller maps, including a nonlinear composed-shear map with kappa=2. It checks
the jet determinant at three exact source points, the matrix inverse, the
first variation, and the rational escape trajectory. Local replay: 492 exact
assertions PASS. The all-order quantifier is established by section 2's proof,
not by extrapolating the finite replay.

Published context (primary abstracts checked 18 September 2026): Acosta-Humanez,
Lazaro, Morales-Ruiz and Pantazi, arXiv:1707.04446, study variational conditions
for rational first integrals. Adamus, Crespo and Hajto, arXiv:1901.01566v3, give
an invertibility equivalence involving a differential-ring homomorphism. Neither
abstract is imported as a completeness theorem. No worldwide novelty claim is
made for jet functoriality or local rectification.

Repository-level gate and independent review are separate from the reported
local replay. No such review or full-gate pass is claimed by this checkpoint.
