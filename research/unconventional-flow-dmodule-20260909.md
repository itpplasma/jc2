# Unconventional flow / Gauss-Manin attack on JC2

9 September 2026. Input main `8595dd6c509cfe4b0af8986c3a784815baaa5d08`; main subsequently advanced independently. This is an author research packet, not an unrestricted JC2 proof and not independent review.

## Goal

Try to bypass the normalization-boundary and degree-reduction routes entirely. Use the two commuting polynomial Hamiltonian lifts

    M=(Q_y d/dx-Q_x d/dy)/kappa,
    L=(-P_y d/dx+P_x d/dy)/kappa,

with

    M(P)=1, M(Q)=0, L(P)=0, L(Q)=1, [M,L]=0.

After Kaliman's target reduction, assume every fiber of P is irreducible. The current repository already excludes generic genus zero and one for a hypothetical counterexample; hence the only reduced case has generic genus at least two.

## 1. Flow reformulation

For a Keller map the coefficient matrix of (M,L) has constant nonzero determinant. Thus these two polynomial vector fields form an algebraic frame of the tangent bundle of A2 and are the unique lifts of the constant target fields d/dr,d/ds.

If both vector fields were complete as holomorphic vector fields, their commuting flows would integrate to a holomorphic C2-action with orbit map F. Since the frame is everywhere nonsingular, F would be a covering of C2. The target is simply connected, so the covering would have one sheet. Polynomial descent from the existing suffix would then give all four polynomial inverse identities.

This is an exact reformulation but completeness is not automatic: a polynomial vector field can possess a polynomial slice and still have finite-time escape to infinity.

## 2. Why preserving Q does not make the monodromy finite

A tempting new step was the following. Since M(P)=1 and M(Q)=0, transport in the P-direction by M preserves Q. On returning around a loop in the P-plane, one would then obtain an automorphism of the affine fiber over Q, hence a finite deck permutation. Combining finite monodromy with the known irreducible-fiber monodromy constraints looked capable of forcing genus zero.

The missing implication is global existence of the M-flow along the loop for every point of the fiber. This is not supplied by topological local triviality of P. The vector field M is the UNIQUE horizontal field satisfying dP(M)=1,dQ(M)=0. If one of its trajectories escapes to infinity at finite target time, there is no alternative Q-preserving horizontal lift. Exactly such escape is the analytic manifestation of the nonproper locus of F.

More concretely, fix q0. Along an M-trajectory one solves

    P(x(t),y(t))=t,
    Q(x(t),y(t))=q0.

The coordinates are algebraic inverse branches of the finite field extension C(x,y)/C(P,Q). They analytically continue while the target path avoids the nonproper values seen by that branch, but at a boundary valuation they may have Puiseux poles. Hence the continuation around a P-loop is not globally a deck automorphism of Q on the whole affine fiber unless the very nonproperness to be excluded has already been ruled out.

Therefore the proposed finite-monodromy shortcut is circular.

## 3. Gauss-Manin / cokernel formulation

Let

    U = C(P)[x,y] / L(C(P)[x,y]).

Friedland's identification and the repository's independent reconstruction identify U with rational sections of H^1 of the generic P-fiber. Its C(P)-dimension is the first Betti number of that affine fiber. The commuting field M induces the Gauss-Manin connection, and the repository has the exact global identity that the corresponding polynomial cokernel connection is surjective/bijective in the appropriate quotient.

If U=0, the standard consumer closes JC2: the generic fiber is A1 and Q is an unramified local coordinate, so the generic degree is one and the four polynomial identities follow.

The unconventional hope was to combine:

1. holonomicity/regular singularity of the geometric Gauss-Manin D-module;
2. bijectivity of M on the polynomial quotient;
3. irreducibility of every P-fiber;
4. absence of monodromy-fixed cohomology after Kaliman reduction;

to force U=0.

This implication is false at the level of abstract regular holonomic D-modules. A Kummer module on G_m with nonintegral rational exponent has finite/quasi-unipotent geometric monodromy and its coordinate derivative can act bijectively on the Laurent model while the module is nonzero. Thus regularity, holonomicity, quasi-unipotence and bijectivity alone do not kill U. A valid JC2 proof needs an additional invariant specific to the actual polynomial plane realization.

## 4. New sharply stated producer

The flow and D-module attempts reduce to one genuinely plane/Keller-specific question:

> Prove that the actual Gauss-Manin module U of a reduced Keller pair cannot contain a nonzero Kummer-type (or more general no-fixed-vector) regular-singular summand compatible with the polynomial frame M,L and the original UFD C[x,y].

Equivalent concrete targets include either of the following.

* Show that every nonzero geometric monodromy summand forced by an atypical value at infinity contributes a global fixed cohomology class once the second polynomial Q has no critical point on any P-fiber. This would contradict Friedland's irreducible-fiber fixed-vector theorem.
* Show that the unique Q-preserving lift M is complete over every loop in the regular P-base. Then the monodromy is realized by finite deck transformations over Q; combine this with the irreducible-fiber monodromy constraints.
* Prove finite C[P]-generation of C[x,y]/L C[x,y]. Together with the globally regular connection and regular-singular behavior at infinity this is the historical Friedland producer; it would force the desired collapse. The present packet does not prove this finite generation.

## 5. Literature provenance actually checked

* Shulim Kaliman, *On the Jacobian Conjecture*, Proc. AMS 117 (1993), 45-51. The published statement explicitly reduces JC2 to the case where every fiber of the first coordinate is irreducible.
* Shmuel Friedland, *Monodromy, differential equations and the Jacobian conjecture*, Ann. Polon. Math. 72 (1999), 219-249. Checked the statements corresponding to Theorem 2.5, Theorem 2.11, Corollary 5.2, Proposition 5.3, Proposition 5.7 and Theorem 5.11 through the available primary-paper text. In particular, after all P-fibers are irreducible a hypothetical Jacobian pair has no nonzero global monodromy-fixed class and has generic genus at least two.
* Walter Neumann and Paul Norbury, *Vanishing cycles and monodromy of complex polynomials*, Duke Math. J. 101 (2000), 487-497. Checked the theorem statement that a primitive polynomial C2->C has no vanishing cycles at a fiber iff that fiber is regular, and the characterization of trivial global monodromy.

No proof prose or code from these sources is copied here. The flow obstruction and the Kummer negative control are independently derived descriptions of why the proposed shortcut does not close JC2.

## Status

ORIGINAL UNRESTRICTED JC2 REMAINS OPEN. This lane produced a different conceptual reduction and killed a tempting finite-monodromy shortcut before it could be mistaken for a proof. The first positive producer is now explicit: exclude Kummer-type Gauss-Manin behavior using the simultaneous polynomial frame and UFD source, or prove completeness of the Q-preserving horizontal lift without assuming properness.
