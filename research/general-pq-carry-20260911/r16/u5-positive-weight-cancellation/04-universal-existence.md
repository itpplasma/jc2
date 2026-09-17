# Universal existence: precise remaining original-plane obstruction

Date: 2026-09-16. Terminal verdict OPEN. New proofs in this packet are AUTHOR-PROOF and await independent review. No unrestricted polynomial inverse and no polynomial Keller counterexample have been produced.

## What has been reduced exactly

Note 02 proves that the requested positive-weight move exists for a given non-affine Keller pair if and only if its ORDINARY degrees divide in one direction. This uses the passed U3 degree descent theorem; changing positive weights cannot avoid the divisibility issue.

Note 01 glues all positive initial roots to one polynomial boundary root and retains the exact nonlinear bracket defect. Notes 07 and 09 derive coefficient constraints from the SAME actual polynomial mate, rather than from the vanishing top Jacobian alone. They yield the ordinary one-line/two-unequal-line restriction and classify all nonmonomial unequal positive faces. The exceptional positive faces admit an explicitly written source shear which strictly lowers both ordinary degrees. Note 05 writes the inverse and degree effects of every allowed source map.

These statements are not universal existence. They isolate the following equivalent residual target via the minimal-degree argument of note 09.

## Rectangular no-solution target RNS

Let u,v be arbitrary positive integers with u!=v. Let r,s>1 be coprime integers, exchange to arrange s>r, and let beta,kappa be nonzero complex constants. Put H=x^u*y^v. Let U,V be arbitrary polynomials satisfying the literal finite support conditions

    supp U subset ([0,ru] x [0,rv]) minus {(ru,rv)},
    supp V subset ([0,su] x [0,sv]) minus {(su,sv)}.

Intervals here mean integer lattice points. All coefficients and all zero-coefficient strata are retained. No genericity or bound on u,v,r,s is imposed.

The unproved target is that there are NO such U,V satisfying

    H^(r-1) J(H, r V-beta s H^(s-r) U)+J(U,V)=kappa.   (RNS)

This is an equation in the ORIGINAL polynomial ring C[x,y]. It is not a surface regularity problem, a rational lattice substitute, or one Newton face standing in for arbitrary inputs.

If RNS is proved, the degree-minimal-counterexample reduction in note 09 excludes every polynomial Keller nonautomorphism, hence JC2. The automorphism leading-degree theorem then supplies the requested positive target cancellation for every non-affine pair. Equivalently one can run the target/source degree induction and reconstruct the inverse by note 05.

Conversely, a solution of this full polynomial equation supplies

    P=H^r+U, Q=beta H^s+V, J(P,Q)=kappa.

The stated supports force ordinary degrees r(u+v),s(u+v), which divide in neither direction. By the polynomial-automorphism degree theorem stated with its exact primary-source hypotheses in note 02, this pair is noninvertible. Thus a genuine RNS solution is a counterexample, not an automorphism control. No such solution is supplied here.

## Where the positive proof stops

For these rectangular pairs, EVERY positive weight has initial pair (H^r,beta H^s). The whole positive fan is one noncancellable chamber; there is no unexplored wall that changes the exponent ratio. Consequently fan geometry alone has reached its endpoint.

The exact residual necessary congruence is J(U,V)=kappa modulo H^(r-1), but divisibility is only the first requirement. The remaining quotient must lie in the Hamiltonian image J(H,-), with the same U,V and their exact support bounds. Expanding this requirement is precisely the full coupled recurrence in note 03. At its first row, centralizer terms survive; subsequent quadratic mixed brackets couple the rows. There is no proof here that those channels terminate only by an integral power target cancellation.

The all-index radial residue hierarchy of note 07 supplies further exact restrictions. For two unequal leading lines it reduces to residues at indices k=2+ell*N with ell not divisible by the leading multiplicity M. These conditions can first fail at arbitrarily late indices. Even their all-index exactness is not yet a polynomial-image theorem: the rational controls show why a formal completion can leave C[x,y].

## U2 interface, not a duplicate proof

The complete current U2 continuation was read. Its one-unsaturated-row theorem is available when the actual original polynomial has its displayed S=yL(xy) shape and the other rows are literally divisible by the appropriate powers of L. Rectangular support and our homogeneous centralizer equations do not establish those divisibilities. Multiple unsaturated rows therefore remain an honest possibility, not something removed by relabeling the weight.

No broad finite-end, stable-lattice, H9/H10 or Poisson-search programme was reopened. The missing assertion is the simultaneous polynomial impossibility of (RNS), or a new consequence of it strong enough to trigger an already proved U2 consumer.

## Negative controls are not suppressed

H=x^2*y^3, U=x, V=(3/2)Hx satisfies all rectangular support and initial-power requirements for r=2,s=3. It even makes 2V-3HU=0. It fails the full equation exactly by J(U,V)=(9/2)x^3*y^2 instead of a constant.

C=x*(1+x*y), Z=y/(1+x*y) gives exact rational J(C,Z)=1, and the rational family P=C^r, Q=C^s+Z/(r*C^(r-1)) gives nondivisible leading powers with exact full bracket one. Its mate has genuine finite poles. Neither control is a polynomial Keller falsifier.

OPEN
