# Explicit different/discriminant systems and eliminant identities

Status: AUTHOR-PROOF, independent review pending. General formulas are proved in note 01. This note supplies explicit rank-four data and the precise resultant identity; it does not identify projection discriminants with Keller ramification.

## 1. Rank three

For f=y^3+a(x)y+b(x,p), the matrices and inverse-different vector are

    M=[[a,-3b,0],[0,-2a,-3b],[3,0,-2a]],
    N=[[0,-b',0],[0,-a',-2b'],[0,0,-2a']],
    det M=4a^3+27b^2,
    eta=(4a^2,-9b,6a)^T/(4a^3+27b^2).

The equation is M v'+N v=-kappa e_0. Here det M is MINUS the cubic discriminant, as required by the norm sign in note 01. The constant-leading cubic polynomial case is solved in note 02, not by dropping one of these rows.

## 2. Rank four, including every mixed channel

For f=y^4+a(x)y^2+b(x)y+c(x,p), in basis (1,y,y^2,y^3),

    M=[[b,-4c,0,2ac],
       [2a,-3b,-4c,2ab],
       [0,-2a,-3b,2a^2-4c],
       [4,0,-2a,-3b]],

    N=[[0,-c',0,3a'c],
       [0,-b',-2c',3a'b],
       [0,-a',-2b',3aa'-3c'],
       [0,0,-2a',-3b']].

Write

    Delta=16a^4 c-4a^3 b^2-128a^2 c^2+144ab^2 c-27b^4+256c^3.

Then det M=Delta and eta=M^(-1)e_0 is Delta^(-1) times

    (-4a^3 b+48abc-27b^3,
     -8a^4+48a^2 c-42ab^2-64c^2,
      4a^2 b+48bc,
     -8a^3+32ac-36b^2)^T.

These formulas follow by direct remainders modulo f and adjugate multiplication. The checker independently verifies M*eta=e_0 after clearing Delta, and compares det M to SymPy's polynomial discriminant. The general trace-dual basis still retains every lower coefficient.

For Q=v_0+v_1 y+v_2 y^2+v_3 y^3, its trace is 4v_0-2a v_2-3b v_3. Its derivative is zero for a Keller mate, but eliminating that one trace equation leaves a genuinely coupled rank-three problem, not three copies of the quadratic scalar equation.

## 3. A solved quartic calibration, and its actual all-degree extension

For P=a*z^(2m)+s(x)z^m+b(x), a in C*, m>=2, where z=y+H(x) is a polynomial source shear, a polynomial Keller mate forces

    s=s_0 in C, b=alpha*x+beta, alpha!=0.

Proof: at z=0 one has P_z=0, so P_x=b' cannot vanish. Thus b'=alpha is a nonzero constant. At a nonzero root z^m=-s/(2a) of P_z, one has P_x=alpha-s*s'/(2a). If s were nonconstant, this nonconstant polynomial would have a complex zero; that zero cannot have s=0 because alpha!=0. It would therefore produce an affine critical point. Hence s is constant. Every mate is Q=(kappa/alpha)z+h(P), and note 09 supplies the inverse.

This includes the entire even depressed quartic (m=2), arbitrary polynomial source shift H, arbitrary x-coefficient degrees, and unrestricted mate degree. It does NOT remove the b(x)y channel of a general depressed quartic. Deleting that channel without a polynomial coordinate transformation would be an invalid generalization.

## 4. Exact resultant differential equations

Let e=deg_y Q, a_d be the leading coefficient of P in y, y_i the roots of f=P-p over a splitting field, Q_i=Q(x,y_i), and

    R(x;p,q)=Res_y(P-p,Q-q)=a_d^e product_i(Q_i-q).

Uniqueness of the derivative on the separable extension gives

    (Q_i)_x=-kappa/f_Y(y_i),
    (Q_i)_p=Q_y(x,y_i)/f_Y(y_i).

Consequently, without discarding any conjugate contribution,

    R_x=e*(a_d'/a_d)*R
        -kappa*a_d^e sum_i product_(j!=i)(Q_j-q)/f_Y(y_i),
    R_p=a_d^e sum_i Q_y(x,y_i) product_(j!=i)(Q_j-q)/f_Y(y_i),
    R_q=-a_d^e sum_i product_(j!=i)(Q_j-q).              (E1)

These identities hold in the generic splitting algebra and descend as rational identities; clearing only the displayed leading-coefficient denominators gives polynomial identities. They are not a proof that an inverse discriminant belongs to the original source ring.

More generally, EVERY polynomial H(x;p,q) satisfying H(x;P,Q)=0 obeys the native pulled-back equations

    kappa H_p(x;P,Q)+Q_y H_x(x;P,Q)=0,
    kappa H_q(x;P,Q)-P_y H_x(x;P,Q)=0.                  (E2)

To prove them, differentiate the defining identity in x and y and eliminate H_q or H_p using the WHOLE Jacobian. This supplies the requested explicit Keller-frame identity without assuming H is monic, reduced or a primitive eliminant.

## 5. Why (E2) does not yet give the forbidden discriminant divisor

A raw resultant can have content, repeated factors or a nonprimitive source projection. Equality between its x-degree and the Keller field degree needs those issues resolved first. Even a primitive minimal polynomial can define a nonnormal order; its discriminant can vanish where the normalization remains unramified.

Exact control: over B=C[u,u^(-1)], the algebra B[v]/(v^2-u) is finite etale, since 2v is a unit. The primitive field element x=(u-1)v satisfies

    H=x^2-u(u-1)^2,
    disc_x H=4u(u-1)^2.

The discriminant vanishes at u=1 although the normalized cover is unramified there. This is not a plane Keller counterexample; it falsifies only the inference from an arbitrary eliminant discriminant to ramification of the normalization. Boundary sheets omitted from the affine source cause an additional, separate issue.

Thus (E1)-(E2) are exact equations rather than another claim that the nonproperness locus has disappeared. Note 07 produces and excludes a particular actual graph component; no such producer for every repeated boundary cluster is supplied by the resultant alone.

## 6. Evidence

`symbolic-matrices.json` records the rank-three and rank-four matrices and adjugate numerators generated by `scripts/check_fibre.py`. That script passed 1596 exact assertions. `scripts/check_boundary_resultant.py` separately passed 399 assertions, including native resultant identities on three different shear degrees and the nonnormal-order discriminant control. Each script states its prediction and falsifier before execution. Neither test count is substituted for an all-degree proof.
