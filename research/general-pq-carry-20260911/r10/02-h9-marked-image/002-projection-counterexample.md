# Projected marked images need not be closed: a zero-stratum counterexample

Evidence: AUTHOR PROOF, independent review pending. This is a counterexample to an auxiliary elimination shortcut, NOT a counterexample to H9.

Decision: PIVOT from eliminating a projected image first to retaining a support-complete lift and imposing the contact before elimination. The primary exact-image strategy itself remains viable.

## 1. The counterexample is an exact polynomial-source adapter

Work over a characteristic-zero field k. Let the source support be S={(1,0)}, let F=f*x, and apply the admissible affine shape x=a+t*u. Then

    P(t,u)=a*f+f*t*u.

Retain only the terminal row z=[t^0 u^0]P. The exact projected map is

    (a,f) -> (a,z=a*f).

Its image on algebraically closed field points is

    {a!=0, arbitrary z} union {a=0,z=0}.

In particular the forced locus a=0,z=kappa with kappa!=0 has no preimage. But the kernel of the coordinate map

    k[a,z] -> k[a,f], z -> a*f

is ZERO. Indeed if sum_i c_i(a)z^i maps to zero, comparison of powers of f gives c_i(a)a^i=0; k[a] is a domain, hence each c_i=0. Thus the image is dense and its image ideal cannot separate the forbidden nonzero-source fibre.

This refutes the general assertion that every true projected marked-image exclusion admits a polynomial in the global projected image ideal evaluating to a nonzero power of kappa on the forced locus. It also refutes commuting image-ideal formation with specialization a=0: after specialization the actual map has image ideal (z), whereas the specialization of the original zero kernel stays zero.

No source coefficient, effective-root coefficient, or a is localized away. The failure occurs precisely on its zero/rank-drop stratum. This example has no Keller claim: it diagnoses a proposed algebraic method, not the mathematical truth of universal H9.

## 2. Correct order: contact plus incidence, then saturation

Keep f (or the complete row w=[t*u]P=f). The full image has equation

    z-a*w=0.

The forced-contact incidence ideal is

    I=(z-a*w, a, z-kappa).

It contains kappa, since

    kappa=(z-a*w)+w*a-(z-kappa).

Consequently I:kappa^infinity is the unit ideal. Using v*kappa-1 instead of saturation gives the explicit certificate

    1 = v*(z-a*w) + v*w*a - v*(z-kappa) - (v*kappa-1).

This certificate has no division by a. It retains the zero stratum and uses only the actual nonzero-source localization kappa!=0.

## 3. Consequence for the H9 lane

The theorem in 001-split-marked-image.md removes this obstruction by using a support-complete window, for which the coefficient map has an explicit splitting and a closed image. If a smaller terminal H9 jet is used, all omitted completion rows must remain existential variables until the contact equations have been imposed. Eliminating the global image to its closure before taking that fibre can destroy the very equation needed for exclusion.

Therefore the next exact system is (1-E)z, I_mark(Dz), I_contact(z), v*kappa-1 with every support-completion coordinate present. A generic-rank minor or a kernel computed only over the fraction field of root parameters is not a replacement. This is a rigorously validated pivot, not a claim that the full H9 contact ideal is already the unit ideal.
