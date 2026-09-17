# The complete slope-one endpoint forces a native wedge violation

17 September 2026. Checkpoint 3. QUOTED-CHECKED for the classical slope-one exclusion identified below; AUTHOR-PROOF for this explicit native finite-window adapter and its proof. Independent review of this packet is pending. EXACT-COMPUTATION is separate. Overall unrestricted JC2 verdict: OPEN.

## 1. The theorem, including its stronger endpoint version

Retain a=rd>0, b=sd>0 and N=a+b. Let p,q be finite polynomials in C[t,z], with p(0,z)=C(z)^r and C having at least one NONZERO root. Suppose every p monomial obeys i-j<=a and every q monomial obeys i-j<=b. Then it is impossible to have

    E=(a p-t p_t)q_z-p_z(b q-t q_t)
       =-kappa t^N+O(t^(N+1)), kappa!=0.             (SW)

The O term here is an actual polynomial multiple of t^(N+1), not discarded data of a proposed solution. Thus the complete native equations THROUGH N already give the contradiction. The full equation E=-kappa t^N is excluded a fortiori.

Consequently, for a genuine slope-one mixed first RNS face, the answer is YES: finite p,q satisfying the complete endpoint equations must contain a monomial with i>rd+j in p or i>sd+j in q. This is a universal existence theorem for a forbidden native monomial, not a claim that one particular corrected pole names that monomial.

No square-free hypothesis, coprimality, lower-row divisibility, mate-degree classification or conductor theorem is needed. In particular it applies to every coprime r,s>1 in the requested class and retains, rather than changes, the inherited rectangle/short-edge hypotheses.

## 2. Original polynomial primitive with an explicit formula

The two wedges give actual polynomials

    P(x,y)=t^(-a)p(t,z), Q(x,y)=t^(-b)q(t,z),
    t=1/y, z=xy.

For ANY such polynomial P,Q, not necessarily Keller, put

    F=J(P,Q), A_F(x,y)=integral_0^x F(u,y) du,

    R(x,y)=integral_0^x Q(u,y)P_x(u,y) du
                 +integral_0^y Q(0,v)P_y(0,v) dv.   (1)

These are coefficientwise integrals of polynomials, so A_F,R are polynomials. Direct differentiation gives

    R_x=Q P_x, R_y=Q P_y+A_F,
    dR=Q dP+A_F dy.                                 (2)

For the second equality, use

    partial_y(QP_x)=F+partial_x(QP_y)

inside the first integral; its x=0 boundary term is canceled by the second integral in (1). Thus no unproved global exactness theorem is being imported. If F=kappa, (2) becomes

    dR=Q dP+kappa x dy.                              (3)

Polynomiality of BOTH components is load-bearing: closed rational forms need not have rational primitives. That is precisely where the complete rational endpoint controls fall outside this proof.

## 3. Actual fibre branch at every nonzero face root, all multiplicities

Choose a nonzero root alpha of C, of arbitrary multiplicity m. Fix any c in C and consider the actual polynomial curve

    f(t,z)=p(t,z)-c t^a=0.                           (4)

At (0,alpha), f(0,z)=C^r has a zero of order rm. It is not the zero polynomial in z, so t=0 is not a curve component of (4). Local Weierstrass preparation factors f, up to a unit, into a monic polynomial of degree rm in z-alpha over C[[t]]. Choose an irreducible factor, reduce it and normalize that branch. Its completed normalization has the form C[[tau]], with t=tau^e times a unit. Absorbing an e-th root of the unit into the parameter gives

    t=tau^e, z=Z(tau), Z(0)=alpha, e>=1.              (5)

Equivalently these are the usual algebraic Newton-Puiseux branches, with no simple-root assumption. The field degree of the chosen factor gives e<=rm<=ru in the RNS rectangle. The parametrization remains a branch of the ORIGINAL fibre under

    x=tau^e Z(tau), y=tau^(-e), P=c.                 (6)

This is not a new source coordinate system, a cover used to infer polynomial descent, a same-x conductor divisor, or a claim that Q has a finite limit. It is a legitimate place of an original algebraic fibre. Repeated branches are handled on their reduced normalizations.

For every polynomial R, its substitution in (6) is a Laurent series with only finitely many negative powers. Its derivative therefore has residue zero. On this one branch,

    x dy=-e Z(tau) d tau/tau,
    Res_gamma(x dy)=-e alpha!=0.                    (7)

If F=kappa, restriction of (3) to P=c immediately contradicts (7). This already proves full slope-one exclusion. No sum over different branches is taken.

## 4. The support-dependent functional, in original coefficients

To prove the stronger endpoint statement and supply a complete native certificate, define

    Lambda_gamma(G)=Res_gamma(A_G dy),
    A_G=integral_0^x G(u,y) du, G in C[x,y].          (8)

Equation (2), restricted to the fibre P=c, proves

    Lambda_gamma(J(P,Q))=0 for EVERY polynomial Q.   (9)

