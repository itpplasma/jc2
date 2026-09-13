# G1: the escaping divisor E does not specialize to the Kummer divisor F

13 September 2026. **PROVED HERE at its obstruction scope: Astra one-shot,
self-reviewed (249 exact SymPy assertions in the companion checker);
independent Sol audit PASS (lane R8, fresh oracle, recorded in
`chris-wave-independent-reviews-20260913.md`); the local model (T3) is
conditional on the Nguyen adapter.** Outcome of worker packet MC-8 (target NV-1 step 2, the
dicritical fixed-field bridge): no residual-specific G1 producer. Durable
content, each at its stated scope:

1. **Geometric generic fibre lemma.** The cover Y^p=P is a constant-field
   base change from the P-line; the transverse detector D_P^K(V) is a
   constant on every geometric generic fibre, and at a horizontal boundary
   divisor E (where P is a unit) the cover is finite etale, so the detector
   has order zero at every extension of E while its order at the affine
   Kummer divisor F over P=0 is negative. The pole of the detector can
   therefore not create an extra geometric place at infinity or a new
   boundary-budget contribution: the "extra place" test of the packet is
   void.
2. **Target translation transport.** Under P -> P-a the whole finite
   packet is transported by the explicit binomial formula (T1) with
   b_q=a_q and b_(-p)=a_(-p), the scalar window and free coefficient are
   preserved, the detector keeps its pole for every a, and both source
   endpoint conditions remain admissible (T4). For all but finitely many
   a the actual E meets the fibre P=a in the local model C[[s,t]], E=(t),
   and the Kummer model is C[[Y,t]], s=Y^p (T3), conditional on the full
   residual hypotheses.
3. **Local no-map theorem.** In that model every C[[Y,t]]-linear map from
   the E-principal parts (t-torsion) to the F-principal parts
   (t-torsion-free) is zero, for every finite truncation as well;
   equivariant operations on mu_p-invariant original marked data cannot
   output a forbidden Kummer character; boundary-supported local
   constructions have zero stalk at the generic point of F. Ordinary
   local specialization from E to F is therefore impossible.
4. **Automatic nonvanishing.** For every actual residual packet the top
   term a_q Y^(p+q) already carries a nontrivial character because p does
   not divide q, so the qualitative nonvanishing of the forbidden projector
   is a consequence of the degree ratio and a_q!=0 alone; any new
   restriction must be quantitative.
5. **Rational Keller control (C4).** With r=xy^3-y, P0=r^4+r,
   Q0=r^6-1/(2(4r^3+1)y^2): Jacobian one, an escaping end with finite
   target residues (r^4+r,r^6), nondividing boundary degrees (4,6), the
   expected nonzero scalar window z^2/8 and free rho, and a marked third
   derivative (C6) that is generically nonzero but vanishes at r=0. Its Q0
   is not polynomial ([U_box]_+=r^6 != Q0), so it is a stress test of the
   local geometry, explicitly not an all-hypothesis countermodel.

The first unsupported implication is (GAP): a residual-specific,
non-tautological comparison between the marked horizontal residue along E
and the affine Kummer character at the generic point of F, compatible with
original-plane descent and able to impose an additional vanishing or
degree reduction; it must use the equality of the COMPLETE actual Q with
an original polynomial, not its polynomial part, scalar window or a chosen
Kummer twist. Global pushforward followed by a nonlocal correspondence is
not excluded. The boundary budget is not contradicted. G1 and JC2 remain
OPEN.

Frozen lane files: candidate SHA256 `f49c8737ca1cc9de7c26ff680ef46594b00fd5ad78cd7e054b2a01486fd4de30`, checker SHA256 `35e5421580a0040840f11ad93026a085cf5483e7323337201b54521a0151c70a` (copied
verbatim as `check_escaping_divisor_kummer_specialization.py`; run it
from this directory).

The lane text follows unchanged.

---

# NV-1: specialization from an escaping divisor to an affine Kummer divisor

Reader: the JC2 controller evaluating one bounded G1 research lane.
Repository input: branch `chris`, commit `ec366795d8ea931e36a011563a1bac9c1a74dd4d`; clean at entry. Repository files are read-only for this run. All deliverables are confined to this scratch directory.

