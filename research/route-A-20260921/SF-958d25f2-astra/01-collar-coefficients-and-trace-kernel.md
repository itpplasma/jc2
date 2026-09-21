# Collar coefficients give explicit polynomial trace-kernel classes

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; independent review pending.
Initial source 958d25f2; refresh 9f9e3e587f9d939827f1751b7daf046c9275ec0b after a non-force Contents-API conflict.
This is a source-specific bridge between AP's collar reduction and the existing A0 obstruction. It is not a new proof of the A0 cohomology theorem and does not prove JC2.

## 1. Exact source and reviewed inputs

Let R=C[P,Q] in B=C[x,y], with J(P,Q)=kappa in C*, L=Frac(B), K=Frac(R), mu=[L:K], and S the actual finite normalization of R in L. The original plane X=Spec(B) is the specified open of Y=Spec(S). Assume Y minus X has exactly one missing prime M. Its normal ramification index is a and its residue degree over the complete nonproper curve D is f. Consequently D is irreducible. No residue-degree-one restriction is made.

Assume a legal polynomial source coordinate x has v_M(x)=-1 and apply AP's reviewed polynomial shear to its companion y. Keep the hypotheses of AP/02, including its actual affine-normalizer/cylinder input when its global bound is used. In t=1/x the resulting expansion is

    y = sum_(j>=2) c_j(s)t^j,
    c_2,...,c_a in C,
    c_(a+1) nonconstant,
    m=v_M(y) with 2<=m<=a and c_m!=0.                 (1)

The coordinate y belongs to S. The pole coordinate x does not. These statements alone are not an inversion theorem.

Use the unnormalized FIELD trace throughout:

    T=Tr_(L/K)(B),        K0=ker(Tr:B->T).

The lifted target derivations are

    D_U=(Q_y partial_x-Q_x partial_y)/kappa,
    D_V=(-P_y partial_x+P_x partial_y)/kappa.

The reviewed algebraic A0-13/A0-14 theorem supplies T=Tlog, H1_dR(T)=C[dlog d], and the connecting isomorphism

    delta: H1_dR(T) -> H2_dR(K0)
          = K0/(D_U K0+D_V K0),                       (2)

where d is a reduced equation of D. The convention is: if a polynomial one-form beta lifts a closed T-valued form theta and d beta=b dP wedge dQ, then delta[theta]=[b]. Put eta_D=delta[dlog d], a nonzero generator. This use does not require the separate analytic intersection-complex identification.

The exact inputs are AP-b3f992b0-astra/02-simple-pole-coordinate-reduction.md (blob 63b07a522caf59e6aba3f217734ab0e8c97a7146), its current independent review, CA's reviewed different dictionary, and A0/14-luna-review-algebraic-trace-image-and-kernel.md (blob 74f90275ec601cf48120aa5a4110f1619dfef533). The new composition below requires its own review.

## 2. Low powers have regular scalar traces

For 0<=r<=a-1, x^r belongs to the actual codifferent S^vee. Indeed at M its order is -r>=-(a-1), the codifferent order; at every other height-one prime it is regular and the map is etale. The rank-one reflexive height-one description therefore gives x^r in S^vee. Hence

    T_r=Tr(x^r) belongs to R,
    b_r=x^r-T_r/mu belongs to K0.                     (3)

This includes every residue degree f. It uses the UNIQUE missing prime; another missing prime can invalidate the displayed codifferent membership. It does not assert x^a in S^vee or regularity of Tr(x^a).

## 3. The exact class formula

**Theorem CK.** Under Section 1's hypotheses, for every 0<=r<=a-1,

    [b_r] = kappa*f*c_(r+1)*eta_D                    (CK)

in H2_dR(K0), where c_1=0.

Proof. The polynomial one-form

    lambda_r=-kappa*x^r*y dx

satisfies d lambda_r=x^r dP wedge dQ. Choose H_r in C[U,V] with partial_U H_r=T_r/mu, and set

    gamma_r=H_r(P,Q)dQ,
    beta_r=lambda_r-gamma_r.

The form gamma_r is regular on the SAME finite normalization Y, since its functions are target functions. Thus beta_r is polynomial on X and

    d beta_r=b_r dP wedge dQ.

