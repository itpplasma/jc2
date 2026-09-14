# The family residue constraints as a polynomial differential identity

Reviewed 14 September (Claude Opus, independent, own oracle of 27 checks from the definitions; log `controller-uniform/reviews/h2ii-resj-astra-opusreview.md`): CONDITIONAL-PASS under (Piv_j) (reviewed on main), r-collapse and the audited chart inputs for the chart implication, and the note's own hypothesis (C_d): the dictionary Theorem (14) with its converse, Lemmas 1-2, (11), (13) and the j = 2, 3 certificates hold at the claimed scope; (C_d), i.e. A'(0) = 0 for every polynomial solution of the normalized GGV system at degree d >= 5, is by (14) a verbatim restatement of (Res_(d-1)), so the note reformulates the open gap in GGV coordinates and does not narrow it; one under-cited step (the high-row lemma in the (s,z) pencil chart, elementary for j >= 2) noted. Status after review: PROVED HERE at scope for the dictionary; (Res_j) for j >= 4 OPEN.

14 September 2026, Astra worker, packet A5 uniform. Base:
b1fe632896b175e7e83ebaa584e65d01fc8e2b91.
Terminal status: **CONDITIONAL on the coefficient rigidity (C_d) below,
uniformly for d>=5**. No uniform proof or counterexample is supplied.
**AUTHOR PROOF** of the exact equivalence (Res_j) <=> (C_(j+1)), using
the supplied (Piv_j), and of the polynomial-pencil reduction establishing
that equivalence. The uniform gap is still j=4, (m,n)=(9,13).

The reduction identifies the strength of the proposed endgame:
(Res_j) asks for mu2=0 in the corrected normalized GGV polynomial
system, whereas Route B asks for mu0=0. The nonhomogeneous terms
are included in the dictionary. A proposed quadratic certificate is
refuted already at j=3; a cubic certificate proves that fixed case.
There is no status promotion and no claim on r-collapse, B>20, or JC2.

    TERMINAL CLAIM: for every j>=2, m=2j+1, n=3j+1, nu=n/m, BOTH roots
      x of b_4(nu)=0, and all complex free modes, R_e=0 (2j+2<=e<=4j)
      implies P_1=0, where P_1=[v^-3]I_1 after the homogeneous pivots.
      The free modes are c_(3j),...,c_(2j+2),c_(2j), with weights
      1,...,j-1,j+1, including every zero-coefficient stratum.
    ESTABLISHED: finite-moment-coordinates-all-m.md section 2;
      h2ii-general-m-endgame-opus-20260914.md sections 3-6, including
      its reviewed integrality bridge; h2ii-family-equality-endgame-opus-
      20260914.md sections 1-4 with both review corrections;
      h2ii-family-uniform-fable-20260914.md sections 2-4 supplies (Piv_j),
      now reviewed on main; its formulas match the frozen base.
      The chart implication retains
      r-collapse as a hypothesis. No new perfect-power inference is used.
    FIRST GAP: (C_d), precisely A'(0)=0 for every polynomial solution
      of (9) with (11), d>=5. Equivalently (Res_j), j>=4.
    FALSIFIER: such a solution with A'(0)!=0, or a common zero of all
      R_e with P_1!=0. None is found. P_1^2 outside the ideal is NOT one.
    FORBIDDEN INFERENCES: finite j as universal proof; omitting a root,
      lower mode, constant, or H/alpha zero stratum; r-collapse as proved;
      Groebner bases over Q; Laurent-in-s steps; mu0=0 implies mu2=0.
    CHECK: check_h2ii_family_resj_astra.py; direct moments with all modes,
      independent power recurrence, direct Jacobian, symbolic identities
      in nu and independent jets, exact coefficient certificates at j=2,3.
      --full adds j=4 construction only. Each invocation stops at 58 s.

## 1. The finite polynomial pencil

Set z=1/v and delta=1 using the reviewed nonzero-delta weight action.
Use the legal late pivot [z]I_(k+j+1), k=1,...,j-1, whose coefficient
on c_k is -k (Fable section 4). This is the always-nonzero row,
including x=1/5 at j=2. Earlier pivots are those of (Piv_j).
Changing a legal pivot preserves the common zero locus; P_1 is fixed
earlier, at weight 2j+1, so is unchanged.

