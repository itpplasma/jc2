# R7-5: shorter H5 windows and the precise data for a corner lift

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF under the explicitly
listed chart hypotheses; universal H10 and atlas coverage OPEN.**
All fields have characteristic zero. Actual polynomial descent is
load-bearing. The result generalizes the linear defect-detection theorem,
NOT an exceptional-family inconsistency theorem.

## 1. Three fewer finite orders at the H5 shape

Let F,G have the R6 reviewed H5 support and endpoint hypotheses. Write
J=J_xy(F,G), s=m+n, E=3s-2, I=6s+1 and use R6's two operators.

**Theorem 10 (AUTHOR PROOF).** The following system is equivalent to
the complete equation J=kappa:

    [epsilon^r z^l](O_inf+kappa*epsilon^I)=0, 0<=r<=I;
    [delta^r z^l]O_delta=0, 0<=r<=E-3,                    (1)

with every Laurent z coefficient included. Thus the finite source order
itself and the two preceding orders are redundant once the entire
infinity source window is imposed.

Proof. In the toric chart J=sum_l R_l(u)t^l, with R_l polynomial and
u^q_l dividing R_l, q_l=max(0,ceil(l/2)). Both statements follow from
original plane descent. The complete infinity source window forces
R_0=kappa and, for every nonzero R_l with l!=0,

    deg R_l<2l.                                         (2)

Indeed its contribution is -epsilon^(I+2l)R_l(1/epsilon)z^l.
All negative l are already impossible. The finite equations force

    ord_(u=1)R_l>=3l-2.                                 (3)

This follows from delta^(E-3l)R_l(1+delta); polynomiality of the
operator ensures that no negative delta order was silently discarded.
For l>=1, (2) gives degree at most 2l-1, whereas the coprime divisors
u^q_l and (u-1)^(3l-2) require degree at least q_l+3l-2>2l-1.
Thus every such R_l is zero. The converse is immediate from the exact
source chain rules. QED.

For (m,n)=(2,5),(2,7),(3,7), retain respectively finite orders 0..16,
0..22,0..25, and infinity orders 0..43,0..55,0..61. Every spectral row
and all common-coefficient/face equations of the explicit R7 system stay.
There is no extra source scalar at the finite end in (1).

**Sharpness at the polynomial-defect level.** The actual pair
F=x, G=y+xy^2/2 has J=1+xy. Its finite expression is

    delta^E+delta^(E-3)(1+delta)z,

and its normalized infinity expression is epsilon^I+epsilon^(I+1)z.
It passes the whole infinity source window with kappa=1 and all finite
orders below E-3. Thus one cannot universally drop the finite order E-3
using descent alone. This pair has the wrong H5 faces and is not a
counterexample to (1) or to the marked source problem.

## 2. General corner: chain rules, row maps, and every required datum

Use U1's literal chart

    x=u*t^rho, y=t^(-h), rho>h>=1, gcd(rho,h)=1,
    p=rho-h-1, J_(u,t)(x,y)=-h*t^p.                     (4)

Let F,G descend to plane polynomials in the actual marked support.
Then J=sum_l R_l(u)t^l, R_l in C[u]. A permitted monomial u^i*t^l
requires

    i>=0, rho*i-l>=0, rho*i=l mod h.                    (5)

In particular u^q_l divides R_l with q_l=max(0,ceil(l/rho)). The exact
least permitted i from (5) may replace q_l for a stronger bound.

Choose distinct NONZERO finite marked points lambda_nu and integer
endpoint data a_nu,b_nu>0:

    u=lambda_nu+delta^(a_nu), t=z*delta^(-b_nu).

Choose integer pole bounds M_nu,N_nu so that
f=delta^M_nu F|chart and g=delta^N_nu G|chart are polynomials in delta
with Laurent-polynomial coefficients in z. Define

    O_nu=delta*(f_z*g_delta-f_delta*g_z)+M_nu*f*g_z-N_nu*f_z*g.

Direct differentiation gives

    O_nu=h*a_nu*z^p*delta^E_nu*J|chart,
    E_nu=M_nu+N_nu+a_nu-b_nu*(rho-h).                    (6)

At the other end use integers A>0,B>=0 and pole bounds M_inf,N_inf:

    u=epsilon^(-A), t=z*epsilon^B,
    U=epsilon^M_inf F|chart, V=epsilon^N_inf G|chart,
    O_inf=epsilon*(U_z*V_epsilon-U_epsilon*V_z)
                                +M_inf*U*V_z-N_inf*U_z*V.

If U,V are polynomial in epsilon, the exact opposite sign is

    O_inf=-h*A*z^p*epsilon^I*J|chart,
    I=M_inf+N_inf+B*(rho-h)-A.                            (7)

For example, J_(delta,z)(x,y)=-h*a_nu*z^p*
 delta^(a_nu-1-b_nu*(rho-h)), while J_(epsilon,z)(x,y)=
 h*A*z^p*epsilon^(B*(rho-h)-A-1). Multiplying by the two normalization
