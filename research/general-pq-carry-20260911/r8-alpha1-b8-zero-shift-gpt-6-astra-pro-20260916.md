# R8-8 lemma 7: full b=8 zero-shift exclusion and a quintic certificate

AUTHOR PROOF, unreviewed. Work in characteristic zero at ANY actual R4 profile
of the label b=8, P=5, K=3, L=8, a=2, c=5, e=1, Q>=1, 5 not dividing Q.
Thus m=3Q+2, n=8Q+5, R=8Q+5, D=9Q+5, E=7Q+5, and x3*beta8!=0.
Keep the ENTIRE unmarked coefficient envelope (8.1), every profile root and
middle-zero stratum, and the full equation J(F,G)=chi*(r+sigma*v)^6, chi!=0.
The root-shift parameter tau is ZERO in this theorem, explicitly; no inference
about tau!=0, the b=4 label, or K>=4 is made. No source-congruence condition or
sparsity of the 5-divisible coefficient modes is imposed. Original literal
marks can only restrict this now empty unmarked system. Normalize the nonzero
epsilon by the R4 target scaling. The branch title alpha=1 is the chart
exponent; it is not an assertion that the separate root shift tau equals 1.

## Working packet

TERMINAL CLAIM: all-label K>=3 completion emptiness, uniformly in Q.
ESTABLISHED: reviewed R4 sections 5-8; R6 squarefree profile theorem;
R7 nonunit-slope kernel and b=8 eta=0 exclusion (AUTHOR PROOF);
R8 exact gauge slice and nonlinear contraction (AUTHOR PROOF).
FIRST GAP addressed: the nonzero eta=[r]F(r,0) stratum left in R7.
FALSIFIER: a bounded completion with eta*sigma!=0; a 5-divisible mixed mode
contributing to the low row but missed by the full coefficient formula.
FORBIDDEN: project the nonlinear system to source weights; omit tau=0 or
eta=0; use the uncorrected fixed-Hamiltonian transport; infer uniformity
from finite profiles. CHECK: checks/check_r8_alpha1_b8_zero_shift.py.

All cited files below are in research/general-pq-carry-20260911/:
* r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914.md, section 8;
* r7-6-nonunit-slope-kernel-gpt-6-astra-pro-20260915.md, Theorems 1-2,
  sections 3-4 (the eta=0 theorem is cited, not reproved as a new result);
* r7-6-k3-source-jets-gpt-6-astra-pro-20260915.md, section 3;
* r7-6-source-grading-gpt-6-astra-pro-20260915.md, Lemma 3;
* r8-alpha1-nonlinear-contraction-gpt-6-astra-pro-20260916.md, Theorem 6.
The last is on this worker branch; the R7 inputs are unreviewed author proofs.
A concurrent branch delivery, r8-alpha1-sourced-lifting-b8-q1-gpt-6-astra-pro-20260916.md,
Theorem 3, excludes Q=1 for every tau at AUTHOR PROOF scope. That fixed-Q
result is retained and not reproved here; our new quantifier is every Q at tau=0.

## 1. New low-row identity and the completed stratum

Write x=x3 and y=beta8. The lowest-v face terms are x*r^2*v and y*r^5,
so direct differentiation gives chi=-5*x*y. Target translations remove
F's and G's constants without affecting any derivative or the envelope.
The precise statement is:

**Theorem 7.** After exact elimination of earlier coefficient blocks, the
original Jacobian coefficient of r^3*v is

    [r^3 v] (J(F,G)-chi*(r+sigma*v)^6)
       = -(72600/254449)*y*eta*sigma^2.                    (1)

This identity holds with EVERY 5-divisible shape parameter free, modulo
only the selected constant-pivot equations used for the reconstruction.
In particular every actual completion has eta*sigma^2=0. Combined with
R7's full eta=0 exclusion, there is NO full completion with sigma!=0,
for any Q or any profile of this label, when tau=0.

More strongly, for the exact gauge-fixed residual ideal J_prof of R8
Theorem 6, specialized at tau=0,

    sigma^5 belongs to J_prof.                            (2)

The exponent 5 is uniform here in Q and the profile. This is a DIFFERENT
system from B16; no fixed-exponent statement about its b variable is made.

## 2. Why arbitrary mixed modes cannot enter the selected coefficients

Use coefficient deficit 5d-Ri+Qh for a monomial r^i v^h in coordinate d.
R7's complete non-5 kernel theorem, or the later full-kernel contraction,
expresses every coefficient polynomially in:

    p: kernel parameters of positive weights divisible by 5;
    eta: weight E=7Q+5; sigma: weight D=9Q+5.              (3)

The sole non-5 kernel has primitive r^6 and can be normalized so its
F(r,0) coefficient is literally eta. The rectangle gives deg_r F(r,0)<=1;
hence F(r,0)=eta*r after the constant translation. No eta division occurs.
The parameterization (3) is exact polynomial elimination WITH all remaining
compatibility equations, not an assertion that arbitrary parameters solve
those equations. In particular no 5-divisible mode is assumed zero.

