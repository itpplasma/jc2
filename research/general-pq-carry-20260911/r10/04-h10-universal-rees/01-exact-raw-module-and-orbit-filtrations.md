# Exact raw module and deck-compatible contact/opposite filtrations

2026-09-15. GPT-6 Astra Pro. **AUTHOR PROOF of the constructions below; universal H10 OPEN.**
Base: main 2eee20e8262c66033c8242ba76061f175d71436d.
No graph promotion. No coefficient fraction field. No fixed-family exclusion is claimed.

## 1. Scope and sources

The actual chart and all inverse source marks are those of
`r7-jc2-bridge-constant-polar-endpoint-20260915.md`, equations (1)--(6),
and `u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md`, sections 1--5,
on the base SHA. The reviewed scope is recorded in `docs/jc2-assembly.md`,
sections 2--3. R9-05 notes 02,04,05,09,10 were inspected at branch
683811c14c5f19413cc218ddaf43e567b2766dc1. They are unreviewed leads;
the elementary module and filtration assertions below are proved directly.

The H9 alternative is NOT replaced by literal atlas degree equality.
Any H9 equation depending on G must remain an equation in the incidence
scheme; it cannot simply be declared an F-only relation in a base ring.
The current assembly does not supply a universal explicit polynomial ideal
for all H9 continuations. This construction accepts the exact retained H9
relations as additional equations, without inventing them.

## 2. The full raw lattice, not a projected-mode module

Fix positive integral U,V, rho>h>=1 with gcd(rho,h)=1 and coprime 1<m<n.
For r=m,n set

    S_r={(i,j): 0<=i<=rU,
                   rho*i-h*rV<=j<=rho*i,
                   j congruent rho*i modulo h}.                         (1)

This is in bijection with the WHOLE source rectangle via
(i,b) -> (i,rho*i-h*b). Its cardinality is (rU+1)(rV+1).
Zeros imposed by the original support/face marks are equations, not a
license to enlarge or independently gauge a local endpoint.

Let A be any commutative C-algebra carrying the F coefficients and face
parameters, their stated equations and explicit nonzero-scalar localizations.
A can be reducible or nonreduced. Define

    G_raw = direct_sum_(i,j in S_n) A e_(i,j),
    e_(i,j) <-> u^i t^j.                                                (2)

Keep EVERY original marked source coefficient through the linear inverse
binomial dictionary

    c_(a,b)=sum_(k=a)^(nU) (-1)^(k-a) binom(k,a)
                              g_(k,rho*k-h*b).                         (3)

The full dictionary is a square unimodular matrix: the inverse is the
binomial expansion of (1+u*t^rho)^a t^(-h*b). Specified zero, face and
highest-y coefficients give rows B_marks g=d_marks. In particular retain

    g_(k,rho*k-h*nV)=tau_n binom(nU,k), 0<=k<=nU,

not just its k=0 endpoint. Nonlinear dependence of d_marks on face parameters
is retained in A, not replaced by independent constants.

If a retained marking is itself nonlinear in g, keep that marking separately
in A[g,aux]; do not mislabel it as a linear row.

## 3. Exact coefficientwise Jacobian map

For F=sum f_(p,i) u^p t^i and one raw column u^q t^j,

    J(F,u^q t^j)
      =sum_(p,i) (p*j-i*q) f_(p,i) u^(p+q-1)t^(i+j-1).                  (4)

This follows by differentiation, including negative t exponents.
Terms with p=q=0 have zero coefficient and are omitted. Include every
possible nonzero slot in (4), and ALWAYS include the source slot even when
its entire left-hand row is zero. Thus

    T=(B_marks,L_F),
    b=(d_marks,-h*kappa e_(0,rho-h-1)).                                 (5)

For every A-algebra K, T_K g=b_K is exactly the complete affine-linear
marked Jacobian system, by coefficientwise equality and invertibility of
(3). Additional nonlinear H9 relations are imposed on these SAME g's.
This statement uses neither rank invariance nor a field of fractions.

All negative, zero, middle and high rows are present. If exact U1 endpoint
elimination is subsequently performed, the remaining t window is

    -hmV-1 <= j <= mW-2,

with moment indices -hmV,...,mW-1. This is the full window, not a truncation.
The raw matrix (5) itself needs no endpoint elimination at all.

The residual character is also exact: every nonzero row (i,j) of (4)
satisfies j-rho*i congruent rho-1 modulo h. The source has this character.
This follows by adding the two input congruences and subtracting the two
derivative exponents. It is not the invariant character of a G column.

## 4. Why a free ordinary Taylor basis is not the raw basis

For rho=3,h=2 and the rectangle 0<=i<=2,0<=b<=3, the t^0 row is

    span_A{1,u^2}.

At u=1+x its polynomial is a+b+2b*x+b*x^2. Therefore its Taylor
coefficients obey c_1=2*c_2. The monomial x by itself is not an actual raw
column. Enlarging this row to the free span of 1,x,x^2 changes the problem.

