# The terminal power cover retains degree and affine ramification

2026-09-16. **AUTHOR PROOF; independent review pending.**
Companion to note 02. These are necessary consequences of a hypothetical complete terminal state, not a proof that the state exists or is impossible. Rational globalization remains OPEN.

## 1. Passport from the exact Wronskian

Use note 02, with deg h=mE, deg k=nE, E>=1, and c=H/D. These degrees follow from cancellation of the leading term in

    n*h'*k-m*h*k'=-c*kappa != 0.                       (1)

The polynomials h,k are coprime and squarefree: a common root, or a multiple root of either, would make (1) vanish there. Set

    psi=k^m/h^n, N=mnE, rho=(m+n)E-1,
    Lambda=(lc(k))^m/(lc(h))^n.

Then

    psi'/psi=c*kappa/(h*k).                            (2)

All finite ramification is over 0 and infinity: the roots of k have index m and those of h have index n. At z=infinity, integration of the nonzero leading term in (2) gives

    psi-Lambda = C*z^-rho + higher inverse powers,
    C != 0.                                           (3)

Thus z=infinity has index rho over Lambda. The other points over Lambda are exactly

    I=N-rho=(mn-m-n)E+1 > 0

finite simple points. In particular the fibre over Lambda has one ramified point and at least one unramified point. This is the mixed fibre used by Sol's no-global theorem. It is not a generic-root assumption: all assertions follow from the nonzero Wronskian on each actual fibre.

## 2. Generation and the cyclic subgroup bound

Choose a,b with am+bn=1 and let R0=h^a k^b.

**Lemma 2.1.** C(psi,R0)=C(z).

**Proof.** The inverse monomial identities are

    h=R0^m*psi^-b, k=R0^n*psi^a.

It suffices to prove C(h,k)=C(z). The differential identity

    -c*kappa*dz = n*k*dh-m*h*dk

holds in every algebraic extension of C(z). An embedding of C(z) fixing h and k therefore sends z to z+gamma with gamma in C: the difference has zero differential in characteristic zero. A nonconstant polynomial h cannot have a nonzero additive period, so gamma=0. A finite separable extension has as many embeddings as its degree; hence the degree is one. QED.

Fix any integer q>=1 and put

    K_q=C(psi,R0^q), d_q=[C(z):K_q], e_q=[K_q:C(psi)].

**Theorem 2.2 (uniform power-cover bound).** One has

    d_q divides q,
    d_q=1 OR d_q divides m OR d_q divides n,
    d_q divides rho,
    e_q=N/d_q >= mE >= 2.                              (4)

The unique point of K_q below z=infinity has ramification index

    rho/d_q > 1                                       (5)

over psi=Lambda.

**Proof.** By Lemma 2.1, C(z)=K_q(R0). Since C contains all q-th roots of unity, this is a splitting field of T^q-R0^q. Its Galois group embeds in the cyclic group of q-th roots of unity. Thus it is cyclic of order d_q dividing q.

Every group element fixes psi. It must fix z=infinity, the unique ramified point of the mixed fibre above Lambda. A finite subgroup of Aut_C C(z) fixing infinity acts affinely on z. Averaging the orbit of any finite point supplies a common finite fixed point z0; after translating it to zero, the group acts by multiplication by d_q-th roots of unity.

If d_q>1, invariance of psi implies that its local degree at z0 is divisible by d_q. The only finite ramified points of psi are the roots of h and k, of respective indices n and m. Hence d_q divides n or m. In particular d_q<=n.

The quotient C(z)/K_q is totally ramified of index d_q at infinity. Multiplicativity of indices in the tower gives rho=d_q*e_infinity(K_q/C(psi)). This proves (5), because rho=(m+n)E-1>n>=d_q. Finally N=d_q*e_q and d_q<=n prove the degree bound in (4). QED.

This is stronger than the bound e_q>=N/q: it remains nontrivial for arbitrarily large powers q. It also prevents a false strengthening. A power of R0 need NOT generate all of C(z). For h=z^2+2,k=z^3+3z and q=2,

    C(psi,R0^2)=C(z^2), d_q=2, e_q=3,

because R0^2/psi=z^2+2. No proof may replace e_q by N unconditionally.

## 3. Consequence for the normalized eigenfunction

In note 02 take q=H0 and let Phi be the unique V-constant lift of R0^H0. Under the exact closed-constant-field input L^V=C(zeta), Lemma 4.1 of note 02 gives

    [L(Phi):L]=e_(H0) >= mE,
    e_(H0) divides [L(Yhat):L] <= D0*e_(H0).            (6)

