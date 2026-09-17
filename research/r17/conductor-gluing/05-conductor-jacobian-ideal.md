# Exact conductor, index and hypersurface Jacobian ideal

Status: AUTHOR-PROOF. Independent mathematical review pending. The algebra
below identifies the conductor; it does not prove that it is the unit ideal.
No novelty priority is asserted for monogenic trace-dual or conductor formulas.
Checker: `verify.py`, especially resultant/matrix, trace-discriminant,
dual-unimodularity and full conductor-membership checks.

## 1. Precise hypotheses and the trace dual

Write O=C[x,p], F=Frac(O), L=C(x,y), p=P. Assume P is monic of degree d
in y and Q is polynomial and primitive for L/F. The actual Keller pair
supplies primitivity by the last-row packet. Then

    A=O[y]=O[Y]/(P(x,Y)-p),
    B=O[Q]=O[V]/R(x,p,V),

are free O-modules of rank d, with the same fraction field. R is monic of
degree d in V. The normalization of B is A. All derivatives of R below
hold its three displayed independent variables fixed as appropriate.

For an O-lattice M in L define

    M^vee={ell in L : Tr_(L/F)(ell*M) subset O}.

The following are equalities of O-lattices, not just generic formulas:

    A^vee=(1/P_y) A,             B^vee=(1/R_V(x,p,Q)) B.       (1)

Here is a proof of the monogenic formula. For a monic separable f of degree
d and theta its root, Lagrange interpolation gives

    Tr(theta^j/f'(theta))=0 (0<=j<d-1),
    Tr(theta^(d-1)/f'(theta))=1.

For arbitrary products, reduce modulo f first. Thus the pairing
Tr(ab/f'(theta)) is the coefficient of theta^(d-1) in the reduced product
ab. In the power basis its Gram matrix is zero below the anti-diagonal
and one on that anti-diagonal. Its determinant is (-1)^(d(d-1)/2), an O-unit.
Consequently it identifies the whole free O-module O[theta] with its
O-dual. Applying this to both monic presentations proves (1). In particular
both trace double-duals equal the original lattices.

## 2. Conductor equality, including all multiplicities

For c in L, double-duality gives the exact equivalence

    c A subset B  <=>  c B^vee subset A^vee.                    (2)

Indeed each condition says Tr(c*a*bdual) is in O for every a in A and
every bdual in B^vee. Substituting (1), the right side becomes

    (c/R_V) B subset (1/P_y) A.

Since 1 is in B and B is a subring of A, this is equivalent to
c/R_V belonging to (1/P_y) A. Therefore

    Cnd_(B,A) = {c in L:c A subset B}
              = (R_V(x,p,Q)/P_y) A.                            (3)

Taking a=1 in the defining condition shows that this fractional expression
is actually an ideal contained in B and A. The quotient

    H=R_V(x,p,Q)/P_y

is polynomial. Thus

    BOXED: Cnd_(B,A)=H A=Ann_B(A/B).                            (4)

Do not replace H A by H B. Even when H itself belongs to B, the conductor
usually needs the generators H,Hy,...,Hy^(d-1) as a B-ideal.

The proof did not use constant Jacobian after primitivity was assumed.
Accordingly the node and non-Keller polynomial controls must satisfy it;
this equality alone cannot remove the conductor.

## 3. Full Jacobian ideal, and the precise place Keller enters

Put J=P_x Q_y-P_y Q_x, without yet imposing constancy. Differentiating the
relation and using R_V=P_y H gives polynomial identities

    R_U(x,P,Q)=-Q_y H,
    R_X(x,P,Q)=J H,
    R_V(x,P,Q)=P_y H.                                           (5)

Cancellation of the nonzero polynomial P_y is legitimate in A. Hence

    Jac(B) A = H*(J,P_y,Q_y) A.                                 (6)

For an actual Keller pair J=kappa, this is exactly H A. Moreover
H=kappa^(-1)R_X belongs to B. These are the full hypersurface Jacobian
relations, including the X derivative; none makes H invertible.
In fact (6) also equals H A for any polynomial immersion with
(P_y,Q_y)=A, even when J vanishes somewhere. Note 04 supplies such a
nonnormal example with its critical set disjoint from its conductor.

## 4. Index, Fitting ideal, discriminant and valuations

Let C be the transition matrix from 1,Q,...,Q^(d-1) to 1,y,...,y^(d-1),
and I=det C. The exact free presentation

    0 -> O^d --C--> O^d -> A/B -> 0

gives

    Fitt^O_0(A/B)=(I).                                         (7)

Changing the trace Gram matrix gives disc(R)=I^2 disc(P-p).
The monic derivative/discriminant formulas, with the same sign on both
sides, then give

    Norm_(L/F)(H)=I^2.                                         (8)

The adjugate identity implies I*A subset B. Combining with (4) yields

    H divides I(x,P) in A.                                    (9)

This divisibility is about the pulled-back index, not I and H as elements
of the same two-variable polynomial presentation. Multiplication by H in
the y-basis is C D for an O-polynomial matrix D; its determinant and (8)
give det D=I. This is an additional exact lattice compatibility, not an
inequality or a sign argument over C.

For a height-one prime (pi) of O, localize at its DVR. The normalization
is semilocal and its local rings at primes q over pi are DVRs. With
normalized valuations and residue degrees f(q/pi), (8) says

    2 v_pi(I)=sum_(q|pi) f(q/pi) v_q(H).                        (10)

The residue degrees cannot be dropped. The analogous length is
length_(O_pi)((A/B)_pi)=v_pi(I). These are compatible delta/conductor
identities, not a contradiction when either side is positive.

## 5. Terminal scope

For actual Keller input, I a unit is equivalent to A=B. Equation (4)
likewise makes H a unit equivalent to A=B. The supplied Formanek theorem
then consumes A=C[P,Q,x] to produce C[P,Q]=A; note 06 gives the separate
four-identity extraction. This argument has not proved the antecedent.

The exact remaining implication is full polynomial Keller hypotheses on
the entire source plane => H has no irreducible factor. All equalities
(1)-(10) are compatible with the explicit nonnormal controls. In particular
neither principal conductor nor Jac(B)A=Cnd is a missing global theorem.

Terminal: OPEN.
