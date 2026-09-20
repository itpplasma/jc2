# Filtered hyperbolic descent and the correct differential bound

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Initial main inspected: `93bdc78cb9b744c32ac4ec73c52b09b174a72711`.
Integration base: `119f67f4e8acb2968ca0a62eaf80055f556698a6`.
This extends, rather than duplicates or promotes, concurrent note
`../frontier-survivor-gluing-20260919/179-hyperbolic-weight-jacobian-mate.md`.
No unrestricted JC2 conclusion is claimed.

## Claim and consumer

There are three results here:

1. An all-degree, actual-polynomial-source exclusion when a positive maximal hyperbolic initial form is not a proper power.
2. A correct derivative bound for any geometric divisorial valuation, with its necessary discrepancy correction.
3. An exact polynomial automorphism showing that several weight-zero Jacobian terms can be essential even on an actual A2 source.

The first result supplies a legitimate finite target-shear consumer of the homogeneous theorem. It does not eliminate the remaining coprime proper-power sector. The second prevents transferring that consumer to an arbitrary endpoint valuation without a new adapter.

## 1. Homogeneous theorem, with a short independent derivation

Fix coprime positive integers a,b, put wt(x)=-a, wt(y)=b, sigma=b-a, and T=x^b y^a. If a homogeneous H has a polynomial mate R with J(H,R)=kappa nonzero, taking the weight-zero Jacobian component supplies a homogeneous mate of weight sigma-wt(H).

The invertible Jacobian at the origin forces independent nonzero linear parts. Since x and y have different weights, after exchanging the two polynomial entries if necessary, H=x f(T) and the relevant mate is y g(T) (with the y-like case giving the final conclusion H~y). Direct differentiation gives

    J(x f(T),y g(T)) = f g + b T f' g + a T f g'.

If deg(f)=m and deg(g)=n, its highest coefficient is the product of their highest coefficients times 1+bm+an. This is nonzero in characteristic zero. Thus m=n=0. Consequently H is a nonzero scalar multiple of x or y. This agrees with note 179; it is not a new independent-review status for that note.

## 2. Homogeneous centralizer with positive weight

Let H,L be nonzero homogeneous polynomials of weights delta>0 and epsilon, with J(H,L)=0. Assume H is not c A^r for any polynomial A, scalar c, and r>1.

If L is nonconstant, then epsilon>0 and

    epsilon=k delta,   L=c H^k,   k a positive integer.

Proof. In C(x,y), write dL=f dH. Contract with the Euler field

    E=-a x partial_x + b y partial_y.

This yields delta H dL=epsilon L dH. If epsilon=0, dL=0 and L is constant. If epsilon<0, integration in the rational function field gives H^(-epsilon) L^delta constant, impossible for nonconstant polynomials. If epsilon>0, H^epsilon=c L^delta. Factor H in the UFD C[x,y]. The gcd of its irreducible-factor multiplicities is one by the non-power hypothesis; hence delta divides epsilon, and the displayed formula follows. The use of integration here means only that a rational function with both partial derivatives zero lies in C.

## 3. Finite filtered descent: an actual-source theorem

**Theorem.** Let P,Q in C[x,y] have J(P,Q)=kappa nonzero. Let H=in_w(P) be the *maximal*-weight initial form, of weight delta>0. If H is not a proper power up to a scalar, then H is a scalar multiple of y.

In particular, a positive maximal hyperbolic initial form that is nonmonomial and not a proper power cannot occur as a component of a polynomial Keller pair.

Proof. Write epsilon=deg_w(Q). Since

    deg_w J(P,Q) <= delta+epsilon-sigma,

we always have epsilon>=sigma-delta. If strict inequality holds, J(H,in_w(Q))=0. A constant leading part can first be subtracted. The preceding centralizer result then gives in_w(Q)=c H^k with k>=1. The legal polynomial target shear

    (P,Q) -> (P,Q-c P^k)

strictly decreases the integer epsilon and preserves J. It does not change P or H. All intermediate epsilons remain at least sigma-delta. Therefore the process terminates after finitely many strict decreases; no bounded-degree hypothesis, infinite formal shear, or convergence argument is involved. At termination

    J(H,in_w(Q_new))=kappa.

Section 1 makes H a scalar coordinate. Its weight is positive, so that coordinate is y. QED.

**Exact stopping boundary.** If H=A^r with r>1, the centralizer gives powers of A, not necessarily powers of H. The subtraction c P^(s/r) is illegal when r does not divide s. This is precisely the coprime proper-power obstruction, not a solution of it. There is also no termination assertion here when delta<=0.

