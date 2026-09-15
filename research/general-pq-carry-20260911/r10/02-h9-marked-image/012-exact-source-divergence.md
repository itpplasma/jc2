# Exact contact-row factorization through a marked divergence module

Evidence: AUTHOR PROOF, independent review pending. The identities are uniform in all exponents and coefficients at the stated scope. They do not prove the terminal marked-image exclusion.
Decision: INVENT NEW PATH within fallback A: simplify the full source operator before computing its marked cokernel. The R10-07 recurrence motivates the notation; all identities used here are derived below, without importing its unreviewed conclusions.

## 1. An exact identity, with no division by an angular coefficient

Let K be a Q-algebra and h,k,f,g in K[z]. Let s,q be positive integers, r any integer, and set

    C=q*h'*k-s*h*k',
    L_r(f,g)=q*k*f'-(s-r)*k'*f+(q-r)*h'*g-s*h*g'.

Define the two polynomial fluxes

    U=q*k*f-s*h*g,
    V=h'*g-k'*f.

Then the exact operator identity is

    L_r(f,g)=U'+(s+q-r)*V.                              (1)

Proof: differentiate U. The coefficient of k'f is q-(s+q-r)=-(s-r), and the coefficient of h'g is -s+(s+q-r)=q-r. The other two terms agree directly. No coefficient is canceled, inverted, or assumed nonzero. QED.

In matrix form put

    A=[[h',s*h],[k',q*k]],
    B=[[q*k,-s*h],[-k',h']].

Then B is the adjugate of A, and

    A*B=B*A=C*Id.                                       (2)

Thus the full contact coefficient map factors as

    allowed original coefficient module
       -> (f,g) -> B(f,g)=(U,V)
       -> U'+(s+q-r)V.

The first arrow MUST be the exact original marked image, for example from 001/003/004. Omitting it changes the problem. Both endpoints and every original polynomial-descent equation remain in that first arrow.

Equations (1)-(2) hold after arbitrary base change in K, including coefficient zeros and root collisions. They retain a nonconstant angular source C and do not invert its zeros. If C is not a unit, the flux pair is constrained to Image(B); it must not be replaced by two arbitrary polynomials.

## 2. Complete nonlinear row recurrence and an exact finite stopping bound

For a finite Laurent pair with coefficients in K[z], write

    F=sum_(i=0)^Lf f_i(z)t^(s-i),
    G=sum_(j=0)^Lg g_j(z)t^(q-j),
    f_0=h, g_0=k.

The coefficient of t^(s+q-r-1) in the COMPLETE Jacobian is

    sum_(i+j=r) ((q-j)*f_i'*g_j-(s-i)*f_i*g_j').          (3)

At r>0 its two terms involving a new row are exactly L_r(f_r,g_r); the other terms involve strictly earlier rows. This follows by differentiating each Laurent monomial and collecting powers. No asymptotic associated-graded assertion is involved.

All product terms have 0<=r<=Lf+Lg. Consequently every source equation is contained in those finitely many rows, together with the requirement that any prescribed source coefficient outside that range be zero. In particular rows after max(Lf,Lg), where there are no new component coefficients, remain genuine nonlinear compatibility equations up to Lf+Lg. They cannot be dropped because a prefix was solvable.

The numbers Lf,Lg must come from the exact support-complete transformed pair. A selected jet does not provide these bounds. If a rational adapter creates an infinite local expansion, first use the denominator-complete representation of 003; one must not apply this finite Laurent bound unchanged to an infinite series.

Original marking equations can couple earlier and later rows. Equation (3) proves causality of the JACOBIAN coefficient, not independence of those marked variables. The full incidence must still carry all such original couplings.

## 3. The exact dual test on the retained marked module

Let M_r be the actual K-module of allowed changes to the current two component rows after earlier coefficients and all original linear markings are retained. Define

    Q_r = coker( M_r --B--> K[z]^2
                        --(U,V)->U'+(s+q-r)V--> K[z] ). (4)

The notation means the cokernel of the composite map, not successive unrelated quotients. In a finite support computation the target is the complete finite polynomial coefficient window required by (3).

The prescribed current residual has to vanish as a class in Q_r. A functional annihilating the composite image and taking a nonzero actual source value on that residual is a valid obstruction. Over a parameter ring use this actual module and its exact equations; a generic field rank is not a replacement. If an affine rather than homogeneous current fibre is present, subtract an actual particular lift and retain its forcing term.

Formula (1) makes a residue-style dual explicit. For any Laurent weight w(z), coefficient-residue pairing gives

    Res w*L_r(f,g) dz
      = Res [-q*k*w'-(s+q-r)*k'*w]*f dz
       +Res [s*h*w'+(s+q-r)*h'*w]*g dz.                (5)

This is integration by parts in formal Laurent polynomials: Res(d(w*f*k))=0. No residue at an untracked root is removed. The two displayed adjoint expressions give exact linear annihilator equations on the ORIGINAL marked column images.

## 4. A rigorous limitation: the unmarked angular operator has no obstruction

Suppose C is an actual unit in K[z], as in the constant nonzero-source radial contact after the justified localization kappa!=0. Then B is invertible with inverse C^(-1)A. Given any polynomial source w(z), let U be its polynomial antiderivative and V=0. Such U exists since K is a Q-algebra. Take

    (f,g)=C^(-1)A(U,0).

Equations (1)-(2) give L_r(f,g)=w for EVERY r, including the resonant r=s+q. Therefore the unrestricted polynomial-angular source operator is surjective at every row.

This is not a Keller construction: the returned f,g generally violate the original support, descent, and endpoint marks. It proves that a putative dual obstruction which ignores those marks cannot exclude the contact. The actual obstruction, if it exists, must live in the marked cokernel (4), or in the nonlinear compatibility of several such rows.

At r=s+q, (1) becomes L_r=U'. The integration constant is retained, not silently normalized separately at opposite endpoints. A nonunit angular C remains governed by the incidence (2), without localizing away a possible source point.

## Predictions before independent checks

1. Direct symbolic differentiation of the two perturbed homogeneous components agrees with (1) and the coefficient formula (3).
2. Both adjugate products in (2) agree with C*Id identically, including zero and repeated-root coefficients.
3. The adjoint identity (5) holds by independent coefficient-residue extraction.
4. The unmarked right inverse in section 4 is tested only when C is proved a unit; it must not be reported as a descended polynomial-source completion.
5. None of these identities predicts that the marked cokernel vanishes or that the universal positive-contact source ideal is the unit ideal.
