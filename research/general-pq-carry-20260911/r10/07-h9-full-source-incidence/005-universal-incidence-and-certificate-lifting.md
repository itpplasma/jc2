# Universal support-complete incidence and certificate lifting

2026-09-15. Evidence: AUTHOR PROOF of the algebraic constructions and lifting lemmas below; independent review pending. Universal emptiness is NOT asserted.
Decision: FOLLOW THROUGH after the fixed-contact certificate, without replacing the arbitrary-contact mission by that finite theorem.
Main refreshed at 2eee20e8262c66033c8242ba76061f175d71436d. Sibling tips: R10-01 b3cb17332b2afc149b41d2ab7ad94670fbe1da2f; R10-02 d88fc8ac18024772f5b8670207fd289447e18abd; R10-03 e7fce1c6f4705cfe87b23a0ee20028362b301204; R10-04 fe312d08c56481ec6b235782e8e48a9f558d7e85; R10-08 52e9ea9875c6a9648180d2c5403f646516bbd07c. The R10-08 metadata was read: it reports independent PASS for radial routing at the supplied H6 scope, with no project promotion and no contact exclusion. The exact candidate/independent proof remains a separate review input, not our theorem.

## 1. Fix combinatorial data, never project the actual source vector

Fix any finite original source supports S_P,S_Q, all actual H6/U1 marks, and one actual finite radial continuation word. Integers, root multiplicities and deck characters are fixed labels of this incidence; coefficient parameters, including zero centers, are not specialized. Repeated and nonprimitive roots are retained by their exact factor equations, not replaced by a generic simple-root locus.

Let B be the Q-algebra of the retained face/adapter/normalization parameters modulo their exact defining relations. Nonzero face normalizations or chosen nonzero centers are represented by inverse variables ONLY when their nonvanishing is a stated actual mark. Let

    P=sum_(i,j in S_P) p_ij*x^i*y^j,
    Q=sum_(i,j in S_Q) q_ij*x^i*y^j.

The complete p,q vectors remain in the ring, even if some marks set coordinates to zero. An actual radial chain has

    X=A(t)+z*t^R, Y=t^-H, R>H>=1,

with A polynomial and each present nonconstant exponent greater than R. The exact chain equations define A,R,H from the SAME original pair and selected places. No arbitrary polynomial center is asserted to arise from a valid continuation.

Use finite ambient coefficient windows containing EVERY monomial produced by substitution on S_P,S_Q and their bracket support. Set

    b_P=T_P*p, b_Q=T_Q*q,
    (T_P)_(a,k),(i,j)=binom(i,a)*[t^(k-Ra+Hj)] A(t)^(i-a).    (1)

All these entries are polynomial in center parameters. The analogous T_Q is defined identically.

Introduce two endpoint arrays e_+,e_- as the exact finite coefficient views of the SAME P,Q in the retained H6/R7/U1 endpoint charts. Their graph equations and, when kept as auxiliary variables, the actual root-projection defining equations are included before imposing contact. Fractional root modes are not replaced by arbitrary polynomial functions: they remain the prescribed finite expansions of that same F with their scalar root/denominator equations. Rank-drop equations and original inverse marks are retained. One may instead omit deterministically reconstructed endpoint auxiliaries, but must not replace the endpoint graph by an unrelated endpoint datum.

The incidence ring has simultaneously

    I_mark:     every original coefficient/face/zero/normalization equation;
    I_adapter:  b_P-T_P*p, b_Q-T_Q*q and the exact continuation equations;
    I_contact:  every coefficient above mD,nD zero, complete rows h,k,
                deg h=mE, deg k=nE, their actual nonzero leading scalars,
                D(n h'k-m hk')=-H*kappa;
    I_fullJac:  ALL native coefficient equations (2) below;
    I_endpoint: both exact endpoint graphs and their SAME-pair relations;
    I_descent: literal original polynomial-image graph (1), with every
                original inverse equation, not deck congruences alone.

Some graph equations occur in both descriptive lists; they are imposed once. Common-power equations belong to the predecessor faces and the exact continuation word, while the TERMINAL h,k satisfy the nonzero bracket contact. Confusing those two stages would make the incidence definition wrong.

The target for each actual set of integer labels is I:kappa^infinity=(1). The universal target quantifies over ALL such labels and all their coefficient strata. Finitely many certificates for selected labels do not cover that quantifier.

## 2. Exact source/chart Jacobian ideal equality