MODE: DISCOVER, followed by FALSIFY and a self-review of the resulting bridge.

TERMINAL CLAIM: For every polynomial pair P,Q in C[x,y] with nonzero constant Jacobian, construct a polynomial inverse with all four composition identities, or exhibit an exact genuine plane Keller counterexample. Original unrestricted JC2 remains OPEN.

ESTABLISHED (input claims, scope to be checked against the specified notes): The finite integral Magnus packet V lies on Y^p=P, whose Kummer fixed field is C(x,y). Its transverse detector has a pole along every affine divisor F above P=0 for an actual residual pair. Both source ends produce escaping branches with Q finite, attaching to a horizontal boundary divisor E of the finite normalization. Nguyen's theorem describes the actual nonproper image curve once this adapter applies.

FIRST GAP: Construct an actual dicritical Newton-Puiseux series of the original plane pair from the forbidden Kummer projector, by a justified comparison between the horizontal divisor E and an affine divisor F above P=0.

FALSIFIER: A mechanism that detects a dicritical component for the A40 or B1 automorphism controls is false. A stronger impossibility claim about all residual hypotheses would require a control satisfying those hypotheses; the existence of such a control must not be fabricated.

FORBIDDEN INFERENCES: Cover regularity is not fixed-field membership or polynomial plane descent. E and F are different valuations. A finite computation cannot prove a universal bridge. Preserve every Magnus coefficient and zero stratum. Do not invent an additional place at infinity from a pole at an affine place.

CHECK: Read the specified packet and adapters; identify the exact specialization map and its module/valuation hypotheses; check all explicit identities using SymPy against direct differentiation and polynomial reduction; test A40 and B1; distinguish proved structural obstructions from residual-specific OPEN statements.

NAMED PREDICTION BEFORE COMPUTATION: NV-1 step 2 will fail, on the listed established implications alone, at an unproved specialization/nonvanishing bridge. I expect localization at the horizontal generic point to lose precisely the P-primary data retained by the affine Kummer detector. This is a prediction about this proposed construction, not a proof that residual hypotheses can never supply a different bridge. I will check whether a common normal model or a boundary-count argument repairs the failure.

## Reading and deductions

This file is being developed incrementally. No computational outcomes have yet been used.

### Input audit

The requested notes and obstruction entries have been read. The boundary budget is at `docs/normalization-boundary-budget.md`; its header says author argument with independent review pending, so its budget is not promoted here. Nguyen's theorem is used only at the repository's QUOTED/CHECKED scope, with ordinary degrees `(alpha+beta)p,(alpha+beta)q`, a generic invertible linear source direction, and every parametrization index retained. No external source was fetched.

There is already an original-field construction: apply Newton-Puiseux to the literal polynomial `P(x,y)-s`, select an escaping root with `-1<ord_x(y)<0`, and retain the complete actual `Q`. The identity `dQ/dx=-kappa*y_s` proves `Q=q0(s)+O(x^epsilon)`. Restriction to `C(x,y)` and the finite normalization give the actual divisor E. This uses the source condition `[y^(beta*p)]P=x^(alpha*p)` and the integral hatted endpoint; B1 does not satisfy this condition. It constructs an escaping series of the original map independently of the projector. It does not identify the finite Magnus packet with `q0(s)`, supply a new component, or turn that component into a contradiction. Thus existential attachment in the older NV-1 step 2 is already available; projector-sensitive attachment is the question left to this lane.

### Geometric generic fibres cannot acquire a place from this detector

**AUTHOR PROOF, scoped structural lemma.** Write `s=P`, `k=C(s)`, and `k'=k(Y)` with `Y^p=s`. On the generic fibre, adjoining Y is the constant-field base change from k to k'. After fixing an embedding of k' into an algebraic closure of k, the geometric generic fibre is unchanged. If instead the whole degree-p algebra is base changed to that algebraic closure, it is the disjoint union of p copies of the original geometric generic fibre. Neither description adds a new geometric place to any copy.

Indeed the cover ring is the tensor product of the original source ring with `C[Y]` over `C[s]`. Over an algebraic closure, `Y^p-s` has p distinct nonzero roots and splits by the Chinese remainder theorem. The same statement holds after taking the smooth projective normalization of each curve component. The detector is an element of k', hence a constant on each such curve. Every valuation trivial on the geometric constant field gives a nonzero such constant order zero.

