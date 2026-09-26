# Primary-source follow-up: differential-ring automorphism theorem

26 September 2026. Scoped to the assigned literature capsule. This follow-up
does not promote the W16 consumer or audit the separate quintic-simple
candidate.

## Candidate located and exact statement

R. Baltazar and I. Pan, *On the Automorphism Group of a Polynomial
Differential Ring in Two Variables*, arXiv:1910.05278v2 (25 October 2019),
Theorem 3.7, printed p. 14 (the article later appeared in the *Journal of
Algebra*). The primary version is available at
https://arxiv.org/abs/1910.05278 . Its field is algebraically closed of
characteristic zero. In the paper's notation, if a derivation D of k[x,y]
has 0 < #E(D) < infinity and E(D) contains a class not equivalent under a
polynomial automorphism to an element of k[x], then Aut(D) is algebraic;
moreover either Aut(D) is finite, or after a polynomial automorphism D has
the displayed weighted form p*x*a1*d_x + q*y*b1*d_y and the eigen-curves
are constrained as stated in parts (i)-(iii). In particular, infinite Aut(D)
forces at least two rectifiable algebraically independent eigen-curves.

## Adapter failure

For the actual W16 pair one can construct the same-source polynomial field

    V = (h P Q_t-k Q P_t)/kappa * d_s
      + (k Q P_s-h P Q_s)/kappa * d_t,
    V(P)=hP, V(Q)=kQ, div(V)=h+k, J(P,Q)=kappa != 0.

This gives two eigenvectors in C[s,t] that simultaneously belong to
I=C[s,t] intersect C[u,c], u=1/s, c=s^3*t+s. The theorem's conclusion
classifies the polynomial symmetry group Aut(V); it does not imply that this
group is infinite or that V is polynomially conjugate to its weighted form.
The theorem has no premise involving exact constant Jacobian, the repeated-
root leading fibre, or simultaneous membership in I, and its conclusion
does not constrain a pair of eigenvectors with distinct cofactors h and k.
Even if its finite-eigen-curve hypotheses were independently established,
it supplies no contradiction to the actual pair. Thus it is not the missing
uniform polynomial-extension/equilibrium/leading-derivation theorem.

## Controls and disposition

The positive Keller control (P,Q)=(s+t,s-t), with the induced diagonal
derivation in P,Q coordinates, shows why the exact-J condition alone cannot
support a general ban on polynomial eigenpairs. It does not satisfy the
selected marked-ring membership conclusion, so it does not refute a
properly chart-specific theorem. The zero-J full-power controls fail the
construction's kappa != 0 hypothesis. The arbitrary-jet control has
nonconstant full determinant and likewise fails exact constant J. Hence
none of these controls repairs the theorem's adapter gap; they do identify
the hypotheses that a useful criterion must retain.

The newly prioritized quintic-simple candidate is author-level and requests
independent review of its own source-line implication and saturated
eliminants. This literature task does not duplicate that review or run its
verifier. **Disposition: precise block.** No distinct primary theorem found
in this follow-up gives a global pair obstruction while retaining both
literal chart memberships and exact nonzero J. The failed bridge is from
the existence of two actual eigenvectors to any theorem hypothesis that
forces polynomial normal form, extension, or an equilibrium restriction.
