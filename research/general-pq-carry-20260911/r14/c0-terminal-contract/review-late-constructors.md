# C0: late X2 sufficient decoder and P2 original-source attachment

Independent referee: R14-C0 / GPT-6 Astra Pro. Source pins: X2 `a4a52d98d2058675f488e89827dcbbd79e2d388f`, P2 `f6176582959f98af00eb45a2a3be2e765b3fa282`. These are separate consumers, not a synthesized universal proof. The reports and histories of the original authors are preserved.

## 1. X2/04: a genuinely polynomial sufficient construction

Verdict: **REVIEWED-CANDIDATE for the implication**, with the single-bracket producer OPEN. No universal coverage is claimed or needed for this constructive implication.

For n>=2, write D=1+x^n*y and define

    q=xD, w=D^n,
    r=sum_(j=1)^n binom(n,j)*x^(n*(j-1))*y^j.

These are native polynomials. The identity x^n*r=D^n-1 is a polynomial identity, so q^n*r=w(w-1) holds even at x=0. No rational expression is used as a substitute for the native coefficient list.

Let B_n=C[q,w,r]/(q^n*r-w(w-1)). Direct product differentiation proves

    J(q,w)=n*q^n, J(q,r)=n*(2w-1),
    J(w,r)=n^2*r*q^(n-1).

For example J(q,w)=n*D^n*D_y=n*q^n. For J(q,r), compute on x!=0 using r=(w-1)/x^n, obtaining n*w+n*(w-1); both sides are polynomials, so equality holds everywhere. The third identity follows the same way, or by differentiating the displayed finite polynomial sum. The defining relation brackets to zero with each generator for

    {q,w}=q^n, {q,r}=2w-1, {w,r}=n*r*q^(n-1).

The induced biderivation is thus well-defined on B_n, and the polynomial chain rule gives for ALL F,G in B_n

    J(F(phi_n),G(phi_n))=n*{F,G}(phi_n).               (1)

This checks the actual original-plane arrow, without a plane parametrization of the intermediate surface. Its degree computation is also valid: C(x,y)=C(q,D) by x=q/D and y=(D-1)D^n/q^n, while the surface field is C(q,D^n). These formulas identify fields, NOT globally defined inverse morphisms.

For n=4, the distinct exact source points (1,0),(-1,-2) both give (q,w,r)=(1,1,0). Therefore a pair F,G in B_4 with {F,G}=1 would give

    P=F(phi_4)/4, Q=G(phi_4), J(P,Q)=1

and exactly that native collision. This implication is sufficient for a terminal counterexample and has now passed independent algebraic reconstruction and two-evaluator native regressions. The required F,G have NOT been produced.

## 2. Exact interface handed to X1

Because the relation is monic in w, every surface polynomial has a unique representative F0(q,r)+w*F1(q,r). The formula in X2/04 for the bracket is differentiated BEFORE reducing all powers of w by w^2=w+q^4*r. Every remaining coefficient of 1 and w must vanish in {F,G}-1. This is a literal finite bilinear coefficient system for each supplied finite support, not a generic-stratum simplification. No H6/H9/H10 condition is imposed on this independent construction.

C0 supplies `counterexample-validator/surface_validator.py`. It accepts exact QQ or explicitly presented number-field coefficient lists for F,G, requires the monic normal form, computes the FULL bracket residual, composes the native polynomials, and passes the resulting coefficient lists and fixed collision to the existing two-evaluator plane validator. A sum of brackets never enters the acceptance criterion. Generic-degree inference is unnecessary because the exact collision is already fixed.

Its `bounded_coefficient_system` constructs all rows for any finite normal-form supports. The eight-monomial-per-component calibration (q,r exponents 0..1 and w exponent 0..1) has 16 variables and 19 coefficient equations. This is a measured system, NOT a solved one. The independent recurrence w^j=w^(j-1)+q^4*r*w^(j-2) checks the whole returned coefficient polynomial against the monic-division implementation.

As a control, F=q,G=r preserves the fixed collision but has bracket 2w-1, not one; the native pair is rejected despite having the desired Jacobian value at the two colliding points. Testing the Jacobian only at witness points would be invalid. The identity expressing one as a SUM of two brackets is checked but does not solve the single-pair equation. Intermediate smoothness or exactness of a volume form is not silently substituted for a Darboux pair.

## 3. P2/02: global attachment to the original curve, at an explicit scope

Verdict: **REVIEWED-CANDIDATE as a curve/connection consumer**, conditional on its specified original-source and constant-field inputs. This is useful original-source information beyond the auxiliary branch/scalar budget. It still does not exclude any missing point or produce a finite-P coherent lattice.

The reviewed interface is a geometrically integral smooth affine curve U=Spec(S) over a characteristic-zero field K, an etale finite-type map q:U->A1_K, original field L=Frac(S), normalization N of K[q] in L, and delta(q)=1 preserving S. For the intended Keller application P2 takes K=C(P), L=C(x,y), S=K[x,y], delta=J(P,-)/kappa. Its separate same-pair relative-constant-field premise remains explicit; this review does not replace that premise by an auxiliary eigenfunction field.

