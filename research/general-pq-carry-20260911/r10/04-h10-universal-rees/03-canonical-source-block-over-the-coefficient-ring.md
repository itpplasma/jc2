# A canonical raw source block over the coefficient ring

2026-09-15. GPT-6 Astra Pro. **AUTHOR PROOF of the identities and finite
construction below. Universal H10 remains OPEN.**
Base main: 2eee20e8262c66033c8242ba76061f175d71436d.

## 1. Scope, novelty boundary, and the same global coefficients

The reviewed native top-moment identity in
`r3-h10-universal-endgame-gpt-6-astra-pro-20260914.md`, section 1, already
identifies the source primitive through the H6 auxiliary face. This note
reconstructs it without a coefficient fraction field or an angular root
cover, gives a finite POLYNOMIAL matrix on the raw G columns, and identifies
the corresponding first defect coefficient. It does not turn the automatic
top primitive into an H10 obstruction.

In particular this repairs only the coefficient-identification part of
R9-05 notes 07/09/10, not their opposite-end survival gap. No global
polynomial normalization PN is assumed or concluded.

Work in the NATIVE spectral chart x=u*t^rho, y=t^-h. The original polynomial
coefficients, and thus this native pair, are recovered from the translated
U1 pair by the complete inverse-binomial matrix in note 01. Every source
functional below is pulled back by that same matrix to the translated
G_raw; it never independently chooses endpoint germs.

Let A be a commutative C-algebra, possibly nonreduced. Nonzero face scalars
are normalized by their explicitly adjoined inverses; kappa is transformed
by the same target scaling. Assume

    rho>h>=1, a=rho-h,
    r0>s0>=0, W=rho*r0-h*s0,
    R=u^r0 product_i(u^h-lambda_i)^e_i,
    lambda_i units, e_i>0,
    F=R^m*t^(mW)+lower, G=R^n*t^(nW)+lower,
    J(F,G)=-h*kappa*t^(a-1),
    K=mn-m-n, s=mW, q_G=a-s, L_*=KW+a.                 (1)

Here 1<m<n are coprime in the application. The proof below does not require
the lambda_i to remain distinct: their origin product is a unit even on a
collision or a nilpotent thickening. Internal coefficient zero strata are
not discarded. The actual H6 auxiliary face supplies

    E(u)=u*f(u^h),
    W R E'-a R' E=-h R,
    f(0)=1/(s0-r0).                                     (2)

These are equations in A[u], not generic conditions. Normalizing the leading
coefficient of R to one is part of the prescribed face convention.

## 2. A formal coordinate, not an actual column substitution

R is monic, so multiplication by R is injective on A[u]. Put
B=A[u,R^-1]. This is spatial localization only: no fraction field of A is
taken. Introduce

    U=F/(R^m*t^s)=1+O(t^-1),
    T=t*U^(1/s).                                        (3)

The binomial series has coefficients in B and constant term one. Therefore
T=t+O(1) has a unique inverse t=T+O(1), and defines an automorphism of the
formal Laurent series algebra at infinity. By construction

    F=R^m*T^s.                                          (4)

For a finite Laurent polynomial H define

    Pi_q(H)=[T^q] H(u,t(u,T)).                           (5)

This is an A-linear diagnostic on the SAME raw H coefficients. The formal
coordinate and the infinite tails of its powers are not declared globally
polynomial, and are NOT appended as cancelling raw columns.

## 3. An explicit finite formula with no spatial denominators

Fix q!=0 and an upper bound M>=q on the t degree of H. Let D=M-q. For
alpha=-q/s, define polynomials P_d in A[u] by

    P_0=1,
    d P_d=sum_(j=1)^d (((alpha+1)*j-d)
                       *f_(s-j)*R^(m*(j-1))*P_(d-j)),   (6)

where f_i=[t^i]F and missing coefficients are zero. Only nonzero rational
numbers d are divided by. In fact

    P_d=R^(m*d) [X^d](1+sum_(j>=1) f_(s-j)*X^j/R^m)^alpha. (7)