The pole caps and descent, already proved in the reviewed notes, give

    F(s,z)=f(s)+z B(s)+x z^2(s-H),       B(H)=-x alpha.             (1)

Here f is monic of degree m, has no s^(m-1) term, and f(0)=0;
B is monic of degree j+1. The last equality and the coefficient of
z^2 are exactly the two negative-v coefficients of F(N,v),
N=H+alpha*v-v^2. No other descent condition replaces them.

For G=sum c_k[F^(k/m)]_+, every monomial of z-degree q has root
weight at least jq. Its s-degree is therefore at most k-jq.
Since k<=n=3j+1<4j, G has z-degree at most three, and

    G=U(s)+z V(s)+z^2 W(s)+z^3 T(s),
    deg_s(U,V,W,T) <= (3j+1, 2j+1, j+1, 1).                     (2)

Here c_n=1 and every c_k with 1<=k<n, m not dividing k occurs.
The constants a_i=I_i(z=0) were retained
and solved in the z^0 moment rows; differentiation below does not
set them to zero. Only the established constant translations of F
and additions of a constant or scalar multiple of F to G are normalized.

Write b_r(a)=[t^r](1+t+x*t^2)^a and tau=b_3(nu). At the tied point,

    [z^4]I_(j+2)=-m*b_4(nu),
    5[z^5]I_2=x*tau+8*b_4(nu).                                (3)

These follow by multiplying sum_(r=0)^3 b_r(nu)t^r,
m+(j+1)t+x*t^2, and (1+t+x*t^2)^(-i/m), extracting t^4 or t^5.
The checker verifies both identities symbolically with
m=1/(3-2nu), j=(nu-1)/(3-2nu). Thus kappa=x*tau on either root.
Neither factor vanishes: b_4(nu;0)!=0, and at x=-(nu-2)/6,
where tau would vanish,

    b_4=-nu(nu-1)(nu-2)(2nu-1)/72 != 0,   7/5<=nu<3/2.

## 2. The two remaining Jacobian defects

**Lemma 1 (all j>=2).** After the pivots, before imposing R_e,
put y=s-H. Then (1)-(2) take the form

    F=f(y)+z B(y)+x*y*z^2,
    G=U(y)+z V(y)+z^2 W(y)+tau*y*z^3,
    J_(y,z)(F,G)=kappa*y*z^4-kappa*alpha*z^3+rho*z^2
                 +(sigma+E_1(y))*z+eta+E_0(y),                 (4)

where rho=3P_1, E_0(0)=E_1(0)=0, deg E_0<=j, deg E_1<=j-1.
The full residue constraints vanish iff E_0=E_1=0.
Also B(0)=-x alpha and B'(0)=0. Here f has been shifted as well;
the depression condition used in the proof is in the original s.

Proof. Write Z_r=[z^r]J before shifting s. The high-row normal form
gives deg_s J<=m-2. The divergence identity gives

    d_z I_i=Res_s(F^(-i/m)J).                                  (5)

Let H_(i,r)=[z^r]F^(-i/m). The root-weight bound used for (2) gives
deg_s H_(i,r)<=-i-jr, while H_(i,0)=f^(-i/m).
The late pivots [z]I_i=0 for i=j+2,...,2j and the unit-triangular
residue pairing force deg Z_0<=j.
Next [z^2]I_i=0 for i>=j+1: H_(i,1)Z_0 has degree <=-i<-1,
so the pairing forces deg Z_1<=j-1. All these rows are pivots.

For [z^3]I_i, i>=1, the extra terms in (5) have degrees
deg(H_(i,1)Z_1)<=-i-1 and deg(H_(i,2)Z_0)<=-i-j, both <-1.
The pivot rows for i>=2 force Z_2 constant; i=1 gives Z_2=3P_1.
For [z^4]I_i and [z^5]I_i, every product involving an earlier Z_r
again has degree <-1 by the displayed bounds. The pivot and leading
rows yield Z_3=-kappa*alpha, Z_4=kappa*(s-H). For the latter, the
two nonzero pairings are kappa at i=2 and -kappa*H at i=1; the
absent s^(m-1) term makes Res_s(s f^(-1/m))=0.
No residual row R_e was used. Directly Z_4=3xT-2x(s-H)T';
since deg T<=1, (3) gives T=tau(s-H).
After shifting, the z^3 equation is

    tau(3yB'-B-beta)+2x(W-yW')=0,    beta=B(0)=-x alpha.         (6)