At a horizontal boundary divisor E, s is a unit. The equation `Y^p-s` and its derivative `p*Y^(p-1)` therefore define a finite etale algebra over the DVR of E. All extended valuations have ramification index one; residue-field extensions and splitting are retained. Their residue of the detector is nonzero: s is transcendental over C and the detector is a nonzero rational function of Y with constant coefficients. In particular its order at every extension of E is zero, while its order at F is negative. This proves a limitation of the proposed extra-place test; it does not prove that the existing boundary budget is saturated.

### Target translation and an ordinary boundary fibre

**AUTHOR PROOF, all finite-window coefficients retained.** Let `a in C`, `W=P-a`, and `Y_a^p=W`. The translated finite packet has coefficients

    b_l(a)=sum_(r=l+p*j, j>=0, -p<=r<=q)
                a_r*binom(r/p,j)*a^j,       -p<=l<=q.              (T1)

This is the finite truncation of `(W+a)^(r/p)` at W=infinity. Its omitted terms have root exponent strictly below -p. Consequently they start below the scalar window in the source t-expansion. In particular `b_q=a_q`, `b_(-p)=a_(-p)`, the polynomial part remains the actual Q, and the nonzero scalar coefficient is unchanged. Every transformed coefficient is retained, including its zero stratum. The original coordinates, degree ratio, Keller constant, source deck action and both integral endpoint conditions are unchanged. The normalization is unchanged because `C[P-a,Q]=C[P,Q]`.

The translated detector uses the same `K=floor(q/p)+2` and the same derivation `D_W=D_P`. Since `p` does not divide q and `b_q=a_q!=0`, it has a pole at every divisor over `P=a`, for every a. The cover changes with a; no identification of its root with the old Y is made. For the source primitive, set `Psi_a=Psi-a*Q`; then

    Psi_a-(P-a)*Q=Psi-P*Q,                              (T2)

so the required fibre differential identity is transported exactly.

The actual E is finite over the P-line. To check this without assuming a primitive parametrization, Nguyen supplies `s=A(z), Q=B(z)` with nonconstant polynomial A. The element z is integral over C[s], so the coordinate ring of the image curve is finite over C[s]. E is finite over that image because it lies in the finite normalization. In characteristic zero this finite map of curves is etale away from finitely many values after excluding singular points. The normal surface X is smooth away from finitely many points. Exclude their P-values, intersections with other boundary components, and the finite exceptional points on E. Hence, for all but finitely many a, each point `e in E intersect {P=a}` has a completed local model

    O_X,e completed = C[[s_a,t]],
    s_a=P-a,          E=(t),
    O_cover,e' completed = C[[Y_a,t]],   s_a=Y_a^p.      (T3)

Both parameters are justified: E is smooth and `P|E` is etale at e. Here the special fibre `(Y_a)` and E meet transversely. The deck group fixes t and acts on Y_a. This local form follows conditionally from the full actual residual hypotheses; it is not an assumed model substituted for them.

The choice of a is only an audit of a proposed translation-compatible theorem. A construction requiring the particular value a=0 must prove why that value is exceptional in a way forced by the actual residual coefficients.

### A local specialization obstruction on the common model

Let `Ahat=C[[Y,t]]` at a point in (T3), and distinguish

    H_E=Ahat[t^(-1)]/Ahat,
    M_F=Ahat[Y^(-1)]/Ahat.                              (S1)

**AUTHOR PROOF, scoped no-map theorem.** Every Ahat-linear map `H_E -> M_F` is zero. The same is true for `H_E/Y^N H_E -> M_F`, for every N>=1. Each input element is killed by a power of t. Multiplication by t is injective on M_F: if `t*f/Y^m` belongs to Ahat, the primality of Y and coprimality of t imply `Y^m|f`. Thus the image of each input element is zero. This remains true for a differential-valued principal part after choosing a local differential frame.

