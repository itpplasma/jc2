# Global fallback tests on the actual surfaces and actual source

Status: direct geometric calculations and scoped consumption of the live P1/P2/C0 results. None of the fallbacks below has produced unrestricted original degree one. Failed inferences are stated individually; the underlying subjects are not declared exhausted.

## 1. A1-fibration and divisor class group: the exact geometry of B_n

The actual charts U_0,U_1 of X1 note 04 are both A2, with intersection Spec C[q,q^-1,v_0]. Their only global overlap units are c*q^j, whereas units on each chart are constants. Each chart and the overlap have trivial Picard group. The gluing exact sequence for line bundles therefore gives

    Pic(Spec B_n)=C[q,q^-1,v_0]^*/(C[q,v_0]^* C[q,v_1]^*)=Z.

The two components L_0,L_1 of q=0 represent opposite classes, since div(q)=L_0+L_1. In particular S_n is not A2. Its q-fibration has generic fibre A1 and a reduced special fibre consisting of two A1 components. The exact LND/plinth classification in note 03 singles out this fibration; it does not classify arbitrary Hamiltonians or all etale morphisms.

If a putative (F,G):S_n->A2 were FINITE etale, analytification would give a finite covering of the simply connected complex plane C^2. Since S_n is connected, it would be an isomorphism, contradicting Pic(S_n)=Z. The finiteness antecedent is essential and has not been established. A bracket-one equation supplies etaleness, not properness.

## 2. An explicit nonfinite etale control already inside the R14 construction

The native map phi_n:A2->S_n has

    D=1+x^n y,
    q=xD, w=D^n, r=(D^n-1)/x^n

with the last expression expanded polynomially. The checked bracket identities give phi_n^*omega=n dx wedge dy, so this is an etale map of the actual smooth surfaces. It is dominant of generic degree n: over generic q,w one chooses any of the n nonzero roots D of D^n=w and recovers x=q/D and y.

It is NOT finite. It misses the entire nonempty curve

    M={w=0,r=0} subset S_n.

Indeed w=0 would force D=0, hence x!=0 and r=-1/x^n!=0, a contradiction. A finite dominant map to S_n would be closed and surjective, so this missing curve rules out finiteness. For another view of the sheet loss, every point of L_1={q=0,w=1} has just the one preimage (x,y)=(0,r/n), although the generic degree is n.

This control is in the opposite direction to a putative bracket-one map S_n->A2. It is NOT a counterexample to JC2. It is a literal falsifier of replacing a quasi-finite etale morphism by a covering/proper map merely because the surfaces are smooth, rational and possess symplectic frames.

## 3. Exactness, topology and a closed coframe

Note 01 explicitly trivializes Omega^1_B by (dq,eta), with dq wedge eta=omega. Thus a projective-module or Euler-class obstruction to a regular coframe cannot work on this surface. It must distinguish a CLOSED/EXACT coframe, which that example deliberately does not provide.

The same two-chart cover shows directly that every closed regular one-form on S_n is exact: its restrictions have polynomial primitives on the two affine planes, and the difference of their restrictions to the connected overlap has zero derivative, hence is a constant; adjusting one constant glues the primitives. Therefore looking for a closed complement to dF is equivalent here to the polynomial-mate problem. For F=q the explicit transition computation in note 01 proves that no such closed complement exists. The computation has not been generalized to every mixed F.

Likewise the Mayer-Vietoris sequence for this cover gives H^1_dR(S_n)=0 and H^2_dR(S_n) of dimension one, coming from H^1_dR(C* times C). The particular omega nevertheless has zero class by the explicit sum-of-brackets primitive. Nonzero total H^2 is not a proof that this omega, or the curvature equation for every first row dF, is obstructed.

A targeted literature check for etale morphisms from generalized Danielewski surfaces to A2 did not supply a theorem with the needed nonproper, nonequivariant scope. The checked imported result is Poloni's exact LND classification in note 03, not a classification of arbitrary etale maps. Results about cylinders, different ML classes, or characteristic-p finite covers are not substitutes.

## 4. The original-source Brieskorn fallback fails at a specific attempted bound

P1 at b91484183ef88ad999f395a528b1a02dda18b2c6 identifies the ordinary individual residue image as the derivative saturation Gamma^p of C[z_v], with p=p_v(z_v) and q_v=q_v(z_v) polynomial. When deg p_v>1 its finite-p pole lattice grows exactly by r(deg p_v-1) at derivative depth r. The entire native moment sequence also contains actual polynomial iterates with M_r(D_Q^r f)=(-1)^r r!g(p)!=0.