Normalization is finite over the one-variable base by the trace-dual argument. Since N is integral over K[q] subset S and S is normal in L, N subset S. Zariski's Main Theorem applies to the separated quasi-finite map and makes U an OPEN in C=Spec(N), not a finite etale cover of the base. Its finite complement T contains every finite-q ramified point, and can also contain unramified points. Stacks 37.43.2, tag 02LQ, was checked at its actual hypotheses on 2026-09-16: https://stacks.math.columbia.edu/tag/02LQ .

After the specified algebraic-closure base change k/K, the principal-parts exact sequence on the AFFINE curve is

    S_k/N_k = direct-sum_(v in T_k) PP(s_v),
    PP(s)=k((s))/k[[s]].

Surjectivity is justified by the sheaf sequence and H^1(C_k,O_C)=0, not a projective Mittag-Leffler assertion. The affine vanishing input was checked: Stacks 30.2.2, tag 01XB, https://stacks.math.columbia.edu/tag/01XB . The complement is finite; each principal part has finite negative support.

Set Gamma_r=sum_(j=0)^r k[q]*delta^j N_k and Gamma=union Gamma_r. At a deleted place choose t=q-q(v)=s^e. The local derivation sends

    delta(s^a*t^-j)=(a/e-j)*s^a*t^(-j-1).

For 1<=a<e, none of these factors vanishes. Derivatives of the N-basis 1,s,...,s^(e-1), followed by k[[t]] multiples, therefore give exactly the fractional-character ladders s^a*t^-r at finite depth r, while the integral character has no negative powers. This reconstructs the local formula rather than merely citing its former scalar slope.

The normalized trace kills exactly those fractional-character principal parts and retains the t^-j ladder. For a proposed kernel element, choose one finite derivative depth covering all its finitely many poles. Gamma_r/N_k is a finite torsion k[q]-module, so its membership is detected by localization/completion at the finite support. The completed normalization splits into the separate original places. This supplies the global lifting and proves the exact sequence

    0 -> Gamma -> S_k -> direct-sum_(v in T_k) PP(t_v) -> 0.       (2)

Separate places over the same q-value must remain separate summands. Summing their traces can erase a nonzero tuple. At e=1, Gamma adds no poles at that deleted point; the missing integral ladder remains. Thus Gamma=S_k iff T_k is empty, but nothing here proves that antecedent.

Finally delta is injective on PP(t), with one-dimensional cokernel detected by t^-1. Applying the two-term delta complexes to (2), and rescaling each normalized-trace coefficient by its nonzero e_v, gives the individual residue quotient. The left term is H^1_dR(C_k): compare [N_k -> (dq)^-1 Omega_N] with [Gamma -> Gamma]. The quotient differential is the displayed nonzero scalar map from each fractional ladder level j>=1 to level j+1>=2, hence bijective. Consequently

    0 -> H^1_dR(C_k) -> S_k/delta S_k
      -> direct-sum_(v in T_k) k -> 0.                         (3)

This independently reconstructs P2.2--P2.4 at the stated curve interface. P2's reported 2495 numerical-range assertions were NOT rerun by C0; their record remains author execution evidence. The proof is the exact local formula plus the checked affine attachment, not those finite ranges.

## 4. What actually changes downstream

X1 has a directly validated non-corner sufficient system and an executable route from any exact bracket-one solution to a terminal plane witness. Its missing input is literally one pair F,G with {F,G}=1, not a claim that a rational chart specializes to a plane. Empty finite supports do not exclude the unbounded surface system.

P1/P2 should use the original-source residue sequence as one consumer; a second consumer asserting equivalent finiteness does not close it. The next absent implication is finite-P extension/coherence or another complete native-mark restriction that controls the separate deleted-point data. P2's auxiliary normalization in L(Yhat), generic-curve normalization in L, and target field remain distinct. No original-source extension or vanishing theorem is inferred here.

Together with C0's unbounded-Q sparse-family result, these are substantive scoped results, not a terminal JC2 proof. Preparation, faithful legacy-U1 coverage, every-sector native/canonical reconstruction and unrestricted terminal exclusion remain open. No new F1 coverage constructor or Lean/Gate-F success is claimed.

## 5. Execution and repair record

After a zero-polynomial edge test found a Python-int versus SymPy-zero crash, `validate.py` was repaired to seed its empty sum with `sympy.Integer(0)`. No false witness had been accepted. The zero input is now explicitly tested and rejected. The failed attempt, its exact input hashes and stderr are preserved; it is not reported as PASS.

Current C0 runs all exit 0: base validator 58 assertions; returned-lane 59; native sparse chains/certificates 4332; surface constructor 57. `current-replay-execution.json` gives current code/output hashes and the prior failure. The surface run checks native generator Jacobians by two evaluators, n=2..5 calibrations, the n=4 exact collision, mixed chain rule, number-field decoding, all finite coefficient rows, and the zero edge case. No bracket-one pair or terminal certificate was found. No full repository checkout/gate/Lean run is implied.