Geometrically, let X' be the normalization of X in `C(x,y)(Y)`, and let U' be the affine Kummer cover. The inverse image of `X\U` is closed and disjoint from U'. Every lift of E and its special fibre stays in that closed boundary. The generic point of F lies in U'. Any construction local on X' and preserving support therefore has zero stalk there. Passing to a model dominating X' does not move a boundary-supported class to that generic point. Closures can meet in codimension two; this does not change the stalk statement. A boundary-supported nearby-cycle construction, if used, has this same locality obstruction.

There is also a character obstruction. The original full-moment coefficients and the original marked data along E, pulled back without selecting a new Kummer lift, are mu_p-invariant. Equivariant restriction, specialization, differentiation and residue operations preserve invariance. They cannot output a nonzero forbidden character of M_F. Choosing a single lift or tensoring with a Kummer character changes the input and needs a separate, justified descent/attachment statement. No field-membership inference from cover regularity is used.

These statements do not rule out global pushforward followed by a nonlocal correspondence. They also do not rule out using V as an additional, noninvariant input. In fact a purely artificial transfer can always be made: a normalized nonzero residue along E can be multiplied by the already supplied detector tau_F. That transfers the chosen character by definition and gives no relation that kills it, no new valuation, and no smaller Keller pair. Torsion alone likewise does not exclude all specialization: a torsion-free C[s]-module can have a nonzero quotient modulo s^K.

The first unsupported implication for the suggested route is therefore precise:

    finite infinity contact / a nonzero marked horizontal residue
      => a residual-specific, non-tautological comparison with the
         nonzero affine Kummer character at the generic point of F,
         compatible with original-plane descent and capable of imposing
         an additional vanishing or boundary constraint.               (GAP)

Ordinary local specialization cannot supply (GAP) by the theorem above. A global correspondence using the complete original polynomial Q could in principle do so; its existence or impossibility is not proved here.

### Predictions for the explicit checks

These predictions are recorded before running `check_candidate.py`.

1. Direct repeated differentiation will verify packet identity (19), including arbitrary symbolic coefficients and zero modes. For `p=4,q=6,V=Y^10`, it will give `D_P^3(V)=15/(8Y^2)`. Polynomial resultants will retain the possible smaller generated subfield.
2. The translated coefficient formula (T1) will agree with an independent formal expansion of `(Y_a^p+a)^(r/p)` through root exponent -p, with no changes to the free `a_(-p)`.
3. B1 will have all four polynomial inverse identities and the nonzero detector in packet equation (22). For `n=3,k=2`, the derivative will be `40/(81Y^8)`.
4. A40 with `(beta,alpha,p,k,M,a)=(3,1,2,2,2,2)` will have a nonzero character-one projector, affine pole order -2, and infinity orders `(-6,-12,10)` for `(P,Q,R)`. It will still be an automorphism.
5. The finite boundary curve `s=r^4+r, q=r^6` will have no ramification over s=0. Its infinity expansion will be

       q=Y^6-(3/2)Y^3+3/4-(5/64)Y^(-3)
                    -(3/128)Y^(-6)+O(Y^(-9)),  Y^4=s.             (C1)

   Thus its window polynomial is

       calV(T)=T^10-(3/2)T^7+(3/4)T^4-(5/64)T+rho.               (C2)

   The affine Kummer detector will be

       15/(8Y^2)+63/(128Y^5)-105/(4096Y^11),                     (C3)

   while `(1/(4r^3+1)*d/dr)^3 calV(r)` will be regular at r=0 and vanish there despite being nonzero as an algebraic function. This will test the invalid inference from generic marked nonvanishing to a specified nonzero specialization, with nondividing degrees retained.
6. That curve can be attached to a rational Keller control on the original field: put `r=x*y^3-y`,

       P0=r^4+r,
       Q0=r^6-1/(2*(4r^3+1)*y^2).                              (C4)

   The prediction is `J_xy(P0,Q0)=1`. In the original-source chart `t=1/y`, `x=r*t^3+t^2`, the actual escaping end has finite target residues `(r^4+r,r^6)`. This is a local/global-rational control, explicitly not a polynomial Keller pair: the missing polynomiality of Q0 is retained as its disqualifying hypothesis.

### First computation and its scope

The first run passed on SymPy 1.14.0. It checked six symbolic detector windows `(2,3),(3,5),(4,6),(4,7),(6,9),(5,12)`; four symbolic translated windows; five actual B1 automorphisms with all four inverse identities; the explicit A40 projector and valuations; A2/A3/A4 and the B2 valuation control. All named predictions above survived.

