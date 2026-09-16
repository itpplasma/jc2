# Exact image and nonproperness of the polynomial Poisson lift

Date: 2026-09-16. Retain k,d>=2 and the notation of 05-polynomial-poisson-lift-and-torsion-identification.md:

    f(z)=1+z^d, H'=f^(k-1), H(0)=0,
    c=product_(j=1)^(k-1) dj/(dj+1),
    p(w)=w(w^d+c^d), M=d(k-1)+1,
    phi(x,y)=(x f(x^k y), H(x^k y), y C(x^k y)),
    C(z)=p(H(z))/(z f(z)^k).

The target is S={q^k r=p(w)}. It is not A^2.

## Theorem

The polynomial etale map phi has image

    S minus { (0,c*zeta,0) : zeta^d=-1 }.                (1)

In particular it misses exactly d points, not a curve. Every fibre size is:

    q!=0, w not in {c*zeta}:       M;
    q!=0, w=c*zeta:               M-k=(d-1)(k-1);
    q=0,  w=0:                    1;
    q=0,  w=c*zeta, r!=0:         k;
    q=0,  w=c*zeta, r=0:          0.                   (2)

All listed points are reduced because phi is etale. Its nonproperness set, in the complex analytic or algebraic sense, is exactly

    {q=0} union
    union_(zeta^d=-1) {w=c*zeta, r=0}.                  (3)

The first part has d+1 irreducible affine-line components; the second has d further affine-line components. Each second component meets exactly its corresponding vertical component at one of the omitted points in (1).

## Proof of the image and fibre sizes

For q!=0 the source points are in bijection with roots z of H(z)=w for which f(z)!=0, by

    x=q/f(z), y=z f(z)^k/q^k.

The only critical points of H are zeta^d=-1, and their critical values H(zeta)=c*zeta are pairwise distinct. At each such zeta, H-H(zeta) has order exactly k. No other root of H(z)-c*zeta is critical. Thus for an ordinary w there are M distinct allowed roots. For w=c*zeta one root of multiplicity k is forbidden, and there are exactly M-k distinct allowed roots. The latter number is positive because k,d>=2. This proves all q!=0 assertions, including that every such surface point is attained.

For q=0, a source point lies either on x=0 or on z=x^k y=zeta with zeta^d=-1. On x=0 one has (w,r)=(0,c^d y), giving exactly one preimage of each point of the vertical component w=0.

On z=zeta, x!=0 and y=zeta/x^k. By C(zeta)=c^d/k,

    w=c*zeta, r=c^d*zeta/(k*x^k).

For r!=0 this gives exactly k distinct values of x. For r=0 it gives none. Different source components cannot map to the same w because their labels are distinct. This proves (1)-(2).

## Proof of exact nonproperness

First consider a target point q_0!=0 with w_0 not a critical value of H. In a sufficiently small closed neighborhood, q stays away from zero, w stays bounded, and no root of H(z)=w approaches a root of f. Polynomial root bounds keep z bounded; the finite roots are uniformly separated from the zeros of f. The inverse formulas above therefore bound x and y. Thus no unbounded source sequence can approach this target point, proving properness there.

If q_0!=0 and w_0=c*zeta, take z tending to zeta with z!=zeta and fix q=q_0. Then

    x=q_0/f(z) tends to infinity,
    y=z f(z)^k/q_0^k tends to zero,
    (q,w,r) tends to (q_0,c*zeta,0).

These points are nonproper values.

Finally fix any target point (0,alpha,r_0), with p(alpha)=0. Since p'(alpha)!=0, the equation p(w)=q^k r_0 has a local analytic solution w(q) with w(0)=alpha. Choose an unramified nonzero root s of H(s)=alpha with f(s)!=0. Such s always exists:

- for alpha=0, all M roots of H are simple, and M-1 of them are nonzero;
- for alpha=c*zeta, there are M-k>=1 other simple roots, all nonzero and not roots of f.

There is a local branch z(q) of H(z)=w(q) tending to s. For q!=0 set

    x(q)=q/f(z(q)), y(q)=z(q) f(z(q))^k/q^k.

Then phi(x(q),y(q))=(q,w(q),r_0) tends to the chosen target point, while x(q) tends to zero and y(q) tends to infinity. Thus every q=0 point is a nonproper value. The preceding properness argument excludes all other points and proves (3). QED.

## Scope

This is an explicit, nonproper etale polynomial morphism from A^2 onto a smooth affine surface minus finitely many points. It does not refute JC2, because the target is not the polynomial plane. It shows that excluding the earlier quadratic producer because one particular parametrization omits a curve would not address this new family: here the image already contains every codimension-one point.

For any regular Darboux pair F,G on S, the composition (F,G) o phi would be a genuine polynomial plane counterexample as proved in 05. No such pair has been found in this continuation.