A coefficient of weight W is a sum of eta^i sigma^j p-monomials with
W-iE-jD a nonnegative multiple of 5. Since 5 does not divide Q, reduction
modulo 5 gives the equation 2i+4j = W/Q mod 5 (the right side means the
coefficient of Q modulo 5 in the affine integer W, not division of integers).
For the weights needed here the complete list is:

| W | permitted dependence |
|---|---|
| Q, R | zero |
| E | a scalar times eta |
| D | a scalar times sigma |
| 2R=E+D | a scalar times eta*sigma |
| 2D | a scalar times sigma^2 |
| 3D | a scalar times sigma^3 plus eta*Phi(p), wt(Phi)=20Q+10 |
| E+2D=25Q+15 | a pure-p polynomial plus a scalar times eta*sigma^2 |

For completeness this is a finite all-Q argument, not interpolation: for
W<=3D one has i<=3, j<=3, since 4E>3D. Checking those sixteen pairs in the
congruence, then in iE+jD<=W, gives exactly the table. At W=E the same bound
applies. Every remaining weight is a multiple of 5 and belongs entirely to
p; a zero remaining weight makes that factor constant. The table does not
assert that a p-monomial of every listed weight actually exists.

The support bounds further give deg_r F_h<=2 for h=1,2 and deg_r G_h<=5
for h=0,1,2, where F=sum F_h(r)v^h and G=sum G_h(r)v^h.
Consequently the coefficients relevant to the r^3*v row have the form

    F0 = eta*r,
    F1 = x*r^2 + A0*eta*sigma,
    F2 = x*f1*sigma*r + an arbitrary constant,
    G0 = y*r^5 + (y/x)*B0*eta*sigma*r^3 + terms of degree <=2,
    G1 = y*g1*sigma*r^4 + terms of degree <=3,
    [r^3]G2 = y*g2*sigma^2.                              (4)

There is no r term in F1, no r^2 term in F2, no r^4 term in G0, and no
r^5 term in G1. Their weights are R or Q and so the table proves their
vanishing, rather than suppressing them. The constants in F2 and lower
terms in G0,G1 are deliberately unrestricted.

## 3. Source jets and the bounded mixed correction

Put t=rv^8, u=r^(-Q)v^(-R), z=v/r, and

    T(z)=sum_(j=0)^6 [55/(55-9j)] binom(6,j) z^j.

The already proved canonical rational source family is

    Fcan=t^m A(u*T(sigma*z)^(1/11)),
    Gcan=t^n B(u*T(sigma*z)^(1/11)).                       (5)

It satisfies the complete source identity because
55T-9zT'=55(1+z)^6. The first two sigma blocks are polynomial and bounded,
and their bounded homogeneous kernels are zero. The weight table therefore
makes them the actual sigma and sigma^2 parts of ANY completion, even in
the presence of all p and eta modes. Direct binomial expansion gives

    f1=[z]T^(3/11)=45/23,
    g1=[z]T^(8/11)=120/23,
    g2=[z^2]T^(8/11)=217500/19573.                        (6)

It remains to determine the eta*sigma parts A0,B0 in (4). At eta weight E,
the unique normalized kernel is

    Z_F=F0_v/(x*r), Z_G=G0_v/(x*r),                       (7)

where F0,G0 in (7)-(10) mean the full FACE, not their v^0 coefficients.
Let F_D,G_D be the first sigma jets of (5). A bounded solution of the
mixed eta*sigma equations is the pair obtained, for H=F0 or G0, from

    X_H = (H_D)_v/(x*r)
             + 2*(v*H_v-8r*H_r)/(13*x*r^2).              (8)

Here is a full derivation, including the needed top-row correction. For
J(Fcan,Gcan)=chi*(r+sigma*v)^6, the rational infinitesimal pair

    delta H = -chi/(6*x) * {H, r^6+(96/13)*sigma*r^5*v}
                                      /[chi*(r+sigma*v)^6]            (9)

has zero first variation of the Jacobian: the associated one-form is the
exact differential of its Hamiltonian, so its exterior derivative vanishes.
Expanding (9) in sigma gives (7) at order zero and exactly (8) at order one.
This argument requires only the eta-linear terms; it does NOT assert that
the tangent integrates at order eta^2.

To check every bound, the contribution of the h-th profile coefficient
c_h (x_h or beta_h), with v_h=8d-hR and r_h=d-hQ, to (8) is

    (c_h/x)*h*[15*(v_h+1)/23 - 10/13] * r^(r_h-2)*v^v_h. (10)

The h=0 term vanishes, retaining the ENTIRE top-v row. For F the minimum
r_h is 2, and for G it is 5. All remaining exponents are nonnegative,
r degree <d, v degree <8d, and the deficit is 2R>0. Thus (8) really is a
bounded polynomial pair, not a rational ansatz substituted for one.
The weight 2R is not divisible by 5 and is not E, so the cited full
non-5 kernel theorem makes this mixed block UNIQUE. The table ensures
no p-parameter dependence can enter it.

Substitute h=3,v_h=1 for F and h=8,v_h=0 for G into (10). This gives

    A0=480/299, B0=-280/299.                              (11)