Write it in the polynomial coframe dP,dQ and trace its coefficients. The resulting T-valued one-form theta_r=Tr(beta_r) is closed, since trace commutes with the lifted derivations and Tr(b_r)=0. By (2), delta[theta_r]=[b_r].

The missing-point transverse residue of lambda_r is read in the same collar:

    lambda_r=kappa*sum_j c_j(s)t^(j-r-2)dt,
    res_M(lambda_r)=kappa*c_(r+1).                    (4)

Gamma_r is regular and has zero residue. At every retained prime beta_r is regular too. Moreover d beta_r is regular at the generic M: x^r dP wedge dQ has order a-1-r>=0, and the gamma term is regular. Therefore the residue in (4) is constant and is independent of the choice of transverse parameters.

For completeness, this last fact can be checked without declaring a nonclosed form logarithmic. Write beta=A(t,s)dt+B(t,s)ds and subtract differentials integrating the negative powers of A except t^-1. Regularity of d beta forces the remaining coefficient of dt/t to have zero s-derivative, and forces every negative power in the ds coefficient to vanish. Hence modulo an exact meromorphic differential and a regular one-form, beta is c dt/t with c in C.

The trace of this differential has target residue f*c, NOT a*f*c. After an unramified extension splitting the residue field, tame normal form u=t^a gives dt/t=du/(a*u); field trace multiplies this by a on each geometric residue copy. Summing all f copies gives f du/u. Exact differentials have zero residue; regular one-forms have no trace residue (the same tame expansion verifies this). Unit changes in u affect only an exact/log-unit term with zero transverse residue. Thus

    res_D(theta_r)=kappa*f*c_(r+1).                   (5)

There is no other finite divisorial pole support. The reviewed identification H1_dR(T)=C[dlog d], and its injection into the rational localization cohomology, now give

    [theta_r]=kappa*f*c_(r+1)[dlog d].

Apply delta to obtain (CK). QED.

## 4. A concrete obstruction, not an annihilation theorem

At the first nonzero collar coefficient,

    [x^(m-1)-Tr(x^(m-1))/mu]
      =kappa*f*c_m*eta_D != 0.                       (6)

In contrast, the corresponding classes for r<m-1 vanish. More generally (CK) says that the centered low power b_r has a polynomial primitive with BOTH Keller-coframe coefficients in K0 if and only if c_(r+1)=0. This is exactly what vanishing in the quotient (2) means.

Thus the nonzero A0 obstruction has the explicit centered-power representative (6), with exponent m-1 in the AP-normalized coordinate. This is NOT a bound on the total source-polynomial degree of b_r: the trace subtraction T_r(P,Q) may have larger degree. Scalar trace regularity of x^(m-1) is already true by (3); it does NOT imply that its centered polynomial has a trace-zero primitive. Full-plane polynomial exactness supplies beta_r, but its trace carries the nonzero logarithmic class (5).

The r=0 case is consistent: b_0=0 and (CK) recovers c_1=0. It does not force c_2,...,c_a to vanish. To exclude this sector by this route one must prove an independent source constraint annihilating the class (6), or another contradiction retaining the original Keller pair. No such annihilation is proved here. The result diagnoses precisely where an attempted continuation by repeated polynomial integration stops.

## 5. Checks and mathematical boundaries

The calculation has a crucial degree distinction. Field trace of an integral function on an Artin fibre carries the normal length a times the residue trace. Trace of the logarithmic DIFFERENTIAL dt/t has the 1/a factor from du=a*t^(a-1)dt, leaving the residue degree f alone. Confusing these produces an incorrect multiple in (CK).

The whole-polynomial non-Keller control has the same collar coefficients but lacks the polynomial Keller coframe and A0's actual-source module argument. It is a control for local formulas, not an instance of (2). Rational exact-Jacobian controls lack the whole-plane primitive hypothesis. No invented Keller source is used to check the cohomology statement.

Fresh review should verify the codifferent membership, the unnormalized trace convention, the connecting-map sign, regularity of gamma_r, the trace-of-differential residue factor f, and the exact A0/AP source applicability. The elementary ingredients and the existing nonzero A0 class are credited; novelty of this explicit collar-to-class identification is unresolved.

This packet supplies no universal simple-pole coordinate, no global one-prime reduction, no regularity of the detecting trace, and no unrestricted JC2 proof. No independent review, full repository gate or Lean build is claimed.