For the degree-(4,6) boundary model the exact elimination equation is

    s^6-2*s^3*z^2-6*s^3*z+z^4-3*z^3+3*z^2-z=0.         (C5)

Its polynomial parametrization is birational: the resultant is squarefree of z-degree four, whereas `[C(r):C(r^4+r)]=4`. The resultant is the minimal polynomial of `r^6` over `C(s)` raised to the field index `[C(r):C(r^4+r,r^6)]`; squarefreeness forces that index to be one. This proves absolute irreducibility at the parametrized-curve scope without mistaking a factorization over Q for a factorization over C. Its normalization is A1 and its projective normalization has one missing point. This is boundary-curve data of the kind Nguyen allows, not a constructed nonproper curve of a polynomial Keller map.

The exact marked derivative is

    3*r*(5120*r^12+7424*r^9+1920*r^6-1582*r^3+53)
         /(8*(4*r^3+1)^5).                              (C6)

The denominator is coprime to `r^4+r`, so it is regular at every point above s=0, and its value at r=0 is zero. The finite infinity contact and a generically nonzero marked derivative therefore do not imply the demanded singular or nonzero specialization. This exact negative control uses the nondividing degree ratio, but it does not realize all original-plane residual hypotheses.

A useful logical simplification holds for every actual residual packet: its highest term `a_q*Y^(p+q)` already has nontrivial character because `p` does not divide q. Thus qualitative nonvanishing of a forbidden projector is automatic from the degree ratio and `a_q!=0`. Any new restriction must use quantitative coefficient/attachment information, not merely that nonvanishing flag.

### Refinement before further checks

The following qualifications were found in self-review and are part of the candidate statement.

- The support argument concerns the marked source-boundary principal-part input. The full-moment class Theta already includes a pushforward to the target. Pulling a target coefficient back to X need not give a class supported only on E: a target nonproper-value curve can also have retained affine preimages. No such support identification is made here. The invariant-character argument still applies to the original full-moment coefficients.
- (S1) rules out O_X'-linear local transfers and support-preserving local constructions. Residue followed by pushforward to the P-line changes the module category; it is expressly outside that no-map theorem. A nonzero quotient modulo P^K can bypass the elementary torsion mismatch, but does not produce the required comparison or its nonvanishing.
- The normal form (T3) is a conditional consequence of the full hypothetical residual setup at a generic translated fibre. The rational model (C4) is a stress test of its local geometry, not an example satisfying the whole setup.
- An actual polynomial Keller control with the stated escaping E would be a genuine counterexample to JC2. No such control is known or produced in this lane. A40 and B1 lack the residual degree/source hypotheses; (C4) lacks polynomial Q. None is mislabeled an all-hypothesis countermodel. Consequently no logical impossibility theorem for *every* construction from the complete residual hypotheses is claimed.

Two additional named predictions precede their checks. First, in the rational model (C4), the source polynomial `h0=y^2*calV'(r)` has a generally rational second derivative `h*=-D_P^2(h0)`, and its marked residue satisfies exactly

    Res_(t=0)(h* dQ0)=D_s^3 calV(r),  s=r^4+r.           (C7)

Second, in the literal chart `x=z^3,y=z^(-1)*T`, the rational model has `r=T^3-z^(-1)*T`, `n=12`, and

    U_box-Q0=(z^2/8)*T^(-11)+rho*T^(-12)
                         +O(T^(-13)).                  (C8)

The omitted constant-field completion begins at root exponent -6 and source order -18. Thus this control should retain the nonzero scalar window while failing precisely the actual polynomial-Q condition. These checks will not be used to claim that it satisfies both original polynomial endpoint conditions.

For target translation, the hatted source expression changes explicitly by

    Ahat_a=Ahat-a*x^(p*Delta),     Bhat_a=Bhat.            (T4)

The extra monomial satisfies the full rectangle/marked support inequalities at index `r=p*Delta,j=0`; it vanishes at x=0 because Delta>0. The reciprocal homogenization of the degree-bounded coefficient polynomials is still integral. Both source endpoints therefore remain admissible under the target translation; this is a transport of the original polynomial pair, not a multiplicative source normalization.

