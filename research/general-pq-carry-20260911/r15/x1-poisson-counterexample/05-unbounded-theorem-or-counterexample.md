# Unbounded obstruction families; unrestricted producer remains OPEN

Status: AUTHOR-PROOF, independent review pending. These theorems exclude infinite families with NO degree bound on the mate. They do not exclude every F,G in B_n. No terminal counterexample is asserted.

Throughout n>=2 and T=w(w-1).

## 1. Exact weight decomposition, without assuming equivariance

Give q,w,r weights 1,0,-n. The relation is homogeneous. In the localization at q, a homogeneous element of weight k is uniquely

    q^k H(w), H in C[w].

It belongs to B_n iff H is divisible by T^max(0,ceil(-k/n)). Indeed a monomial q^i r^j w^epsilon becomes q^(i-nj) T^j w^epsilon; the polynomial ring C[w] is free over C[T] with basis 1,w. This also proves the converse and the endpoint divisibility, without a generic-stratum assumption.

For homogeneous elements,

    {q^k H,q^ell K}=q^(k+ell+n-1)*(k H K'-ell H' K).  (W1)

Thus the bracket shifts weight by n-1. Every element is a finite sum of these components; neither a putative F nor G is assumed homogeneous.

## 2. Weight-halfspace theorem

THEOREM W. If, after removing its scalar constant, a nonconstant F has all its weights >=0 OR all its weights <=0, then there is no G in B_n with {F,G}=1. The same holds with F and G interchanged.

PROOF, nonnegative case. Let k>=0 be the least weight of F. If k=0 its coefficient H(w) is nonconstant after the scalar has been removed. If every weight of G is nonnegative, the bracket has only weights >=n-1>0, so it cannot equal 1. Otherwise let ell<0 be G's least weight, with coefficient K(w). Regularity forces T|K, hence e=deg K>=2.

The bracket of these least components is nonzero. For k>0 its leading w-coefficient is proportional to k*e-ell*d>0, where d=deg H>=0; its w-degree d+e-1 is at least one. For k=0 the coefficient is -ell H'K, again nonzero and nonconstant. This is the unique contribution at the least possible weight k+ell+n-1. If that weight is negative there is a forbidden nonzero negative component; if positive there is no weight-zero component at all; if zero its coefficient is nonconstant and hence not 1. Contradiction.

PROOF, nonpositive case. Let k<=0 be the greatest weight of F, again with H nonconstant if k=0. If all weights of G are <=0, evaluate at p=(q,w,r)=(0,0,0). Both q-partial derivatives vanish there: a normal-form monomial contributing a nonzero q-derivative at p would have to be q, of positive weight. The q^n and n r q^(n-1) bracket terms vanish too, hence {F,G}(p)=0.

Otherwise G has greatest weight ell>0. If k<0, H is divisible by T and d=deg H>=2. The leading coefficient in (W1) is proportional to k*e-ell*d<0 and the polynomial has degree d+e-1>=1. The greatest bracket weight k+ell+n-1 is therefore either nonzero, which is incompatible with bracket 1, or zero with nonconstant coefficient, also impossible. If k=0, the greatest bracket term -ell H'K is nonzero and has strictly positive weight ell+n-1. QED.

CONSEQUENCES. The theorem excludes arbitrary F in C[q,w], arbitrary F in C[r,w], every weight-homogeneous F, and many further one-sided supports, with completely unrestricted polynomial G. In particular r+h(w) is excluded for arbitrary h. Every possible pair must have BOTH strictly positive AND strictly negative weights in EACH coordinate. This is a necessary condition, not a sufficiency claim or an equivariance assumption.

## 3. Polynomial Poisson shears enlarge the excluded family

For arbitrary h(q) in C[q], the substitutions

    q'=q,
    w'=w+q^n h(q),
    r'=r+(2w-1)h(q)+q^n h(q)^2

define a polynomial Poisson automorphism, with inverse obtained by replacing h by -h. The relation follows by expansion, and {q,w'}=q^n in the localization determines the preserved bracket on the whole domain.

Therefore Theorem W applies to the image of every one-sided F under any of these automorphisms. This includes genuinely mixed positive/negative supports; for example r'=r+(2w-1)h+q^n h^2 has no mate for every polynomial h.

This does NOT prove that every mixed F can be moved into a halfspace. That normalization assertion is not assumed.

## 4. A full mixed affine-r family, with arbitrary q-polynomial coefficients

THEOREM R. For every nonzero constant a in C and arbitrary b(q),c(q) in C[q],

    F=a r+b(q)w+c(q)

has no polynomial Poisson mate, for every n>=2.

PROOF. Take h=b/(2a) in the shear above. The displayed F is the shear image of

    a r+f(q),  f=c+b/2-q^n b^2/(4a).

If f is constant, Theorem W applies. If f is nonconstant, choose a nonzero complex root q0 of

    4 q^(n+1) f'(q)+a n=0.

Such a root exists because this is a nonconstant polynomial with nonzero constant term. At

    q=q0, w=1/2, r=-1/(4q0^n)

the surface equation holds and all Hamiltonian derivatives of a r+f(q) vanish: {F,q}=0, {F,w}=q^n f'+a n/(4q)=0, and {F,r}=0. Thus its bracket with EVERY G vanishes at that point. It cannot be 1. Poisson conjugacy transfers the obstruction. QED.

The assumption that a is a nonzero CONSTANT is material. No division by a nonconstant coefficient is licensed.

## 5. Exact frontier and positive-route handoff

The entire B_n construction has NOT been killed. Surviving candidates require genuinely two-sided weights in both coordinates, escape all polynomial Poisson-shear halfspace normalizations, and are not covered by Theorem R. Highest and lowest weight terms of such a pair must separately have vanishing brackets whenever their shifted weights are nonzero. For same-sign weights this forces algebraic dependence of the extreme univariate H,K, but does not itself supply an integral degree-lowering transformation. Inferring descent from that dependence would be an unsupported step.

A concrete positive-route invariant is therefore: a Keller pair extending regularly over BOTH Danielewski charts cannot have either coordinate in a one-sided weight halfspace, even after the above regular Poisson shears. P1/P2 may use this implication when they actually construct that marked two-chart extension. No assertion that every hypothetical original plane counterexample admits such an extension is made. Neither arbitrary-counterexample coverage nor universal mixed-weight normalization is proved here.
