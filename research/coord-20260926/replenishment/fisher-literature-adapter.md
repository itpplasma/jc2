# Sextic Euler field: literature scope and independent algebraic audit

AUTHOR AUDIT, 26 September 2026. No Luna review or project promotion implied.
Outcome: the elementary weighted proof closes the normalized field obstruction
without a traveling-wave theorem. The remaining project dependency is the
actual-pair-to-sextic-field derivation in `euler-jumpstart.md`.

## Primary-source scope

Gasull–Giacomini, [arXiv:1305.2775v1](https://arxiv.org/pdf/1305.2775v1),
13 May 2013: read printed pages 7–8, 10–14 (definitions, statements and proofs).
Theorem 1.2, p.5, concerns algebraic traveling waves. Theorem 3.1, p.7,
concerns irreducible invariant curves **through the origin**, for system (8)
with real speed c>=2. Section 2, p.7, uses irreducibility over C[x,y], so the
algebraic result is not merely a classification of real heteroclinic orbits.
It is not stated as an unrestricted classification of every invariant curve.

Propositions 4.2–4.3, pp.10–13, give a constant cofactor k0 and formulas
leading to 5k0+6mc=0 on p.14, before the origin hypothesis is used. Thus k0
is nonzero for m>=1,c>=2. Evaluation at the equilibrium forces any such
curve through the origin. This supplies the missing implication to the
stated theorem; the complete proof still uses the saddle lemma, Proposition
4.4. Beware notation: n in (14)–(23) is degree in y, not total degree;
the displayed invariant curve itself has total degree three.

[Ablowitz–Zeppetella 1979](https://doi.org/10.1007/BF02462380) is background;
the DOI fetch failed, and no theorem from that unread paper is imported.

The exact v1 PDF was absent locally and is now saved at
`literature/gasull-giacomini-2013-explicit-traveling-waves-v1.pdf`.
SHA256: `4b53e62c770b54f4bd01326be0e71dbd8990c72be6c846a884c14a54297df5a2`.
The preceding literature bridge is unnecessary for the proof below.

## Exact Fisher adapter

For the normalized sextic field of `euler-jumpstart.md`, use

    b=3x^4/8-x^3+3x^2/2-x+1,
    U=3x^6 t/8+b,
    D=U partial_x+[-9x^5 t^2/8+(5-b')t-3x/8+1] partial_t.

In its rational function field set

    r=1+x^(-2), p=-2U/x^3, w=p-2r.

Direct differentiation gives

    Dr=p, Dp=5p-6r+6r^2,
    Dr=2r+w, Dw=3w+6r^2.

To obtain paper (8), set X=1-r, Y=-p/sqrt(6), and
partial_s=-D/sqrt(6). Then X'=-Y,
Y'=-X-(5/sqrt(6))Y+X^2. This is a nonzero constant time rescaling,
so invariant curves and rational first integrals are unchanged. The paper's
curve pulls back to H/6, where H=w^2-4r^3, and DH=6H.
None of these rational substitutions is asserted to be a polynomial source
automorphism or to preserve the original chart intersection.

## Independent all-degree classification over C

Put R=C[r,w] with weights wt(r)=2, wt(w)=3. Write

    D=E+delta,
    E=2r partial_r+3w partial_w,
    delta=w partial_r+6r^2 partial_w, H=w^2-4r^3.

E preserves weight; delta raises it by one. If a nonzero polynomial f
satisfies Df=Kf with polynomial K, weighted degree gives wt(K)<=1
unless Df=0, in which case K=0. No nonconstant polynomial has weight<=1.
Thus every polynomial Darboux cofactor is a scalar k in C.

There is a unique free-module decomposition

    R=C[r,H] direct-sum w C[r,H].

For g=A(r,H)+wB(r,H), with derivatives holding H fixed,

    delta(g)=w A_r+(H+4r^3)B_r+6r^2 B.                  (1)

If B is nonzero of r-degree d over C[H], the non-w part in (1) has
r-degree d+2 and leading coefficient (4d+6)lc_r(B), which is nonzero.
Consequently

    ker(delta)=C[H],  image(delta) intersect C[H]={0}.   (2)

Both claims include arbitrary H-polynomial coefficients. There is no
finite-degree cutoff or assumption about a real orbit.

Let f_N be the highest weighted-homogeneous part of a polynomial eigenfunction
Df=kf. The weight N+1 equation gives delta(f_N)=0; hence
f_N=cH^n and N=6n. The weight N equation is

    delta(f_(N-1))=(k-N)f_N.

By (2), k=N. Since D(H^n)=6nH^n, subtract cH^n. A nonzero remainder
would have smaller highest weight but the same eigenvalue; repeating the
preceding two equations would force that smaller weight to equal 6n.
This contradiction proves the complete classification

    Df=kf, f nonzero polynomial  <=>  f=cH^n, k=6n,
    c in C*, n a nonnegative integer.                  (3)

For a rational first integral A/B in lowest terms, the equality
B DA-A DB=0 makes A and B polynomial Darboux factors with the same
cofactor. Equation (3) makes them scalar powers of H of equal exponent.
Therefore

    C(r,w)^D=C.                                       (4)

This independently proves the needed complex classification and constant-field
statement. It does not depend on the published through-origin theorem.

## Finite algebraic extension and original polynomial eigenspaces

Let K=C(r,p)=C(r,w), L=C(x,t). The displayed substitutions identify K
with a subfield of L, and

    x^2=1/(r-1),
    t=(-p x^3/2-b(x))/((3/8)x^6).

Thus L=K(x) is finite algebraic over K; r,p are algebraically independent
because r depends nontrivially on x and p is affine in t with nonzero slope.
The actual derivation D on L restricts to the displayed derivation on K.

If z in L satisfies Dz=0, differentiate its monic minimal polynomial over K.
The resulting polynomial vanishing at z has smaller degree, so every
coefficient of the minimal polynomial is D-constant. By (4) they lie in C.
Since C is algebraically closed, z lies in C. Hence L^D=C. This is the
needed finite-extension argument; no claim about preservation of polynomial
rings under the rational substitution is used.

The pullback of H is, in fact, the following nonzero polynomial:

    Htilde=9x^6 t^2/16+9x^4 t/8+9x^2 t/2+3t+9x^2/16+1/2.

It obeys D Htilde=6Htilde. For any rational eigenfunction f of weight six,
D(f/Htilde)=0; therefore f is a scalar multiple of Htilde. In particular

    {f in C[x,t]: Df=6f}=C Htilde.

This proves dimension exactly one, not merely an upper bound, on the
original polynomial ring after the finite field-extension argument.

Finally, a pair DP=2P,DQ=3Q with nonzero constant Jacobian would make
P^3/Q^2 a rational first integral in L. It cannot be constant: the relation
P^3=cQ^2 forces dP wedge dQ=0. This contradicts L^D=C. Exchanging weights
two and three gives the same contradiction. Thus the normalized sextic
field has no such polynomial eigenpair, even before imposing chart membership.

## Checks, scope and next action

A bounded exact SymPy check independently verified Dr=p, the equation for Dp,
DHtilde=6Htilde, polynomiality of Htilde, and rejection of cofactor five.
The universal statements are the algebraic proofs (1)–(4), not these checks.

No gap was found in the weighted proof or finite-extension step. For project
integration, independently review the same-source derivation of the complete
sextic residual family, the nonzero parameter normalization, and preservation
of the actual P,Q eigenweights/Jacobian. The shifted original chart must stay
as specified in `euler-jumpstart.md`; no unproved standard-chart replacement
is needed or allowed. This audit excludes a necessary field profile. It does
not independently prove the original source adapter, unrestricted W16, or JC2.