Its linear coefficient is 2tau B'(0), proving B'(0)=0.
Define sigma=Z_1(H), eta=Z_0(H) and subtract them to obtain (4).
If all R_e vanish, the complete moment pairing forces E_0=E_1=0.
Conversely those vanishings give, by (5), every homogeneous moment
row and hence every surviving post-pivot constraint. This includes
the exceptional [z^2]I_2 constraint at (j,x)=(2,1/5). QED

The coefficients of E_1 at y^1,...,y^(j-1) have weights
3j,...,2j+2; those of E_0 at y^1,...,y^j have weights
4j,...,3j+1. There are exactly 2j-1 constraints of the required
weights. On their zero locus sigma=2[z^2]I_1 and eta=[z]I_1.
Before imposing them, sigma and eta mean the actual Jacobian
constants in (4), not substituted source coefficients.

## 3. A scalar identity for all the constraints

The z^2 equation of (4), together with (6), is

    3tau*y*f'+2B'W-BW'+xV-2xyV'=rho.                           (7)

Define the polynomial A and four scalars

    A=(x^2*y*V-x*B*W)/tau+3B^2/4,
    mu3=beta,  mu2=x*rho/tau,  mu1=x^2*sigma/tau,
    mu0=x^3*eta/tau.                                           (8)

Let E be the left side minus the right side of

    6(A-B^2/4+mu3*B/4-mu2*y/6)^2
      =4yAA'+6(mu3*B/4-mu2*y/6)^2
        -mu2*y*B^2+3mu1*y^2*B-6mu0*y^3.                       (9)

**Lemma 2 (polynomial identity).** Equations (6)-(7) imply

    E=-(3x^2/tau)y^2(2xy E_0-B E_1).                           (10)

Here E_0=f'V-BU'-eta and
E_1=2f'W+B'V-BV'-2xyU'-sigma. To verify (10) without eliminating
any coefficient, put D=BW-xyV, P=4xD/tau-3B^2=-4A. If L=-8E
and E_2,E_3 denote the errors in (7),(6), collection gives

    L=(24x^2*y^2/tau)(2xy E_0-B E_1)
       +(16x^2*y*D/tau^2)E_2
       +(12B^3/tau-24xBD/tau^2)E_3.

Expanding P'=4x(B'W+BW'-xV-xyV')/tau-6BB' proves the identity.
The checker verifies it with f',U',B,B',V,V',W,W' independent.

**Corollary (exact scalar reduction).** All R_e vanish iff E=0.
Indeed (10) and Lemma 1 give one direction. For the other, E=0
implies 2xyE_0=BE_1. The left side has degree <=j+1 and B is monic
of degree j+1, so a nonzero E_1 would be constant; E_1(0)=0 excludes
that case. Hence E_1=E_0=0. This uses no division by B(0).
More precisely, the coefficients [y^N]E, 4<=N<=2j+2, generate
the same ideal as the coefficients of E_0,E_1: descending from
N=2j+2 to j+4 recovers E_1 by B's monic leading coefficient, then
N=4,...,j+3 recovers E_0. The y^3 coefficient is redundant.

The initial conditions hold even before R_e are imposed:

    B(0)=mu3, B'(0)=0, A(0)=-mu3^2/4,
    A'(0)=mu2, mu3*A''(0)=-6mu1.                               (11)

For completeness, (6) gives W(0)=tau*beta/x and
W''(0)=5tau B''(0)/(2x). Equation (7) at zero gives
rho=xV(0)-beta W'(0); its derivative gives
xV'(0)=3tau f'(0)-tau beta B''(0)/(2x). Substitution in (8)
proves A''(0)=6x f'(0)-3beta B''(0) and
mu1=-x beta f'(0)+beta^2 B''(0)/2, proving (11), also at beta=0.

## 4. The full normalized GGV dictionary

Equation (9) is exactly the corrected normalized equation (3.8)
in ggv-b16-ode-opus-20260914.md sections 0-2. This identification
is verified algebraically here; no literature applicability is assumed.
Set X=xz and, with the shifted arguments ordered (y,z), put

    Q(X,y)=x F(y,X/x)=X^2*y+X*B+x*f,
    P(X,y)=(x^3/tau)G(y,X/x)=X^3*y+(x/tau)W*X^2
                              +(x^2/tau)V*X+(x^3/tau)U.