Proof: multiply the coefficient identity for U*(U^alpha)'=alpha*U'*U^alpha
by R^(md). The R exponent in each summand becomes m(j-1)>=0. QED.

Formal residue invariance under T=t+O(1) gives

    Pi_q(H)=Res_t(H*T_t*T^(-q-1))
           =sum_(i=q)^M (i/q)*H_i*[X^(i-q)]U(X)^(-q/s).  (8)

Indeed T_t*T^(-q-1)=t^(-q-1)
[U^(-q/s)-(X/s)U_X U^(-q/s-1)], and the d-th coefficient of the bracket
is (1+d/q)[X^d]U^(-q/s). This is (8).

Consequently the finite polynomial map

    Pcal_(q,M)(H)
       =sum_(i=q)^M (i/q)*H_i*R^(m*(M-i))*P_(i-q)        (9)

satisfies

    Pcal_(q,M)(H)=R^(mD)*Pi_q(H).                        (10)

Every exponent of R in (6),(9) is nonnegative. These formulas are an
explicit polynomial construction over A, including its nilpotents.

For a raw column u^p*t^i, its column in (9) is exactly

    (i/q)*u^p*R^(m*(M-i))*P_(i-q), i>=q;
    0,                                  i<q.            (11)

Taking ALL u coefficients gives an ordinary finite A-matrix. A zero in this
diagnostic does not authorize dropping that column's Jacobian or mark rows.

For the full native rectangle choose M=rho*nU, before imposing G's upper
face marks. This includes every raw column. On the exact marked top stratum
one may use the smaller M=nW because all coefficients above nW are then
specified zero. Neither choice shortens the complete U1 residual window.

## 4. A nonresonance argument valid over nonreduced A

Since

    W-a*r0=h*(r0-s0)>0,

one has 0<a*r0/W<1. For either q=q_G or q=L_* the number q*r0/W is not an
integer. Hence

    W R H'-q R'H=0, H in B  ==> H=0.                    (12)

Proof. At u=0 write R=u^r0 R0 with R0(0) a unit. The map B -> A((u)) is
injective: translation to a formal series and inversion of the unit R0
lose no polynomial coefficient. If H is nonzero, let j be its first nonzero
Laurent exponent. The leading term of the left side has coefficient
R0(0)*(W*j-q*r0)*H_j. The numerical factor is a nonzero complex scalar,
hence a unit, so this coefficient cannot vanish, even when H_j is nilpotent.
This proves (12). No generic root, integral-domain argument, or coefficient
fraction field is used. QED.

## 5. The raw linear first-source theorem

**Theorem 1.** Under (1),(2),

    Pi_(q_G)(G)=-(kappa/m)*R^-m*E.                       (13)

Therefore, for every raw upper cap M as in section 3,

    m*Pcal_(q_G,M)(G)+kappa*R^(m*(M-q_G)-m)*E=0          (14)

as an identity in A[u]. This is a finite linear source block on G_raw.

Proof. Express G=sum_j a_j(u)T^j using (3). The chain rule is
J_(u,T)(F,G)=J_(u,t)(F,G)/T_t. Since t=T+O(1) and T_t=1+O(T^-1), the
right side has top degree a-1 and coefficient -h*kappa. By (4), its left
side is

    m R^(m-1) sum_j (j R'a_j-W R a_j') T^(s+j-1).

The q_G row therefore says

    W R a_q'-q_G R'a_q=(h*kappa/m)*R^(1-m).              (15)

Equation (2) shows that the right side of (13) is a particular solution.
The difference of any two solutions satisfies (12), so it is zero. Formula
(14) follows from (10). Its exponent of R is nonnegative since M-q_G>=1.
QED.

This identity is the rationalized U1 top source moment in a polynomial raw
matrix format. It is not a new independent reason for emptiness: it is a
consequence of the Jacobian equations.