The full native coefficient rows are

    E_ab=sum_(i+k=a+1,j+l=b+1) (i*l-j*k)*p_ij*q_kl
                          -kappa*delta_(a,0)*delta_(b,0).    (2)

The output support contains every possible bracket monomial and (0,0). Chain rule, with J=F_z G_t-F_t G_z, gives the COMPLETE identity

    J(P(X,Y),Q(X,Y))+H*kappa*t^(R-H-1)
        =-H*t^(R-H-1)*(J_xy(P,Q)-kappa)(X,Y).              (3)

This is valid over an arbitrary Q-algebra, including nilpotents and zero centers.

There is a polynomial coefficient left inverse to T on its full source image. Substitute z=(x-A(t))*t^-R; every source column becomes x^i*t^-Hj. Extract those coefficients to define D. All binomial coefficients and center polynomials remain polynomial, and DT=Id. No A coefficient, matrix minor, or root discriminant is divided by.

It follows that the ideal generated by all chart coefficients in (3), modulo the graph equations, equals the ideal generated by all rows (2). One containment follows from (3); the other follows by its explicit coefficient decoder and division by the nonzero INTEGER -H. This is stronger than equality of geometric zero sets and commutes with arbitrary base change.

The same graph argument applies to the endpoint dictionaries: eliminate only variables whose equation is literally v-f(remaining variables)=0 or is obtained by a PROVED invertible coefficient transform. It never permits projecting just the terminal contact coordinates and taking their image closure.

## 3. Full nonlinear propagation, preserving the mark equations

At a constant-source contact put s=mD, q=nD, S=s+q. Let the support-complete chart have lower component bounds L_F,L_G, so

    F=sum_(i=0)^L_F f_i(z)t^(s-i),
    G=sum_(j=0)^L_G g_j(z)t^(q-j), f_0=h,g_0=k.

Its full Jacobian row r is

    sum_(i+j=r) ((q-j)f_i'g_j-(s-i)f_i g_j').             (4)

All rows 0<=r<=L_F+L_G are retained. In particular after the last component variable has entered, the remaining rows are still nonlinear compatibility equations. The original p,q vectors and equation (1) remain in the ring throughout: causality of (4) is NOT independence of source coefficients at successive rows.

For a new variation f,g at drop r define

    U=q*k*f-s*h*g, V=h'*g-k'*f.

Direct differentiation gives

    L_r(f,g)=U'+(S-r)V.                                 (5)

The matrices [[h',s*h],[k',q*k]] and [[q*k,-s*h],[-k',h']] are mutual adjugates with determinant C=q h'k-s hk'=-H*kappa. These identities were independently reconstructed in R10-01 005 and R10-02 012; they are credited there, not claimed as new here.