The quantifiers are important: for each fixed polynomial P and chosen fibre branch there is a functional annihilating all its polynomial-mate columns. No single functional depending on C alone is claimed for every lower-coefficient deformation of P.

For a native monomial G=x^h y^k, exact substitution gives

    Lambda_gamma(x^h y^k)
       =-e/(h+1) [tau^(e(k-h))] Z(tau)^(h+1).       (10)

A coefficient of negative index is zero. Therefore

    Lambda_gamma(1)=-e alpha,
    Lambda_gamma(x^h y^k)=0 whenever h>k.            (11)

Now (SW) and the native sign identity imply

    J(P,Q)=kappa+sum_(h>k) f_hk x^h y^k.             (12)

Indeed a term t^n z^j of E becomes minus x^j y^(N+j-n); when n>N it has h-k=n-N>0. The wedges guarantee that all original exponents in (12) are nonnegative. Applying (9)--(11) gives

    0=Lambda_gamma(J(P,Q))=-kappa e alpha,

a contradiction. This proves (SW), retaining every possible later native row.

## 5. Explicit finite native-row weights and their support bound

Write E=sum E_nj t^n z^j, and let D=deg_x(P)+deg_x(Q)-1, or the uniform rectangle bound D=(r+s)u-1. On the complete finite native coefficient space define

    L_(p,gamma,N,D)(E)
       =sum_(n=0)^N sum_(j=0)^D
            E_nj/(j+1) * [tau^(e(N-n))] Z(tau)^(j+1). (13)

For every q in its entire allowed wedge and rectangle, (10) and J=-t^(-N)E give

    Lambda_gamma(J(P,Q))=e L_(p,gamma,N,D)(E),
    L_(p,gamma,N,D)(E)=0,
    L_(p,gamma,N,D)(-kappa t^N)=-kappa alpha!=0.       (14)

This is the requested support-dependent native annihilator, with its dependence on the COMPLETE p made explicit. Dividing by alpha normalizes L(t^N)=1. Only the jet of Z through eN is used; one uniform bound is eN<=ru(r+s)d. Each branch jet is obtained from the actual finite equation (4), not solely from C and not from a finite experimental pattern.

The unrestricted functional (8) has infinitely many nonzero diagonal Taylor rows: Lambda(x^h y^h)=-e alpha^(h+1)/(h+1). Thus it is NOT a forbidden fixed finite local Taylor functional. Its finite restriction (13) uses the proved support bound, and its row positions and weights change with the inputs. It does not extrapolate any of the 1005 CAS certificates.

The row cutoff N depends on the indices. Arbitrarily deep prefix controls do not contradict a theorem using all rows up to this particular endpoint. No termination of the corrected T-series is asserted.

## 6. All root strata and the exact mixed-face guard

If C has at least two distinct roots, at least one is nonzero; use that branch, regardless of other root multiplicities. If C=constant*(z-alpha)^m with alpha!=0, the same proof applies, even for arbitrarily large m and ramification e. If some roots are zero and others are not, select a nonzero one; no cancellation with zero-root residues is possible because (9) holds individually.

If C=constant*z^m, alpha=0 gives Lambda(1)=0 and the residue cannot be normalized. But H_E=y^d C(xy) is then a SINGLE monomial, so H_E^r is not a mixed first face. This stratum does not satisfy the actual-mixed-face hypothesis in SW-THEOREM. More generally a nonconstant complex polynomial with no nonzero root is exactly such a monomial. Thus every genuine mixed slope-one face is covered. The statement with the mixed-face hypothesis deleted is not inferred from this argument.

## 7. Hostile controls and the exact hypothesis each fails

| Control | Why the proved implication does not misclassify it |
|---|---|
| x+y^n,y and its target shears | Actual polynomial automorphisms have no nonzero-root slope-one fibre branch of this kind. All four inverse identities are separately checked. |
| Abhyankar perfect-power control | J is its nonconstant first component, not a nonzero constant. |
| Old three-row repeated-root RNS survivor | A subsequent native row fails; the complete pre-endpoint system is absent. |
| Rational exact RNS | A component is not an original polynomial; (1) is not a polynomial primitive. |
| Local symplectic conductor gluing | Local inverse sheets are not a global original polynomial P,Q with the specified fibre branch. No local-gluing prohibition is used. |
| Briancon/Oka critical-free example | No polynomial mate is supplied. The conclusion is no mate, NOT existence of an affine critical point. |
| Mixed RB remainder | Likewise no critical-point claim is made; all its coupled derivative terms remain. |
| kappa=0 full composition | L(-kappa t^N)=0, so there is no contradiction. |
| Arbitrarily deep simultaneous prefixes | They fail native equations before the support-dependent complete endpoint; fixed prefix depth is not used. |
| Universal finite-local-dual obstruction | The unrestricted (8) has infinitely many diagonal rows; the finite (13) is restricted to its proved mate window. |
| Collision controls with gcd(u,v)>=3 | Both axes and collisions may pass, but the full middle equations fail. No global etaleness is inferred from the axes. |
| Complete slope-one rational endpoint family | Rational Q is outside the global polynomial primitive hypothesis. |
| Polynomial-Q / one-forbidden-P-monomial family | P violates its wedge; the polynomial primitive is unavailable even though Q is polynomial. |
| All-r binomial family | It has exactly one forbidden P coefficient at distance k beyond its wedge, for every r,m,k below. |