The correction in (9) is essential. Keeping only r^6 gives the tempting
values -48/23 and 120/23, but its eta*sigma jet has forbidden v degrees
8m and 8n. That initial candidate was rejected by the complete top bound;
it is NOT used in this proof. The checker keeps it as a failing control.

## 4. The low row, with all other coefficients accounted for

Direct multiplication of the derivatives, before any normalization of the
unspecified terms in (4), gives

    [v]J(F,G) = 2*F0'*G2 + F1'*G1 - F1*G1' - 2*F2*G0'. (12)

In the coefficient of r^3, the two contributions from [r^2]G1 cancel
exactly against each other. A constant in F2 would multiply [r^4]G0,
which is zero; [r^2]F2 and [r]F1 are also zero by section 2. Every lower
term in G0 or G1 has the wrong r degree. Thus (12) gives precisely

    [r^3 v]J = y*eta*sigma^2*(2g2-4A0*g1-6f1*B0)
             = -(72600/254449)*y*eta*sigma^2.              (13)

The source (r+sigma*v)^6 has no r^3*v monomial. Since y!=0 in characteristic
zero, (13) proves (1), including all zero/nonzero p strata. Sigma!=0 forces
eta=0, and R7 Theorem 2 excludes that stratum. This completes the claimed
full-label zero-shift exclusion, not just the source-congruence sector.

## 5. A uniform quintic ideal certificate

We spell out ideal membership, rather than infer it only from pointwise
emptiness. All coefficient expressions above follow from the exact
constant-pivot contraction, so (13) is a residual-ideal element

    U=C0*y*eta*sigma^2, C0=-72600/254449.                  (14)

At weight 3D enlarge the F variation block by the single monomial
r^(-1)*v^4. R7's normalized rational-kernel Lemma 3 says this enlarged
linearized map is injective: its resonance index is 27/5, not an integer.
It follows by elementary linear algebra that a constant row functional
kills the actual polynomial-image columns and takes value 1 on the new
column. It can be constructed by row reduction over the fixed profile
field; no unknown completion coefficient is divided by.

Apply its negative to the lower nonlinear/source residual. The table of
section 2 and the canonical third source jet give an element

    V=A1*x*sigma^3 + eta*Phi(p) in J_prof,
    A1=[z^3]T^(3/11)=215925/3151253, wt(Phi)=20Q+10.       (15)

This is the same obstruction functional underlying R7 section 4, now
combined with the missing low row. For clarity, the nonzero sigma^3
coefficient follows because the canonical third F jet has exactly that
coefficient on r^(-1)v^4, while the third G jet is polynomial. The new
column cannot lie in the polynomial image by the stated injectivity.
The function Phi is an explicitly constructible polynomial from the
finite contraction and the row functional; no assertion that Phi itself
is nonzero or a unit is needed. All other residual rows stay imposed.

Equations (14)-(15) give the exact polynomial identity

    sigma^5 = sigma^2*V/(A1*x) - Phi(p)*U/(A1*C0*x*y).     (16)

All denominators are nonzero constants in the fixed actual profile field.
This proves (2) for every Q and every profile, not just the radical result.
The checker constructs the two retained modular residuals at b=8,Q=1
with ALL seven kernel variables free and verifies (16) by polynomial
arithmetic. It does not run a Groebner basis or infer the universal claim
from that finite computation.

## First gap outside the completed stratum

The b=8 label is now empty for tau=0, uniformly in Q, at AUTHOR PROOF scope.
For Q>1, the tau!=0 stratum remains open; its r^3*v source coefficient is
60*chi*sigma*tau^2 and extra tau-dependent lower coefficients occur.
Nothing in (13) is claimed unchanged there. The unrestricted b=4 label and
K>=4 label types are also not closed. No C_d dictionary is asserted.

## Controls and validation

Checker: 813 checks in 0.855 seconds, no Groebner basis. The exact rational
constants are derived from T, and the corrected mixed jets are differentiated
using every term of actual F_1009 profiles at Q=1,3. Their entire coefficient
bounds and the full canonical source jets through order three are checked.
The coefficient semigroup is independently enumerated through Q=120; its
uniform proof is the finite symbolic case split in section 2, not that run.
The actual modular residual ideal supplies the two-polynomial quintic
certificate, with arbitrary remaining kernel variables, not a sampled zero.
The initial uncorrected Hamiltonian comparison failed the top-v bound and
was repaired before the final predictions and checker were frozen.

Automorphism, Jacobian-zero composition and Abhyankar controls are directly
differentiated; no inference about them is drawn from a leading-perfect-power
claim. This proof uses the FULL admissible profile, top rectangle, low row
and source, not an arbitrary finite prefix. The archived f+alpha*w, Max
finite-row, near-Keller (32,48) and extreme-row coefficient fixtures are
hypothesis audits, NOT replayed lists: no descent is replaced, no leading
bound omitted, and no pair accepted after deleting any residual row. Both
b=3 roots and both mu3 strata belong to a different B16 system and are not
selected or discarded by this b=8 theorem. Independent review and the
repository integration gate remain outstanding; no status promotion.