On R=0 their bracket in the order (X,y) is
[P,Q]=X^4*y+mu3*X^3+mu2*X^2+mu1*X+mu0. Formula (8) is
A=y*p1-B*p2+3B^2/4 in the coefficients of this P.
The changes are polynomial with polynomial inverses since x*tau!=0.
In particular

    d=deg B=j+1,          mu2=(3x/tau)P_1.                     (12)

This dictionary has a polynomial converse, so its coefficient
rigidity does not conceal a smaller family of ODE solutions.
Given polynomials q,A satisfying (9) and (11), q monic of degree d>=3,
construct p2, p1, q0, p0 as follows:

    2(p2-y*p2')=mu3+q-3yq',
    p1=(A+q*p2-3q^2/4)/y,
    3y*q0'=mu2-2p2*q'-p1+q*p2'+2y*p1',
    2y*p0'=2p2*q0'+p1*q'-q*p1'-mu1.                          (13)

The first equation has a polynomial solution because q'(0)=0;
[y]p2 is arbitrary and p2(0)=mu3. The second numerator vanishes
at zero by A(0). The third does so by A'(0)=mu2. The fourth
constant numerator is -mu3*A''(0)/6-mu1=0, by (11).
Thus q0',p0' and their integrals are polynomials, with both
integration constants retained. These are precisely the X^3,X^2,X
bracket equations. The jet identity at x=tau=1 reads
E=-6y^3(p1*q0'-q*p0'-mu0); (9) gives the remaining equation.

Leading degrees in (9) force deg A=2d: if deg A=r>2d, the
uncancelled A^2 coefficient is 6-4r!=0; if r<2d, the q^4 term
cannot cancel. If lambda=[y^(2d)]A, then

    (64d-48)lambda^2+24lambda-3=0,
    x=((4d-3)lambda+3(2d+1)/4)/(3(2d-1)),
    nu=(3d-2)/(2d-1),          tau=b_3(nu;x).

To check the degrees in (13), put gamma=(3d-1)/(2(d-1)),
ell=lambda+gamma-3/4. Its leading coefficients are

    [y^d]p2=gamma,     [y^(2d-1)]p1=ell=x^2*nu/tau,
    [y^(2d-1)]q0=((4d-3)ell-d*gamma)/(3(2d-1))=x,
    [y^(3d-2)]p0=(2gamma*x*(2d-1)-(d-1)ell)/(2(3d-2))=x^3/tau.

Substituting the quadratic for lambda proves these identities and
b_4(nu;x)=0; the checker verifies them symbolically in d. The
affine formula for x covers both roots, and x*tau!=0 by section 1.
Consequently F(y,z)=Q(xz,y)/x and G(y,z)=tau*P(xz,y)/x^3 have
exactly the degrees and tied coefficients of (1)-(2). Depress f by
y=s-H and choose the q0 integration constant to make f(s=0)=0.
Set alpha=-mu3/x; B(H)=-x alpha supplies both descent conditions.
The high-row lemma gives G=sum c_k[F^(k/m)]_+ with constant modes;
the free [y]p2 adds a scalar multiple of F to G and the p0 constant
adds a constant, so both normalizations are lawful. All moments
have the required homogeneous rows, and (Piv_j) places their
coefficients in its free-mode chart with R=0. This proves the
converse of (12), modulo exactly those constant normalizations.

Define **(C_d)**: every solution of (9) and (11) with q,A in C[y],
mu0,...,mu3 in C, and q=B monic of degree d has A'(0)=0.
Sections 1-4 prove

    (Res_j) at both leading roots  <=>  (C_(j+1)),   j>=2.       (14)

For the full source equations written with delta=1 one gets
mu2=x^2, mu1=mu3*x^2, mu0=-x^4. Those nonhomogeneous values were
not imposed in proving (14). The y^3 coefficient of (9) gives
mu0=mu2*A''(0)/6. It proves that (C_d) implies Route B's mu0=0;
it does not prove the reverse implication. No coverage theorem or
status of the original plane target is changed here.

## 5. Exact finite certificates and a failed uniform candidate

A possible sufficient identity, with the exponent itself unproved
uniformly, is

    (N_j)  P_1^j=sum_(e=2j+2)^(4j) H_(j,e)*R_e,
           wt H_(j,e)=j(2j+1)-e.                              (15)

The checker constructs these certificates by coefficient linear
algebra and verifies their products against the original moments:
j=2, x=1/5: 5 columns, rank 3; x=2/5: 5 columns, rank 4;
j=3, both roots: 65 columns, rank 36. This independently proves
(Res_2) and (Res_3), including every zero stratum, without a
resultant decision. It gives no conclusion for any larger j.

Prediction that failed: P_1^2 should already lie in the ideal at
j=3. At weight 14 there are 20 monomials and 18 columns from the
five generators of weights 8,...,12. The coefficient matrix has
rank 18 and gains rank 19 upon adjoining P_1^2, at BOTH roots.
The checker independently rechecks these ranks with dense field
linear algebra. Since the ideal is graded, higher-degree
multipliers cannot repair the missing homogeneous identity.
Thus a universal quadratic certificate is refuted; (Res_3) is not.
The subsequently predicted cubic certificate succeeds. This does
not justify extrapolating the exponent j in (15).

Other predictions matched: the direct pencil bounds, B'(H)=0,
all identities in (3), (10)-(13), the three exceptional sources,
and all mode/constraint counts. Default checks cover both roots at
j=2,3. --full constructs both j=4 systems and verifies the same
identities; it makes no (Res_4) decision. The full run took 14.7 s;
no algebra invocation exceeded one minute. The prose check also passed.

## First gap

The unsupported identity is **A'(0)=0 in (C_d), for all d>=5**,
with (9) and (11) and both leading coefficients retained. Equivalently
mu2 must vanish, or P_1 must vanish on the residue zero locus.
The first member not decided by this worker is d=5, j=4. The general-m Key
Lemma does not close this gap: (13) reconstructs all lower modes,
which can contribute at exactly the relevant orders. An argument
applying the pure highest-mode lemma to that reconstruction would
discard them. No uniform sign or initial-form argument is proved.

An explicit coefficient certificate such as (15) would suffice,
but no formula for H_(j,e) for j>=4 is supplied. The quadratic
version fails one degree family earlier, at j=3. The proven
conditional suffix is: (C_d), or (N_(d-1)), gives (Res_(d-1));
then (Piv_(d-1)) and the reviewed source kappa/3 exclude that
family member under r-collapse. No extra model or host was used.

## Controls

- Both roots are retained: x maps affinely and bijectively to the two
  scalar-ODE leading coefficients. The checker treats both embeddings.
- Every lower mode and every a_i is present in the direct construction.
  The inverse construction keeps the q0,p0 integration constants and
  exposes only the already lawful constant normalizations.
- No division by H, alpha, or mu3 occurs. In particular mu3=0 forces
  mu1=0 through the corrected fifth condition, without forcing mu2=0.
  The three H/alpha cases and all three exceptional I_1 sources remain.
- Degree-zero hostile control: q=beta, A=-beta^2/4+mu2*y solves (9)
  with mu1=mu0=0 and arbitrary mu2, satisfying (11). It is outside
  d>=3 and refutes a degree-free version of (C_d). The checker retains it.
- The j=2, x=1/5 surviving family c6=0, c4 arbitrary becomes the
  valid GGV family q=y^3+beta, A=-q^2/4, mu2=mu1=mu0=0.
  A mechanism forcing every free mode to zero would be false there.
- Abhyankar C=X^2 Y(Y+1)^3, D=XY(Y+1) has J(C,D)=C (direct check).
  Our new steps are polynomial residues, degree bounds and identities;
  they contain no perfect-power inference. The upstream exclusions
  remain the reviewed general-m note section 10 and the B16 audit A.4,8:
  completion has the wrong top form; the finite-row family fails the
  leading form/source; (32,48) fails J_11; the extreme-row control fails
  row 2; the stated automorphisms have different top forms. None enters
  this finite pencil by an omitted hypothesis.
- Jacobian-zero compositions have kappa=0; they cannot reach delta=1,
  x*tau!=0. They are not excluded by an argument about the zero locus
  alone. All new coordinate changes are polynomial in s,z;
  no Laurent-in-s family replaces a polynomial one.
