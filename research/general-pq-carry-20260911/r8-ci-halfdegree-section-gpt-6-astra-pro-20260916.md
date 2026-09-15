# R8 CI continuation: every even-degree half-index section is a length-ten CI

**Hypotheses and scope.** Characteristic zero; the corrected normalized
R5 descending GGV presentation; d=2s with integer s>=2; BOTH leading
roots; c=mu3 unrestricted. Restrict ONLY to q_s=u and q_i=0 for every
i!=s, so q(y)=y^(2s)+u*y^s+c. Every assertion below about this section
is **AUTHOR PROOF**, unreviewed. This is NOT the full CI_d theorem:
arbitrary mixed q-coordinate support remains OPEN. The polynomial base
field is each factor of the complete leading-root algebra, without
inverting u or c in a global statement.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Previous checkpoint: 8b04921d198d498e08f3dd576579e0343c59f1c0.
Base main checked: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

    TERMINAL CLAIM: CI_d for all d>=4, both roots, every stratum.
    ESTABLISHED: R5 exact descending solver and c^2 unit; previous
      R8 free algebra/duality; R7 d=4 CI; ten-generator and MR handoffs.
    FIRST GAP: eliminate arbitrary nonzero low-coordinate support,
      not only the half-index/constant section addressed here.
    FALSIFIER: a zero displayed scalar at theta^2=2s/3, s>=2;
      a missing source term; failure of the polynomial identities (7).
    FORBIDDEN INFERENCES: section CI implies full CI; fixed exponent on
      this section implies fixed exponent in I_d; u=1 omits u=0;
      treating the s=2 low-jet term as zero.
    CHECK: check_r8_ci_halfdegree.py, from the ORIGINAL square,
      exact rational function identities, no Groebner search, <58 s.

## 1. Statement and exact section dictionary

Let J_d=(R_(2d),...,R_(3d-2)), and let bar(J_d) be its image in K[u,c]
under the restriction in the first paragraph. Give u,c weights s,2s.

**Theorem 1.** For every s>=2, at both roots,

    bar(J_(2s))=(F_s,G_s)=(R_(4s),R_(5s))                    (1)

is a regular sequence. Its Hilbert series, length and socle weight are

    H(t)=(1-t^(4s))(1-t^(5s))/((1-t^s)(1-t^(2s)))
        =1+t^s+2t^(2s)+2t^(3s)+2t^(4s)+t^(5s)+t^(6s),
    length=10, socle weight=6s.                              (2)

There is an explicit scalar-only coordinate change z=c+kappa*u^2 under
which the ideal is

    ( z^2+ell*u^2*z+beta*u^4, u^3*z ), beta != 0.             (3)

In particular u^7 belongs, u^6 does NOT belong, and c^4 belongs to this
SECTION ideal. These are not statements in the unrestricted J_d or I_d.

To obtain the rows from their definitions, put Z=y^s. The q polynomial
is Z^2+uZ+c. Weighted homogeneity and the scalar-unit descending recursion
force A to lie in K[Z], with

    A=lambda*Z^4+a_1*Z^3+a_2*Z^2+a_3*Z-c^2/4,
    theta^2=2s/3, lambda=1/(4(1-2theta)), b=0.

For s>=3 one also has [y^2]A=0, hence mu1=mu0=0. Compute a_1,a_2,a_3
by killing the Z^7,Z^6,Z^5 coefficients of the original square error

    E_s=6(A-q^2/4+cq/4)^2-4s*Z*A*d_Z A-6(cq/4)^2.

The Z^8 coefficient vanishes by the leading quadratic. The three
pivots are exactly R5's units at descending indices s,2s,3s, all within
1..2d-2. Then F_s=[Z^4]E_s and G_s=[Z^3]E_s. Every other prefix row
vanishes identically: the interval 4s..6s-2 contains only the multiples
4s and 5s of s. Thus (1) is an equality of ideals, not a necessary-only
pair of selected equations on this section.

At s=2, [y^2]A=a_3 is NOT zero. The original mu1 term adds
c*a_3*Z*q to E_s. This changes G_s and must be retained. This finite
case is certified separately below, not passed through the s>=3 formula.

## 2. An exact resultant with a uniform nonvanishing proof

For s>=3, the two row shapes, dictated by weights, are

    F_s=f_0*c^2+f_1*u^2*c+f_2*u^4,
    G_s=g_0*u*c^2+g_1*u^3*c+g_2*u^5,

where every coefficient is in Q(theta), theta^2=2s/3. R5 Section 8
proves f_0=eta_(2s) is nonzero at both roots for d>=4. Direct elimination
of the three linear high rows in the ORIGINAL square gives

    Res_c(F_s(1,c),G_s(1,c))
      =81*theta^4*H(theta) /
       [256*(2theta-1)*(3theta-2)^4*(5theta-4)^3*(7theta-4)^10], (4)

where the following list is the coefficient vector of H from degree
16 down to degree zero:

    [412934760, -3582597357, 13832979435, -31222739706,
     45250558834, -42983974046, 25130270776, -5906177588,
     -3509611776, 3923311232, -1603484496, 197363136,
     112588192, -65593056, 16131328, -2065728, 112896].

This is a rational function identity in theta, not interpolation in s.
The checker obtains the three coefficients by evaluating the original
square with each new A coefficient zero and one, then solves the
linear row and computes the Sylvester resultant independently.

All denominators in (4) are nonzero for |theta|>=sqrt(2). To prove the
numerator nonzero uniformly, expand H(3/2+v) and H(-1-v). EVERY one
of their 17 coefficients is strictly positive, by exact expansion of
the displayed integer vector. Therefore H(theta)>0 when theta>=3/2
or theta<=-1. This covers every s>=4 and the negative root at s=3.
For s=3, reduction modulo theta^2-2 gives

    H=5508038160384-3894771123200*theta,
    Norm(H)=172021179750547456 != 0.                          (5)