### Final mathematical self-review

The scalar-window and marked-residue predictions (C7)-(C8) both passed. The rational control retains the literal source root, nonzero scalar coefficient `z^2/8`, all the displayed pre-scalar vanishing, and free rho. Its actual Q is still rational, while `[U_box]_+` is the polynomial `r^6`. The equality `[U_box]_+=Q` required for an actual residual pair fails. Likewise its `h*` has a denominator divisible by `4r^3+1`, so it cannot be passed off as the polynomial source observable in the repository's actual-pair theorem. These are exact failures, not genericity exclusions.

For a direct written verification of the specialization control, set `D_s=(K'(r))^(-1)*d/dr`. Repeated differentiation gives

    D_s^3 f = f'''/(K')^3 - 3*K''*f''/(K')^4
                    + (3*(K'')^2-K'*K''')*f'/(K')^5.   (C9)

At r=0, `K'=1`, `K''=K'''=0`, and `calV'''=0`, so (C9) proves the zero value without relying on numerical evaluation. Generic nonvanishing follows either by substituting (C2) into (C9), or from degree: if `D_s^3 calV=0`, successive differentiation in the rational function field gives `calV=H(K)` with H a polynomial of degree at most two, contrary to degree ten. The explicit polynomial identity (C6) and (C9) are both checked by the script.

The exact first failed bridge remains (GAP). The no-map lemma and generic-fibre argument are author proofs of scoped limitations; no independent review has been claimed. They do not prove that the full residual hypotheses are consistent, do not refute every possible global specialization theorem, and do not prove transverse regularity. The source-end Puiseux construction remains a valid conditional suffix for actual nonproper geometry, and Nguyen's theorem remains applicable only to that geometry with its degree adapter.

A next attempt would need a concrete global comparison using the equality of the complete actual Q with an original polynomial, not just its polynomial part, finite scalar window, or a chosen Kummer twist. It must specify a marked coefficient and a map, prove a non-tautological compatibility with the original field, and explain how that compatibility supplies an additional vanishing or degree reduction. This lane stops before asserting that missing implication. The boundary budget is not contradicted, and unrestricted JC2 remains OPEN.

The final candidate also explicitly rejects two tempting proof errors: a factorization over the rationals is not evidence of absolute irreducibility over C, and support of the target full-moment coefficient cannot be identified with source-boundary support after pullback. The curve proof uses squarefreeness of the resultant as a norm; the local no-map theorem stays on the source marked principal-part module.


The nearby-cycle qualification is essential. The invariant-section argument is only about equivariant maps applied to the given invariant sections; it is not a claim that every nearby-cycle complex has trivial eigenspaces. The base cover `Y^p=s` itself has cyclically permuted sheets over a punctured disk, even for B1. Recovering those base-cover eigenspaces would retain information already present in the Kummer construction, without producing an original-plane boundary contribution. A boundary-supported nearby-cycle object still has zero stalk at the generic affine F by locality. A pushforward, new lift marking, or packet twist can leave this scope, and must then supply the additional original-polynomial compatibility in (GAP).

Final evidence status: the second and final expanded checker runs passed. The displayed structural arguments are AUTHOR PROOF / self-reviewed, the imported geometric claims retain their repository evidence labels, and the explicit identities are exact SymPy checks. There was no external or independent agent review. No repository state was promoted or changed by this lane.


### Frozen-input verification

The initial read-only HEAD check was `ec366795d8ea931e36a011563a1bac9c1a74dd4d`. During final verification another process advanced the shared branch; the checked concurrent head was `d19b6a6e9de0b6fbe5dff7623ff6faeec188a9c1`. A read-only comparison of the 15 substantive proof/input files used here found them byte-for-byte unchanged between these commits. Concurrent dashboard, handoff and other research updates were preserved and were not used as premises. In particular, this lane uses no newly added boundary-budget inequality or cusp result. Its mathematical input remains the requested base commit.

Only `candidate.md`, `check_candidate.py`, and `report.md` were written by this lane, all in the authorized directory. Harness-owned logs and prompt/event files found there were left untouched. The artifact check validates the deliverables rather than incorrectly requiring the directory to contain no external files.