## 6. The nonlinear defect's first source is the same diagnostic

Let Delta=G^m-F^n with the top scalar normalization in (1). Its complete
graph is retained as in note 02. The exact identity

    J(F,Delta)=m G^(m-1)J(F,G)

gives top degree (m-1)nW+a-1 and coefficient
-h*m*kappa*R^(n(m-1)). Repeating the preceding diagonal comparison at
q=L_* yields

    W R C'-L_* R'C=h*kappa R^(K+1),
    C=Pi_(L_*)(Delta).                                  (16)

Equation (2) supplies the particular solution -kappa R^K E; (12) makes it
unique. Thus

    Pi_(L_*)(Delta)=-kappa R^K E
                  =m R^(n(m-1))*Pi_(q_G)(G).             (17)

This is an explicit bridge between the nonlinear first defect source and
the linear raw G diagnostic. It does not put arbitrary defect variables
into the linear Keller cokernel.

Crucially, (17) proves the POLYNOMIALITY OF THIS COEFFICIENT without PN.
It does not prove that the full normalized defect, its other rows, or the
formal commuting corrections have polynomial descent. In original source
coordinates the isolated coefficient is the genuine polynomial

    -kappa * R(x,y)^K * x*y*f(x^h*y^rho).                 (18)

Equation (18) is not an assertion that this is an unmodified row of the raw
Delta after every adapted H9 continuation.

## 7. Exact origin order and opposite-degree consequence

On a geometric fibre with kappa!=0, (2),(17) give

    ord_0 C=K*r0+1.                                     (19)

This is sharper than the native lattice minimum
Kr0+1-h*floor((K*s0+1)/rho). It comes from the source equation, not the
support lattice alone.

If delta=deg f and its leading coefficient is a unit on the chosen stratum,
put D_R=deg R=r0+h*sum e_i. Then

    deg C=K*D_R+1+h*delta.                               (20)

Using the exact native opposite-support notation of R9-05 note 04,
M1+B*W=Ainf*D_R+B*h*Slack, the direct source order and this coefficient's
opposite order are

    I=(m+n)*M1+B*a-Ainf,
    Rcan=mn*M1+B*(K*W+a)-Ainf*(K*D_R+1+h*delta).

Subtracting gives the exact identity

    I-Rcan=h*(Ainf*delta-K*B*Slack).                      (21)

This removes the earlier origin-floor loss and uses the exact degree of
the auxiliary, not only its number of roots. It remains a routing identity.
For off-top corners Slack can be positive. More importantly, the source
coefficient in (17) is a diagnostic of a formal coordinate change, not an
already-surviving class in the saturated raw Rees module. A positive value
in (21) does NOT prove H10.

## 8. Controls and predictions for the next checker

The first native d=4 sanity check directly differentiated (2),(16) for
(m,n)=(2,3),(3,4),(5,7) and found zero residuals. It is only a check.
Before execution of the standalone checker, the predictions are:

1. The polynomial recurrence (6) agrees with independent formal reversion
   of T, including negative Laurent terms, without a fraction field of A.
2. Direct monomial-source differentiation recovers (13),(17) on exact
   rational completion controls; those controls FAIL global descent.
3. A polynomial first coefficient does not make the remaining completion
   polynomial. The checker must exhibit an actual remaining pole.
4. Origin nonresonance survives a dual-number coefficient specialization.
5. The complete H5 reversal/source controls in check_raw_rees.py remain
   unchanged. No H5 or d=4 family exclusion is generalized from them.

## FIRST GAP / PERSISTENCE

FOLLOW THROUGH using (11),(14) as an explicit extra source block of the
SAME complete raw system. The missing universal step is to prove that this
source cannot be realized after all remaining rows and marks, equivalently
that its class survives the saturated, coefficient-stratified Rees image.
The block does not supply its own annihilator. Both endpoints, every lower
row, all H9 equations and the nonlinear defect graph remain in the system.
