# Independent boundary/residue composition review

Reviewer: GPT-6 Astra Pro, R15-C0, 2026-09-16. Terminal verdict: OPEN.

Pins: P2 fixed model and divisor theorem at `f870d101320542488530920537da3b17aad17d29`; P2 index/exit theorem at `fb78996fa9f917fd73b132d1acc011768f7a7787`; P1 working packet at `2a7d449a1490759ecbffe709405ad92c6b3c442f`. Paths `r15/p2-resolved-boundary/01-fixed-model.md`, `02-divisor-and-puncture-theorem.md`, `03-index-and-exit-balance.md`, and `r15/p1-residue-principalpart/00-working-packet.md` are relative to `research/general-pq-carry-20260911/`.

## Verdict and exact import boundary

INDEPENDENT PASS for the specified boundary lattice, canonical/pole divisor equations, horizontal local-label classification and zero-fibre index/exit identities. The identification with the global principal-parts quotient uses the R14-P2 original-field curve/constant-field interface exactly as stated at `f6176582959f98af00eb45a2a3be2e765b3fa282`; this review does not silently upgrade that interface into a missing-point vanishing theorem. It is not a full repository promotion/freeze or a terminal proof.

P1 has published a working packet, not a degree-one theorem, at the reviewed pin. Its phrase 'in the specified prepared sector' cannot occur in an unrestricted terminal statement without proved coverage. No such coverage is supplied by the local calculations below.

## Independent reconstruction of P2

On the fixed sequence of point blowups over the source line at infinity, the strict boundary classes and exceptional classes differ from the standard Picard basis by an integral triangular basis change. Thus the complete intersection lattice has determinant (-1)^N and signature (1,N). It is not the negative-definite matrix of an arbitrarily chosen fibre subconfiguration.

For the actual rational form omega=dx wedge dy, its divisor has no affine component. The nonzero differential determinant of phi=(p,q):X->P1xP1 is a regular section of omega_X tensor phi^*omega_target^-1. Therefore its effective zero divisor R satisfies the equality of specified divisors

    div(omega)=-2 p^*(infinity)-2 q^*(infinity)+R.

This includes contracted components; removing their determinant contribution would invalidate the equality. At a boundary divisor mapping onto a finite target curve, separability in characteristic zero and a transverse parameter pullback u^e*unit give k_E=e-1. At a contracted finite-image divisor regularity only implies k_E>=0.

Adjunction on each rational boundary component gives

    a_E E^2+sum_adjacent a_B=valency(E)-2, a_E=k_E+1.

The smooth-point and node blowup formulas are a_new=a+1 and a_new=a+b. Induction proves adjacent coprimality, absence of edges with strictly opposite signs, and zero-label neighbors +/-1. These restrictions do NOT prohibit positive labels: three successive smooth boundary blowups give the chain of created labels -2,-1,0,1. Whether a positive component is horizontal or contracted is additional data.

For a p-horizontal E, pass only to the geometric generic P-value and use t=P as the base parameter. If Q is finite then Q-Q_E(t)=u^e*unit, e>=1, and dP wedge dQ has order e-1. If Q has pole order b then its order is -b-1. Hence a_E=e>0 or a_E=-b<0, respectively. There is no horizontal zero-label case. Separability of p|E ensures deg(p|E) distinct geometric generic intersections, not an aggregate place. Finite intersections are precisely the finite-q omitted points under the stated R14 normalization interface, including e=1 unramified omissions.

For a reduced target d containing the finite image curve, ord_E(d(P,Q))=e at its generic point. This proves m_E=a_E for those noncontracted finite-image components ONLY. Equalities m=a alone do not establish that geometric hypothesis.

At a resolved zero-fibre corner G=u^m v^n, division of dG by its common factor gives m v du+n u dv. The vector field n u partial_u-m v partial_v has index -n/m along u=0. At a smooth zero-fibre point it is nonsingular. The complete index sum is exactly the fibre intersection identity

    m_E E^2+c_E+sum_adjacent m_B=0.