Literature calibration: the abstract of Jeffrey Lang, *Newton polygons of jacobian pairs*, Journal of Pure and Applied Algebra 72 (1991), 39-51, DOI 10.1016/0022-4049(91)90128-O, states that excluding positive-slope Newton edges in general is equivalent to the plane Jacobian problem. The present elementary proof covers only the explicitly stated non-power sector; no priority claim or consumption of the full external theorem is needed. The attribution was checked against Lang's own 2025 paper *Characteristic p approaches to the Jacobian conjecture*, DOI 10.1016/j.jpaa.2024.107797, whose references identify the 1991 paper. An incorrect author attribution in this note's first commit has been corrected; it had no role in the proof.

## 4. Correct bounds for an arbitrary geometric divisorial valuation

Let nu=ord_E be normalized on C(x,y), with E a prime divisor on a smooth birational model. At its generic point choose a uniformizer t and a separating residue parameter u. Write

    dx wedge dy = t^k eta dt wedge du,

where eta is a valuation unit. For any nonzero rational f,g,

    nu(df wedge dg) >= nu(f)+nu(g)-1.

Here the valuation of a two-form is its coefficient valuation relative to dt wedge du. To prove this, pass to the completed DVR and expand f=t^r(f_0(u)+t f_1(u)+...), and similarly g. Differentiation in t lowers the value by at most one; differentiation in u does not lower it. This works also for negative r and for a finite separable residue field extension, in characteristic zero. Cancellation only improves the bound.

Since df wedge dy=f_x dx wedge dy and dx wedge df=f_y dx wedge dy, it follows that

    nu(f_x) >= nu(f)+nu(y)-1-k,
    nu(f_y) >= nu(f)+nu(x)-1-k,
    nu(J(f,g)) >= nu(f)+nu(g)-1-k.

Define

    Delta_E = k+1-nu(x)-nu(y) >= 0.

The nonnegativity follows by applying the two-form bound to x,y. The first two inequalities become

    nu(f_x) >= nu(f)-nu(x)-Delta_E,
    nu(f_y) >= nu(f)-nu(y)-Delta_E.

Thus the frequently used estimate without Delta_E is justified by this argument only in the zero-excess case. An arbitrary missing-end valuation need not have zero excess.

For the repository's fixed nonmonic e=4 chart

    x=z^-2,  y=z^-3+z+z^6 w,

one has dx wedge dy=-2 z^3 dz wedge dw, nu(x)=-2, nu(y)=-3, and Delta_E=9. With H=y^2-x^3-2x,

    H=z^2+2z^3 w+2z^7 w+z^12 w^2,
    nu(H)=2,  nu(H_x)=-4,  nu(H_y)=-3.

The false bound would require nu(H_x)>=4. The corrected bound requires only nu(H_x)>=-5 and is valid. The ramified chart rescales the divisor only if its valuation is not primitive; in this displayed chart H has value 2 and K=xH-1 has value 1, so the restriction to C(x,y) is primitive. The map need not identify the entire rational function fields for this calculation.

## 5. A polynomial, not localized, multipair control

Take the actual polynomial automorphism

    P=x+y^2,   Q=y+P^2,   J(P,Q)=1,

with wt(x)=-1, wt(y)=1. Its weight-zero Jacobian layer is

    J(x,y+2xy^2) + J(y^2,x^2)
      = (1+4xy) + (-4xy) = 1.

Neither displayed term alone equals 1. Both highest forms y^2 and y^4 have no polynomial Jacobian mate. Therefore constant Jacobian and polynomial A2 structure do not alone turn the raw first layer into a single mate for a highest common root. Here the legal shear Q->Q-P^2 resolves the cancellation; an argument for a general survivor must prove an equally legal terminating reduction.

This is not a control with a nonmonomial hyperbolic highest form, and does not falsify that more specific unresolved statement. It does falsify the unrestricted raw-layer-to-single-mate inference.

## 6. Applicability, controls, and remaining review

The theorems quantify over entire polynomial rings or over a specified geometric divisor; they do not substitute a local, Laurent, formal, or synthetic source for a Keller source. Nodes, cusps, special endpoints, and infinity introduce no missing cases in the abstract valuation statement because it is made at each divisor's generic point on a smooth model. They still require their own actual-source adapters before section 3 can be applied. The fixed nonmonic chart remains a survivor outside section 3's proved coverage. Localized Jacobian-one examples lack its polynomial centralizer/shear premise. Non-Keller common powers are not counterexamples to its Keller hypothesis.

Independent review tasks: check finite termination including a constant leading component; replay the Euler/UFD centralizer argument; check the differential valuation convention on a ramified chart; replay the three displayed control identities. Do not promote the proper-power or source-coverage gaps.

Execution: the displayed automorphism Jacobian, its two weight-zero terms, and the nonmonic chart volume/H expansion were recomputed exactly with SymPy in this session. A repository checkout was unavailable because the container could not resolve github.com. Consequently scripts/gate.py and repository-wide checks were NOT executed. This is a tool-limited author checkpoint, not a gate PASS.