R9-05 note 04 correctly records the factor h in a deck-completed jet cost.
The point here is to implement that factor on the SAME module in note 09:
a triangular Taylor transform in the ambient polynomial ring is not an
invertible change to an independent Taylor basis on a sparse raw row.

## 5. An exact simultaneous basis over the coefficient ring

For each nonempty t row j in (1), its u exponents form an arithmetic interval

    i0(j), i0(j)+h, ..., i0(j)+h*d_j.                                   (6)

Indeed they have one residue class since gcd(rho,h)=1 and are bounded by
max(0,ceil(j/rho)) and min(nU,floor((j+h*nV)/rho)).

Select a nonzero root orbit lambda and, when needed, adjoin beta with
beta^h=lambda, beta invertible. Set v=u^h-lambda. Replace the row basis by

    e_(j,k)^orb = u^i0(j) v^k t^j, 0<=k<=d_j.                          (7)

**Theorem 1.** This is a basis of exactly (2), over A, with no genericity or
reducedness assumption. Its forward entries are

    C_ell,k = binom(k,ell)(-lambda)^(k-ell), ell<=k,                    (8)

and its inverse uses +lambda. Both matrices are triangular with diagonal
one, by the binomial theorem. Therefore T_orb=T C and B_orb=B_marks C
retain every original column and every mark.

In particular, the transform does not eliminate marks. A marked submodule
can still have tied coefficients; its equations are simply multiplied by C.

**Theorem 2.** For each nonzero coefficient polynomial in row (6),

    ord_(u=beta) P = min{k: orb coefficient k !=0},
    deg_u P = i0(j)+h*max{k: orb coefficient k !=0}.                    (9)

Over a nonreduced A, interpret the first statement as the exact submodule
criterion for divisibility by (u-beta)^k, rather than as a domain valuation.
Proof: u^i0 is a unit at beta, and v=(u-beta) times a unit because
h*beta^(h-1) is a unit. The triangular leading local coefficients in (7)
are units. At infinity the highest u coefficient of v^k is one, and its
degree i0+h*k is distinct from that of the other basis elements. Hence no
unlicensed cancellation can change either extremum. QED.

Consequently contact order at least k forces opposite degree at least
 i0(j)+h*k for every nonzero raw row. This is the exact h-fold cost.

## 6. Two filtrations on the same raw module

Choose positive integral finite-contact weights (p,q) and opposite weights
(Ainf,Binf). For (7) set increasing bidegrees

    d1(j,k)=p*j-q*k,
    d2(j,k)=Ainf*(i0(j)+h*k)-Binf*j.                                  (10)

The first is the NEGATIVE of the finite Newton order q*ord_beta-p*j;
the second is the opposite-support upper degree. Let F_(a,b) be the span
of the basis vectors with d1<=a and d2<=b. Theorem 2 proves that this is
exactly the intersection of those two actual filtrations. It is a finite
split bifiltration on the raw rectangle module over A.

For the Jacobian target one may fill each congruence-interval envelope with
zero rows, then use its analogous orbit basis, with the residual character
specified after (5). Adding identically zero equations loses no information.
Keep the mark block separately and assign its finite row shifts explicitly.

If nu(F) is a lower bound for its contact Newton order and Omega(F) an
upper bound for its opposite degree, differentiation gives

    nu(J(F,G)) >= nu(F)+nu(G)+p-q,
    Omega(J(F,G)) <= Omega(F)+Omega(G)+Binf-Ainf.                       (11)

For example, partial_u lowers contact order by at most q and opposite
degree by Ainf; partial_t raises contact order by p and opposite degree
by Binf. The product rule proves (11), with possible cancellations only
improving the bounds. Thus the Jacobian block has filtered bidegree
(-nu(F)+q-p, Omega(F)+Binf-Ainf). Row shifts for marks are finite and
must be included, not silently dropped.

## 7. Native/translated comparison is a full matrix, not a row identification

The native and translated angular variables satisfy

    u_native=u_translated+t^(-rho).

Therefore the source x-translation mixes Laurent rows. Native source-lag
coordinates cannot be transferred to translated rows by declaring their
angular variables equal. Use the full binomial map (3) and its inverse
before the orbit basis (7). Both endpoints then remain observations of
one actual global coefficient vector. No effective-root remainder is
assigned an opposite endpoint here.

## 8. Check and remaining target

`check_raw_rees.py` reconstructs the dictionaries and derivatives from
source polynomials, checks orbit-basis identities, h=1/2/3 characters,
complete source slots, H5 reversal/source calibration, the hostile bottom
moment, compositions and Rees/rank controls. Initial execution: 63 PASS,
0 FAIL. Its controls do NOT prove universal H10.

FIRST GAP: construct a source class in the SATURATED image/defect Rees
presentation and prove its nonmembership on every admissible H9 fibre.
An initial-symbol nonmembership test is insufficient; the next note gives
an actual delayed-column cancellation and the exact saturation repair.

PERSISTENCE: FOLLOW THROUGH on the genuine raw module and saturated image;
no return to fixed-(m,n) exclusions.