It supplies no independent second inequality. Subtracting this identity from adjunction when m_E=a_E gives

    sum_adjacent(a_B-m_B)=c_E+valency(E)-2.

Thus c_E>=2 forces a positive exit a_B-m_B>0. No theorem establishes a_B<=m_B for every neighbor. In the leaf case a_B=e*t-1 and m_B=e*t-c_E automatically make gcd(e,a_B)=1. Coprimality cannot be counted again as a contradiction. The blowup formula b_new=sum b_i+2-r-c for b=a-m is a direct subtraction of the two pullback laws, not an unproved minimality argument.

## Exact P1/P2 overlap, and why it does not close the remaining case

For P1's guarded P=F(x,xy), with F(0,Z) nonconstant, use X=x,Z=xy. The original area form is dX wedge dZ/X. At the generic X=0 valuation, P is horizontal and k=-1, so a=0. P1 excludes a rational mate by its nonzero logarithmic residue. P2 excludes precisely that same horizontal zero-label configuration: a finite Q would require a>=1, a pole Q would require a<=-1. These are two formulations of the same guarded obstruction.

They do NOT exclude the surviving positive-label finite-Q components. At each such point t=Q-Q(v)=s^e and, for an actual Keller mate,

    kappa*omega_P=dQ=e*s^(e-1) ds.

It is regular, has residue zero, and has no negative principal part. The label e=1 is no exception. Replacing this with a nonzero source residue would contradict the very local Keller identity being used. This independently confirms P1's first-calculation warning.

Nor can arbitrary higher negative coefficients replace the residue: for every j>=1, s^(-j-1)ds=d(-s^(-j)/j). Only the s^-1 ds coefficient survives in the local differential cokernel. Applying this to unrestricted global localized source columns still requires the individual-place principal-parts surjectivity of R14, not an aggregate trace. Restrictions at finite P-values or native endpoint marks need their own proved additional identity.

The mixed-weight automorphism P=x+(x+y)^(2d), Q=x+y preserves J=1 and explicitly inverts; deleting its negative-weight terms wrongly creates the guarded logarithmic obstruction. It remains a mandatory control.

## Cross-lane instructions and terminal test

P1: a local higher-jet obstruction cannot use a nonzero negative coefficient of dQ at a finite-Q puncture. Show a genuinely global polynomial-extension constraint, with its exact native subspace and finite-P dependence, or record the failed implication.

P2: positive exits and positive horizontal labels are not excluded by adjunction, the index sum, coprimality, or minimality for g alone. Preserve the distinction between an actual finite-image component and a numerically similar automorphism control.

X1/HC2: the fixed-q two-chart obstruction is compatible with rational/local primitives and reflects extension over different components, not local nonintegrability. A universal no-pair theorem on B_n would still need a separate bridge before it says anything about arbitrary plane Keller input.

The statement 'every original Keller pair has no finite-Q omitted generic-P points' is sufficient via the original-degree-one consumer, and is also necessary for automorphisms. Merely renaming it 'no positive horizontal boundary' is therefore case 1 (terminal-equivalent), not case 2 (a demonstrated smaller endgame).

## Executed exact evidence

`python check_boundary_review.py` exits 0 with 904 exact calibrations on Python 3.13.5 / SymPy 1.14.0: boundary blowup determinants and adjunction, label restrictions, finite/pole local orders, zero-fibre corner identity, leaf equations, X1's all-depth error identity at specified finite indices, exact differential principal parts, and two distinct same-value places with cancelling aggregate data. No finite calibration is used to infer an unbounded theorem.

Script SHA256: dcdef3e9a7699c7951691990f4b67a854a4043bcdea606c585fc945442e8c729.
Full results SHA256: ae6cad2cb1947464f520c344eb19e5ba7d10f1e3748df6ac872f331fd3f6e00a.
No full repository gate, freeze, Lean build or main integration was run.