After the justified kappa localization, put U=C*u,V=C*v. Then

    f=h'*u+s*h*v, g=k'*u+q*k*v,
    L_r=C*(u'+(S-r)v).                                  (6)

Equations (1), all original marks and the complete row support must still be imposed on the resulting f,g. Formula (6) alone is NOT an obstruction: every unmarked polynomial source w has a polynomial preimage, by u=integral(w/C),v=0, for every r including r=S. The antiderivative has a free constant, retained as a variable. This proves exactly why a dual annihilating the UNRESTRICTED local row space cannot exclude contact.

The allowed marked row module, its affine forcing from already assigned whole source columns, and the nonlinear lower-row products are the objects that can obstruct (4). At fixed contact with constant coefficient matrices, 004 gives a complete example: lower completions pass the first twelve rows but five later marked compatibility polynomials generate 1.

## 4. Unit-pivot elimination preserves the FULL incidence ideal

Let R0 be any commutative ring, I an ideal of R0[x_1,...,x_n,y], and suppose one defining equation is u*y-f(x), where u is a PROVED unit of R0. Then substitution y=u^-1 f identifies the quotient by that graph equation with R0[x], and carries every other equation of I to its substituted value. Membership of 1, and saturation by a distinguished kappa, are preserved under this ring isomorphism.

Applying this repeatedly proves the soundness of the exact rowwise elimination used in 004. It is important that the matrices there have entries in a fixed quadratic FIELD: every nonzero pivot is a unit on all remaining a,b,c strata. In the universal ring B of section 1 the analogous nonzero symbolic entry need not be a unit. It must remain unevaluated, or a complete zero/nonzero split must be certified and glued as below. A generic field calculation is not a universal proof.

If a complete set of later equations survives after finitely many proved unit pivots, that is a genuine residual incidence ring. It is not an image closure or a claim that the residual is nonempty. The finite number of full source coefficients and rows bounds the elimination work, but does not by itself prove a contradiction.

## 5. All-strata certificate gluing, with an explicit exponent

**Lemma.** In any commutative ring R let I=(E_1,...,E_s). Suppose explicit identities give

    1=U+aH, U=sum B_i E_i,
    a^N=sum Q_i E_i, N>=1.

Then

    1=sum_i [B_i*sum_(j=0)^(N-1)(1-U)^j + H^N Q_i]*E_i. (7)

**Proof.** The right side equals U*sum_(j=0)^(N-1)(1-U)^j+(aH)^N
=1-(1-U)^N+(aH)^N=1. No reducedness, field, or nonzero-a assumption is needed. QED.

Thus a polynomial certificate on the closed a=0 stratum and a denominator-cleared certificate on the open a!=0 stratum can be lifted to one full incidence certificate without losing the zero stratum or its nilpotent thickenings. The closed certificate must be LIFTED as 1=U+aH, not merely asserted pointwise. The open certificate must be CLEARED as a^N in I, not used after silently declaring a a unit. Both requirements are verified exactly in 004; its exponent is N=36.

More generally, work first in R[kappa^-1], retaining every other actual nonzero normalization as an explicit inverse equation. Repeated applications of (7), together with graph-elimination identities, produce a finite expression 1=sum A_i E_i there. All A_i use finitely many powers of kappa^-1. Multiplying by a sufficiently large explicit kappa power yields

    kappa^M=sum A_i^0 E_i in R, A_i^0 in R.              (8)

When expressions are represented modulo additional graph equations, lifting (8) includes their explicit remainders as further incidence generators. This is the required source-fibre saturation certificate, not an appeal to generic rank or an unrecorded radical computation.

The lemma supplies a verified method of COMBINING certificates; it does not assert that every remaining contact branch has one. That existence/production is the unresolved universal step.

## 6. Hostile controls and exact evidence boundary

- R9-02 descended non-Keller pair: (2)-(3) retain kappa*(xy^4-1), including both chart residual rows +1 and -10 in the translated chart. The genuine first-row repair of 002 is accepted at its finite prefix. The later fixed-contact certificate excludes its ENTIRE legal completion fibre, not just that example or its fixed defect.
- R10-02 projection trap z=a*f at a=0: keeping f and z-a*f before imposing contact preserves the decisive equation. Only the full graph is eliminated; its selected-coordinate image closure is never substituted.
- Completion/finite-prefix controls: every original source column and its forced descendants is present. A successful finite prefix is not called a solution. A contradictory prefix with an explicit ideal certificate is sufficient for exclusion.
- Zero-Jacobian compositions: C=0 is retained in the unsaturated incidence; (6) is invoked only on the expressly requested kappa!=0 stratum. No theorem claims to exclude a zero-source composition by its nonzero-contact formula.
- Abhyankar-type control with nonconstant angular source: (4)-(5) remain algebraic identities, but C is not replaced by a unit constant and its zeros are not inverted. It fails the exact constant-source contact hypothesis rather than being misclassified by leading support.
- Repeated/nonprimitive faces and deck characters: (1)-(3), (4)-(5), graph elimination and (7) do not divide by a root difference, root multiplicity parameter or generic minor. Effective indices are not identified with cover degree. All incoming factor and endpoint equations stay in the incidence.
- Both global-defect scalar strata: the complete Delta=G^m-Lambda*F^n may be retained by graph equations. Neither beta_global=0 nor beta_global!=0 sets unspecified lower Delta coefficients to zero. No source obstruction is inferred merely from its leading face.

## 7. Exact remaining obligation

For every actual set of labels in section 1, after only incidence-preserving reductions, prove that the complete marked row equations force the unit ideal after kappa saturation, or supply a well-founded construction of certificates covering every residual coefficient stratum. The fixed-sector certificate establishes this for 004 only. The unrestricted local row operator is surjective, so an attempted proof that uses only (6) has discarded precisely the decisive source restrictions.

No universal nonvanishing functional, all-contact unit-ideal certificate, or equivalent H9/H10 merger has been proved in this packet. Accordingly it supplies neither UniversalCollapse nor unrestricted JC2. It supplies the exact full-source ring, admissible reduction and gluing rules, and one independently replayable complete-source exclusion on which a universal propagation theorem can be tested.