Thus the positive root is covered too. The argument includes every
integer s>=3 and both roots, including split rational root algebras.

On u=0 the first row is f_0*c^2, so c=0. On u!=0 scale to u=1 and
c -> c/u^2; (4)-(5) exclude every common zero there. Hence the origin
is the entire zero locus, including c=0 and c!=0 strata. Two homogeneous
parameters of height two in K[u,c] are a regular sequence. Formula (2)
already follows; the next section gives a direct monic basis as well.

At s=2, the corrected original-square rows give the exact field norm

    Norm(Res_c(F_2(1,c),G_2(1,c)))
       =2883549729996513/44310556274650573189414912 != 0.

Together with the same f_0 unit and u=0 argument this proves the d=4
section, without using the wrong s>=3 formula. The inherited FULL d=4
CI remains length 90 and socle weight 20; the length-ten quotient here
additionally sets q_1=0 and is not that full quotient.

## 3. Canonical basis and a uniform polynomial power certificate

Define scalar coefficients, without any free-coordinate division,

    rho=g_0/f_0,
    delta=g_1-rho*f_1, epsilon=g_2-rho*f_2,
    kappa=epsilon/delta, ell=f_1/f_0-2kappa,
    beta=kappa^2-(f_1/f_0)kappa+f_2/f_0.                       (6)

For s>=3 direct coefficient extraction gives

    delta=-3theta^2*D(theta) /
      [4*(theta-1)*(3theta-2)*(5theta-4)^2*(7theta-4)^3
         *(9theta^3-8theta^2+1)],

where D has coefficients in descending order

    [11475,-49287,83005,-67960,23689,2784,-5286,1704,-192].

Every coefficient of D(3/2+v) and D(-1-v) is positive. At s=3,
Norm(D modulo theta^2-2)=-265357568 != 0. The possible extra denominator
zeros are excluded by the already proved eta unit. Hence delta is a
scalar unit for every s>=3 at both roots. At s=2, with the corrected jet,
Norm(delta)=9641025/18690551776 != 0. Thus (6) is defined at every
asserted parameter, including all free-coordinate zero strata.

Put z=c+kappa*u^2 and phi=F_s/f_0. Then exactly

    phi=z^2+ell*u^2*z+beta*u^4,
    G_s=rho*u*F_s+delta*u^3*z,
    beta*u^7=u^3*phi-(z+ell*u^2)*(u^3*z).                    (7)

Here beta!=0: otherwise u=1,z=0 would be a common zero of F_s,G_s,
contradicting the resultant. Every division in (6)-(7) is therefore a
proved scalar unit, not a localization at a free-coordinate polynomial.

Under the lexicographic order z>u, the three monic polynomials

    phi, u^3*z, u^7

have leading monomials z^2,u^3*z,u^7 and are a Groebner basis. The only
nontrivial overlap is u^3*phi-z*(u^3*z)=ell*u^5*z+beta*u^7,
which reduces to zero. The phi/u^7 overlap closes by coprime leading
monomials, and the remaining pair has zero S-polynomial. This is a
three-line proven basis, not a characteristic-zero Groebner computation.
Its standard monomials are

    1,u,u^2,u^3,u^4,u^5,u^6,z,u*z,u^2*z.

They prove (2), u^6 nonmembership and the exact least u exponent seven.
The relation c^4=0 follows from its weight 8s>6s; no minimal c exponent
is claimed. This proves Theorem 1 at the stated section scope.

## 4. Prediction accounting, ownership and controls

`python3 check_r8_ci_halfdegree.py`: 58 PASS, 0 FAIL; see the accompanying replay log.
The main identities are symbolic over Q(theta), not finite-degree fits.
Exact fixed instances cover d=4,6,8,10,12,16,24 at both roots, including
split d=12. The direct square oracle detects the s=2 source omission.
No rational Groebner basis was computed. Existing whole-system checkers
continue to supply d=4,5,6 construction regressions; d=5 is not an even
half-degree instance of this theorem.

An attempted positivity proof using H(1+v) failed because some shifted
coefficients are negative. The correct proof uses 3/2 and treats s=3
by (5). No resultant or canonical-basis prediction failed. A separate
exploratory resonant ansatz q=(y^3+1)^4 at d=12 failed the first prefix
row at both roots; it is not a counterexample. No conclusion about all
periodic supports follows from that failed ansatz.

The ten-generator lane's existing mixed-plane results are finite-d
statements with additional high variables retained. They are not
reproved here. The new contribution is a uniform-in-s section theorem
with an explicit monic basis and a scalar-only u^7 identity.

Both leading roots and all u/c zero strata remain. The true d=3 family
q=y^3+c,A=-q^2/4 is verified and lies outside this even-degree claim.
Abhyankar J(C,D)=C, triangular automorphism J=1 and composition J=0
are verified; no leading perfect-power inference is used. Completion
f+alpha*w, Max's finite-row family, the (32,48) near-Keller pair and the
extreme-row control retain their upstream dictionary scope. No new map
places them in this section, and no new exclusion of them is claimed.
There is no dropped residual row in the equality (1); it concerns the
requested PREFIX, not a claim that this prefix equals the full I_d.

## First gap

This excludes one entire two-coordinate section for every even degree,
including its nonzero c stratum. It does not exclude arbitrary mixed
low-coordinate points of the free algebra from the preceding note.
Full CI_d and B16 remain OPEN. Controller review and repository-wide
gates have not been run; no status promotion is claimed.
