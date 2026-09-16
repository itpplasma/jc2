# Exact split image of a support-complete marked adapter

Evidence: AUTHOR PROOF, independent review pending. This is an image-construction theorem, NOT positive-contact exclusion or UniversalCollapse.

Decision: FOLLOW THROUGH. Main rechecked: 2eee20e8262c66033c8242ba76061f175d71436d. R9-02's `002-adapter-transport.md` motivates the adapter shape; the algebra needed here is proved below, not imported as an unreviewed theorem. The frozen source-inverse warning in docs/jc2-assembly.md section 3 is respected.

## 1. Arbitrary coefficients and complete affine adapters

Let K be a commutative coefficient algebra, with no reducedness, domain, or generic-root hypothesis. Let C,L be specified units of K, H a positive integer, R,delta integers, and A(t) a finite Laurent polynomial. These units are the nonzero scale factors of an actual adapter, not coefficients chosen as pivots. All other root, collision, common-power and source-scalar variables may live in K with arbitrary equations.

For a finite nonempty source support S contained in N^2, set

    T(F) = t^delta F(A(t)+L*t^R*u, C*t^(-H)),
    F = sum_{(i,j) in S} f_ij x^i y^j.

This shape includes the complete composition of ramified affine adapters. Indeed substitution t_old=gamma*t^e, u_old=t^(-c)*(alpha+u) sends an affine expression A_old(t_old)+B_old(t_old)u_old to

    A_new=A_old(gamma*t^e)+B_old(gamma*t^e)*alpha*t^(-c),
    B_new=B_old(gamma*t^e)*t^(-c).

If B_old is a Laurent monomial with unit coefficient, so is B_new. The exponent H and coefficient C update under the same substitution. Multiplicative Laurent gauges only change delta and a unit scalar (the latter may be incorporated separately into T). Neither alpha nor a coefficient of A is inverted. The original initial recentering is included in A; it must not be replaced by its leading term.

The exact forward coefficient formula is

    [t^ell u^q] T(F)
      = sum_{(i,j) in S, i>=q}
          f_ij binom(i,q) C^j L^q
          [t^(ell-delta+H*j-R*q)] A(t)^(i-q).          (1)

It follows directly by binomial expansion over K, including all zero strata.

## 2. A proved finite support-complete window

Choose integers a<=b containing the support of A. For A=0 any such interval is allowed. Let d=max_{S} i and set

    ell_min=min_{(i,j) in S, 0<=q<=i}
                   (delta-H*j+R*q+(i-q)*a),
    ell_max=max_{(i,j) in S, 0<=q<=i}
                   (delta-H*j+R*q+(i-q)*b).

Let W be the free K-module on t^ell u^q for ell_min<=ell<=ell_max and 0<=q<=d. Every T(F) lies in W. This is a uniform overestimate; it remains valid when the endpoint coefficients of A vanish, roots collide, or A=0. Proof: each nonzero term of A^(i-q) has exponent between (i-q)a and (i-q)b; apply (1).

Thus no higher terminal coefficient can alter any compatibility equation below: ALL possible coefficients of the transformed polynomial are retained, not merely a numerically stable jet prefix. The bound depends explicitly on S and the complete adapter. This theorem does not assert a corner-independent numerical jet order or that the smallest H9-selected jet is already support-complete.

## 3. Explicit decoder and projector

For P=sum_{q=0}^d P_q(t)u^q in W, undo the affine x substitution:

    K_i(P;t) = t^(-delta) sum_{q=i}^d
                binom(q,i) P_q(t) (L*t^R)^(-q) (-A(t))^(q-i).    (2)

Equivalently K_i is the coefficient of x^i in

    t^(-delta) P(t, (x-A(t))/(L*t^R)).

Define a K-linear decoder D:W -> K^S by

    D_ij(P) = C^(-j) [t^(-H*j)] K_i(P;t),  (i,j) in S.          (3)

Then

    D T = identity on K^S.                                    (4)

Proof: substituting a genuine T(F) into (2) gives exactly

    K_i(T(F);t)=sum_{j:(i,j) in S} f_ij C^j t^(-H*j).

Since H>0, distinct j have distinct exponents; (3) proves (4). This proof needs no Gaussian elimination and no rank hypothesis.

Consequently E=T D:W->W is an explicit idempotent and

    Image(T)=ker(1-E).                                        (5)

Both implications are immediate: E T=T, and E P=P supplies the actual preimage D(P). The complete source coefficient map has no rank-drop stratum: it is split injective after arbitrary base change. This statement concerns the support-complete window, NOT an arbitrary selected row projection.

An equivalent finite invariant set is obtained by requiring every coefficient of K_i(P;t) outside the allowed exponents {-H*j:(i,j) in S} to vanish. Its sufficiency follows by reversing the affine substitution. For a finite explicit row range, K_i is supported within the union, over i<=q<=d, of

    [ell_min-delta-R*q+(q-i)*a,
     ell_max-delta-R*q+(q-i)*b].                              (6)

There are no hidden infinitely many coefficient conditions. In particular (2)-(6) enforce simultaneously: nonnegative original x and y exponents; the original chosen support; congruence/deck restrictions; and cancellation between all recentering terms. Deck invariance by itself would enforce only part of this list.

## 4. Exact marked scheme image, including nonlinear equations

Let f denote all source coefficients, and let I_mark be ANY specified ideal of their marking equations over K. It may contain all original Jacobian rows, common-power equations, both endpoint values, kernel constants, or additional auxiliary variables (enlarge K first). No equation may be silently omitted when this theorem is instantiated in H9.

Give W coefficient variables z. Then the marked source morphism is a CLOSED IMMERSION into the support-complete terminal coefficient space, with exact defining ideal

    I_image = ((1-E)z, I_mark(Dz)).                          (7)

More precisely,

    K[z]/I_image  is isomorphic to  K[f]/I_mark,

by z -> T f and f -> D z. Proof: DT=1 and z=TDz in the quotient. This is an identity of coefficient algebras, not merely a set-theoretic or generic image computation, and remains valid on nonreduced bases.

For a pair F,G use their own supports/gauges and the block-diagonal T,D,E. Endpoint variables must be evaluations or coefficient functionals of these SAME decoded f,g, not independent copies. Common-power roots, contact multiplicities, source constants and deck parameters remain in K; (7) does not discard any zero or repeated-root stratum.

To impose a forced terminal-contact locus with equations I_contact, the exact incidence quotient is

    K[z]/((1-E)z, I_mark(Dz), I_contact(z)).                  (8)

The desired nonzero-source exclusion is equivalently the unit-ideal claim after adjoining v with v*kappa-1. Equations (7)-(8) provide an exact algebraic replacement for an associated-graded image assertion. They do NOT prove that this ideal is the unit ideal.

## 5. Partial jets and the remaining H9 obligation

If H9 uses only a selection pi(z) of terminal rows, the exact image is obtained by retaining the complementary z variables existentially in (8). Setting them to zero, or replacing that constructible projection by its closure, is not justified. A separate note supplies a counterexample to those shortcuts.

This theorem is uniform in arbitrary finite source support, integer ramification, root multiplicity, and all coefficient strata. It does not prove a uniform termination theorem, identify every terminal H9 contact polynomial, or supply the nonlinear kappa obstruction. The next required application is to instantiate the complete I_mark and exact contact rows, then produce a certificate of 1 in (8)+(v*kappa-1), or an equivalent universal argument. That step remains OPEN.