The single native equation E_N=-kappa is not sufficient without the preceding equations. For example H=y(xy+1), P=H^2+x, Q=H^3+y satisfies both wedges and E_5=-1, but earlier E_n are nonzero. This exact polynomial control is included to reject that overstatement.

## 8. All-r binomial control: exact all-index proof, not extrapolation

For r>=2,m>=1,k>=1 set s=rm+1, d=(m+1)k, ell=(r+s)k and C=z-alpha with alpha!=0. Put

    p=C^r+t^ell,
    q=sum_(j=0)^m binom(s/r,j) C^(s-rj) t^(ell j).

For q(C,w) with w=t^ell, coefficient comparison of adjacent binomial terms gives

    r C^(r-1) q_w-q_C=-binom(s/r,m) w^m,
    C q_C+r w q_w=s q.

Substitution into E yields

    E=(ell-rd) w*(r C^(r-1)q_w-q_C)
      =-k binom(s/r,m) t^((r+s)d).

The original Q is polynomial since its smallest y-prefactor exponent is sd-ell m=k. The original P is [y^d(xy-alpha)]^r+y^(-k), with the unique forbidden coefficient (ell,0), exceeding rd by k. Furthermore

    T_N=-binom(s/r,m+1) C^(1-r),
    W=-binom(s/r,m+1) C,
    rd W'=-k binom(s/r,m).

This confirms the primary packet's note-14 prediction at all its indices, not merely (2,3). It does not extend that family to arbitrary coprime s, and it remains a NEGATIVE-CONTROL, not a polynomial survivor. For r=2,m=k=1, the coefficient of y^(-1) in Q(0,y)P_y(0,y) is (3/2)alpha, displaying the logarithm that prevents (1) from being a polynomial primitive.

## 9. Primary literature and novelty boundary

Makar-Limanov, *On the Newton polygon of a Jacobian mate*, MPIM Preprint 13-53 (2013), section 'Edge with slope one', printed pp.8--10, proves the same classical slope-one exclusion. Its displayed exact differential on printed p.10 is Wright's y dx-g df=dH; subtracting it from d(xy) gives the sign convention used here when kappa=1. The primary text and the rendered proof page were checked. The introduction attributes the exclusion to Cassou-Nogues, *Newton trees at infinity of algebraic curves* (2011); only that attribution, not an independent reading of the earlier proof, is claimed.

Primary PDF: https://archive.mpim-bonn.mpg.de/id/eprint/2861/1/preprint_2013_53.pdf
Published chapter: DOI 10.1007/978-3-319-05681-4_25 (2014).

No novelty is claimed for the slope-one theorem, Newton-Puiseux or the exact-differential argument. The present packet supplies the literal two-wedge adapter, finite native weights (13), and the strengthened through-N statement, with complete lower coefficients retained. Its elementary derivation is written here; no priority claim is made for these formulations either.

## 10. Terminal composition and the remaining slope boundary

The requested slope-one SW-THEOREM is established. Hence no full polynomial survivor exists in that sector, and the endpoint controls cannot be repaired by finitely many allowed wedge monomials while preserving the stated mixed face and full endpoint. Such a repair must alter the face/endpoint or again leave one wedge.

Only after this conclusion, examine a different primitive normal (A,-B). On an original fibre branch x=tau^A X(tau), y=tau^(-B), X(0)!=0, the analogous necessary residue is

    Res(x dy)=-B [tau^(B-A)] X(tau).                 (15)

When A>B it is automatically zero; when A<B it is a later coefficient not fixed by X(0). Only A=B=1 makes it the forced nonzero initial coefficient. Equation (15) therefore does NOT exclude arbitrary first-face slopes. No legal polynomial move taking every remaining face to slope one has been proved or imported.

Preserve the INDEPENDENT-PASS U5/C0 reduction, but its required RNS exclusion remains OPEN outside the newly excluded slope-one sector. Consequently the unrestricted degree descent and the four inverse identities have not been produced. The conditional inverse-composition formula in RNS solver note 13 remains conditional, not a result of this sector theorem.

The standalone verifier has separately passed native identities, all finite wedge-column annihilations, a ramified branch jet, and the concrete hostile controls. These are EXACT-COMPUTATION, not independent review or the unavailable repository-wide gate. The universal proof is sections 1--6, not the finite checks.

OPEN