Thus the finite algebraization is not merely of unspecified positive degree. A terminal normalized eigenfunction in such a state necessarily carries at least mE sheets in this auxiliary extension. This is a necessary-condition theorem, not a counterexample to the requested complete-source implication: proving rationality from the remaining full source constraints would contradict (6) and eliminate the state.

## 4. The obstruction is a finite AFFINE branch divisor

Here the original polynomial source hypothesis and the full Keller equation give an additional exact conclusion.

Let

    Delta=Q0^m-Lambda*P0^n in A=C[x,y],
    E_aux=L(Phi).

**Theorem 4.1.** For every irreducible component D0 of Delta=0, the finite normalization of Spec A in E_aux has a prime above the generic point of D0 with ramification index rho/d_(H0)>1.

**Proof.** Delta is nonconstant, since

    J(P0,Delta)=m*Q0^(m-1)*kappa != 0.

The Keller equation implies that P0,Q0 are coprime. No irreducible component of Delta is contained in P0 Q0=0. At the generic point of any such component the same Jacobian identity is nonzero, because Q0 is a unit there. Therefore Delta is reduced along the component, and

    s=zeta-Lambda=Delta/P0^n

has valuation exactly one in its source DVR.

By (5), the curve extension K_(H0)/C(psi) has a point above Lambda with ramification e=rho/d_(H0)>1. Its completed local field is C((v)); after absorbing a unit by a characteristic-zero root, the base parameter is s=v^e. Tensoring with the completed source DVR field k(D0)((s)) produces the field k(D0)((v)), of ramification e: v^e-s is Eisenstein. This is a factor of the completed base change. The irreducibility lemma in note 02 identifies the global base change with the field E_aux, so that factor corresponds to a prime of its normalization above D0. QED.

The corresponding tame different exponent is e-1>0. This is the different of the NEW extension E_aux/L. It is NOT a claim that the original Keller extension L/C(P0,Q0) ramifies in affine space. Confusing those two extensions would create a false JC2 proof.

The theorem shows why checking regular singularity only in the radial direction is insufficient. The extra finite constant cover has genuine transverse monodromy on the affine binomial divisor. The full constant Jacobian makes that divisor reduced; it does not cancel the ramification of the auxiliary cover.

## 5. A weaker scalar bridge would already suffice

Let

    W=-b*P0*partial_P+a*Q0*partial_Q.

Then [V,W]=0, W(r)=0, W(zeta)=zeta. Put

    ghat=W(Yhat)/Yhat.

It is a V-constant. Using Phi=Yhat^D0*r^H0 and the exact terminal leading action of W gives

    res(ghat)=g0(z)=(a*h'*k+b*h*k')/kappa.              (7)

This is a nonconstant polynomial of degree rho: its leading coefficient is E*lc(h)*lc(k)/kappa.

**Lemma 5.1.** C(psi) intersect C[z]=C.

**Proof.** A pole of a nonconstant rational function f on P1 has a preimage under psi at a finite z: when the pole value is not Lambda all its preimages are finite, and when it is Lambda the mixed fibre has finite simple preimages. Hence f(psi) cannot be a polynomial in z. QED.

Under L^V=C(zeta), (7) and Lemma 5.1 imply

    ghat notin L.                                     (8)

Consequently it would already be sufficient to prove, from the COMPLETE marked system, that this one angular logarithmic derivative is rational. That is weaker than globalizing Yhat itself. It is not supplied by the Euler/moment tautology in R11 core 06a.

For clarity, the available rational source expression g_raw=W(y)/y is NOT ghat. From (V+c)y=-cK and [V,W]=0 one obtains exactly

    V(g_raw)=-c*W(K/y).                                (9)

The right side has not been proved zero. Replacing ghat by g_raw without killing this defect would be another unsupported descent step.

## 6. Remaining producer

The source algebra admits the explicit finite cover above, but a finite cover is not a rational section. To finish this route one must use the complete H6/U1 marks to force a global section, an everywhere regular full-frame lattice, a global finite-pole approximation bound, or the weaker rational scalar in section 5. None is proved by (4)--(9).

The exact affine branch calculation makes the finite-lattice target testable: a lattice stable under BOTH source coordinate derivations cannot tolerate this transverse fractional valuation. A lattice stable only under V can tolerate it, since V(zeta)=0. Note 05 gives the precise sufficient repair and identifies the missing production step.
