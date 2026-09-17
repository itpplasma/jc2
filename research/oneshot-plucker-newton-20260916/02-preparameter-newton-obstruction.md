# A pre-parameter Newton obstruction on the actual B_n producer

16 September 2026. PROVED-HERE with the stated external theorem; independent review pending. All n>=2, arbitrary finite support. This is a forbidden-face theorem, not a reduction of every possible face to this case.

## Statement

Let B_n=C[q,w,r]/(q^n r-w(w-1)), with {q,w}=q^n and its induced regular Poisson bracket. Suppose F,G in B_n satisfy {F,G}=kappa in C*. If the maximal q-weight of F is b>0, write

    u=1/q, r=u^n w(w-1), A(u,w)=u^b F in C[u,w].

There cannot exist positive integers e,delta and an integer N<be, a complex alpha, and a nonzero complex Z0 such that

    H(tau,Z,p)=tau^(-N)[A(tau^e,alpha+tau^delta Z)-p tau^(be)]

is a polynomial in C[tau,Z,p], its initial polynomial Phi(Z)=H(0,Z,p) is independent of p, and Phi(Z0)=0, Phi'(Z0)!=0.

No assumption that x, u, or tau is a primitive uniformizer is made. These are actual substitutions into the original surface function field, not polynomial source automorphisms.

## Proof: the exact differential order

In the q-infinity chart the full bracket identity is

    J_(u,w)(F,G)=-kappa u^(n-2).

On F=p, direct restriction therefore gives

    dG=kappa u^(b+n-2) du/A_w.

The simple constant root supplies a unique formal series Z(tau,p) in C[p][[tau]], Z(0,p)=Z0. At each coefficient the implicit recursion divides only by the nonzero complex number Phi'(Z0); every coefficient is polynomial in p. For every fixed p0 the analytic implicit function theorem realizes this series as a convergent germ. Differentiating the literal substituted equation gives

    ord_tau A_w=N-delta,
    ord_tau(dG)=e(b+n-1)-N+delta-1.

The latter is positive: be-N>=1, e(n-1)>=1 and delta-1>=0. Its leading coefficient is nonzero. In particular this is not an estimate that suppresses cancellation in A_w.

Every actual G in B_n is a FINITE Laurent polynomial in q with polynomial w-coefficients. Substitution consequently lies in C[p]((tau)) with bounded negative exponents. A nonzero negative term would differentiate to a nonzero negative differential term in characteristic zero. Since dG is regular, G has no such terms. Its constant coefficient is g0(p) in C[p]. Only finitely many coefficients of the implicit series are needed to calculate this coefficient, so there is no completion-to-polynomial inference.

## Proof: an actual polynomial-plane escaping family

Use the literal polynomial map from the independent boundary packet:

    s=1+xy^n,
    q=ys, w=1-s^n,
    r=sum_(j=1)^n binom(n,j) x^j y^(n(j-1)).

It satisfies the surface relation and all three native Jacobian identities

    J(q,w)=n q^n, J(q,r)=n(2w-1), J(w,r)=n^2 q^(n-1)r.

Thus (F composed phi_n,G composed phi_n) is a polynomial-plane Keller map with Jacobian n*kappa. On q!=0,w!=1 its inverse branches are explicitly

    s^n=1-w, y=q/s, x=(s-1)/y^n.

For every fixed p0 the constructed branch has q=tau^-e and w=alpha+tau^delta Z(tau,p0). If alpha=1, the nonzero Z0 still guarantees w!=1 on a sufficiently small punctured disk. Choose an nth-root branch after a finite reparametrization if necessary. The variable s stays bounded and y=q/s goes to infinity. Thus these are actual escaping plane points, with target tending to (p0,g0(p0)).

The entire closed polynomial graph Gamma={(p,g0(p)):p in C} is contained in the nonproper-value set of this particular polynomial-plane map. That set is either empty or an algebraic curve, so the irreducible closed graph is a component. It is isomorphic to A1.

## Exact external theorem and checked hypotheses

Nguyen Van Chau, 'Plane Jacobian conjecture for simple polynomials', arXiv:0711.3894v1, Theorem 4, printed page 3: a polynomial map C^2 -> C^2 whose nonproper-value set contains an irreducible component isomorphic to the affine line must have a singular point. Primary PDF https://arxiv.org/pdf/0711.3894 was read, and Theorem 4 visually checked on PDF page index 2. The preceding page supplies the algebraic-curve nonproper-set setup.

Here the map is literally polynomial on the entire plane, its Jacobian is the nonzero constant n*kappa, and Gamma was constructed as a component of ITS OWN nonproper-value set. There is no simple-polynomial, rational-generic-fibre, properness, or one-place premise in this use of Theorem 4. The theorem gives the contradiction.

## Scope and prior-claim correction

This transfers U2's simple constant-unit Newton mechanism, NOT U2's n=1 universal Poisson trace. On B_n for n>=2, 1 is already a sum of two brackets and that trace does not exist.

A top common-power pair by itself is NOT a finite target parametrization. The actual lower rows, the order N, and the fact that p enters strictly later than N are all essential. In particular an initial equation Z^2-p has a parameter-dependent root and does not meet this theorem. The subsequent exact Laurent control exhibits that case with an exact constant Jacobian.

The companion verify_newton_prefix.py independently checks the literal decoder, complete sample blowups and the differential-order identities. The displayed symbolic proof, not those finite samples, is the all-index argument.