factors proves (6),(7), including their signs. Division by h*a_nu*z^p
or h*A*z^p only uses a nonzero integer and a Laurent monomial, not a
variable coefficient. If E_nu<0 or I<0, polynomiality of the corresponding
operator already contradicts J=kappa!=0. Below assume E_nu,I>=0.

Here is the EXPLICIT linear defect-to-jet matrix for these data. For the
column u^i*t^l, the normalized finite row r has entry

    binomial(i,k)*lambda_nu^(i-k),
    k=(r-E_nu+b_nu*l)/a_nu in {0,...,i},                 (8)

and entry zero when k is not such an integer. The normalized infinity
column has its sole entry 1 in row

    r=I+B*l-A*i.                                        (9)

Distinct l belong to distinct Laurent spectral rows; the common column
set is exactly the descended defect support, including (5) and all
transported inequalities. Thus (8),(9) are a common-coefficient map, not
independently chosen formal jets.

The corner data entering this matrix are precisely rho,h; the actual
finite defect support and its deck congruences; every lambda_nu,a_nu,b_nu;
M_nu,N_nu; and the ACTUAL opposite endpoint type A,B,M_inf,N_inf. Finite
root multiplicities and leading coefficients enter by determining the
valid pole bounds and the imposed face equations. They are not generic
pivots. The prescribed source multiplier is fixed by (4),(6),(7).

## 3. A multi-endpoint degree theorem

Fix integers 0<=C_nu<=E_nu. Impose the complete normalized infinity
source window through I and, at every finite end, homogeneous rows

    0<=r<E_nu-C_nu.                                     (10)

For l>0 put

    v_(nu,l)=max(0,ceil((b_nu*l-C_nu)/a_nu)).

**Theorem 11 (AUTHOR PROOF).** If, for every positive l in the actual
finite defect support,

    q_l+sum_nu v_(nu,l) >= ceil(B*l/A),                  (11)

then the source window and (10) force the entire equation J=kappa.
Conversely a constant Jacobian satisfies these windows. In particular,
with C_nu=0 the numerical condition

    1/rho+sum_nu b_nu/a_nu >= B/A                         (12)

is sufficient. The exact lattice test (11) may be stronger than (12).

Proof. The full infinity source window gives R_0=kappa and

    deg R_l<B*l/A for l!=0.

For negative l this excludes any nonzero polynomial, including when
B=0. For positive l, the finite window at nu gives
ord_(u=lambda_nu) R_l>=v_(nu,l), by (8) or directly by its substitution.
The distinct nonzero lambda_nu make all these divisors coprime to one
another and to u^q_l. A nonzero R_l would therefore have degree at least
the left side of (11), contradicting the strict degree upper bound.
For C_nu=0, the sum of the ceilings is at least the ceiling of the sum,
so (12) implies (11). No variable determinant is divided by. QED.

At H5 the data are rho=2,h=1; lambda=1,a=1,b=3,M=3m,N=3n;
A=1,B=2,M_inf=6m,N_inf=6n. Taking C=2 gives Theorem 10.
Notice the strict infinity degree bound: it uses the ENTIRE first
sourced order. This is not R6's two-homogeneous-window theorem with
its different strict slope inequality.

## First gap: what an actual atlas lift still requires

For each atlas corner, supply the actual opposite endpoint data and the
regular normalized operators, transport all support/face/deck conditions,
and verify (11). U1's starting corner alone does not supply that opposite
type: its K1/K2 controls have different bottom divisors. Nothing here
identifies them or proves (11) for every atlas corner. Even where (11)
holds, it detects the complete Jacobian from finite windows; nonlinear
inconsistency of the resulting sourced coefficient system remains open.
Thus no unrestricted H10 or JC2 conclusion follows from this theorem.

## Controls and validation

A descended failure of the slope criterion is rho=4,h=1, one finite
end lambda=1,a=b=1, and infinity A=1,B=2. The nonzero defect
R=u(u-1)^2*t^2 descends to x(xy^4-1)^2*y^2. At the finite end it is
(1+delta)z^2, and at infinity it is epsilon(1-epsilon)^2*z^2. Thus it
passes all homogeneous finite rows and is invisible through the infinity
source order. At l=2, the left side of (11) is 1+2=3<4, exactly exposing
the missing degree inequality. It is a defect control, not a marked pair.

The rational expression (u-1)^4*t/u^7, already used in R6, is invisible
even through both H5 source orders but fails descent at u=0. It cannot
be included in Theorems 10--11. P7 in the R7 checker directly audits the
shortened jet ranks and the actual J=1+xy control. P8 independently
differentiates general plane chart maps and genuine automorphisms to
check (6),(7); it also verifies both failure controls. Finite checks
are not used to assert the universal quantifiers of (11). No rational
Groebner basis, atlas-wide computation, or exceptional-family exclusion
is claimed.