Therefore the attempted inference

    finitely many individual missing places + derivative stability
      => finite allowed pole-order module

is contradicted by the exact necessary image calculation, not supported by it. The reviewed finite-Brieskorn-module consumer can be invoked only after a bound on a DIFFERENT, fully marked restricted image is proved. No such bound was obtained in the native Rees rows of note 04. D-module finiteness is not being substituted for C[p]-module finiteness.

This does not say that the infinite ladders realize a Keller counterexample. It says they cannot be forbidden solely by the local/source identities that explicitly produce them.

## 5. Resolved boundary: the positive exit is not yet impossible

P2 at 2fd3e4eb3de015eceb3ce58624512eb6134c6e3a, notes 03-05, and C0's independent late review at 51e93e7afc81f0ff425fe56f6544ddeacbfe24f7 retain a fixed resolution of the ORIGINAL source. For an actual finite-image component with m_E=a_E=e and c_E>=2, the canonical/fibre balance gives

    sum_(B adjacent E)(a_B-m_B)=c_E+val_D(E)-2>0.

If the reduced polynomial d includes every finite noncontracted boundary image under consideration, a positive-exit neighbor B must be contracted to a point. This uses the map-to-target hypothesis; labels alone do not imply it.

There is no contradiction yet. P2's explicit reduced-polynomial family for the IDENTITY Keller pair produces forced minimal resolutions with a_E=m_E=e, c_E=e*k and E^2=-k for arbitrarily large k. The selected E maps to (0,infinity), not a finite curve. It therefore refutes a proposed bound based on minimality, the rational tree, the wedge identity and Camacho-Sad alone; it does not refute a stronger finite-image attachment theorem.

The Camacho-Sad sum for the first-integral foliation is the same equation as the fibre intersection balance, so it supplies no second independent sign inequality. No argument here removes the contracted positive exit on a complete finite-image configuration. Both this attachment condition and coverage of the stated E remain explicit guards.

## 6. Original-field rationality: the exact auxiliary control is stronger than finite-jet failure

P1 note 04 at the same pin consumes R12-05 at its original-field, same-pair scope. The theorem would be usable for a normalized eigenfunction in L=C(x,y); target-field rationality is NOT demanded.

But the actual automorphism P=x,Q=y embeds into an angular field by

    x=tau^-2(z^2+1), y=tau^-3(z^3+3z/2).

The auxiliary element tau satisfies the exact weighted Euler equation and the exact normalized expansion. It obeys

    4(x^3-y^2)tau^6-3x tau^2-1=0,

but is not a normalized element of the original field. P1 proves the failure by retaining the separate finite unit points and the pole at infinity over one value of k^2/h^3. Thus even an EXACTLY terminated auxiliary expansion, not merely every finite jet, does not provide the original-field premise.

No normalized original-field eigenfunction has been constructed here. The simple original-plane obstruction of note 06 has its kernel C[P] computed in the ORIGINAL field, which is why its separator proof is valid; that computation is not a general eigenfunction producer.

## 7. New U2 control and the remaining scope of the quadratic result

The live U2 branch appeared during this execution at 34576e827420045d502b2dda6038e865d0fbad9d. Its control P=x+y^d,Q=y has a polynomial primitive on the actual generic P-fibre while [C(x,y):C(P,x)]=d and the x-projection is ramified. This agrees with U1: note 05 bounds the x-degree of the quadratic branch POLYNOMIAL R(x,p), not the degree of the x-projection. The latter still has degree two in the surviving quadratic case.

Consequently 'polynomial primitive implies unramified projection/degree-one x-cover' is explicitly rejected. Higher-rank connection calculations require a legitimate polynomial-coordinate reduction or a global lattice obstruction; eliminating ramification as such would eliminate actual automorphisms too.

## 8. Synthesis outcome of these tests

The global tests isolate why each proposed shortcut fails; they do not establish a unique smaller universal finishing theorem. The auxiliary Poisson family is NOT entirely killed, so no assertion that its obstruction transfers to every native terminal state is available. Three-or-more-weight, chart-degree-at-least-three mixed Hamiltonians remain, and the native Rees/source conditions have not supplied a universal injective terminal quotient. These are unresolved mathematical tasks, not hidden properness assumptions promoted into a conclusion.
