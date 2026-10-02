# Reviewed-scope extension: commuting polynomial dilations still branch

Consumer B0_NEW_GLOBAL_INPUT; mathematical status: scoped no-go, not a full Keller counterexample or zero-count refutation. Fresh independent Sol reconstruction is required before root promotion.

Frozen base1c31b4fefc97e258b4545d3ac71fca91ccdaab61. Exact fullHEADpatch and untracked author/control/erratum hashes are in sol-joint-20261002-freeze.json; full frozen patch content is sol-joint-20261002-context.patch. No shared state was edited by this investigation.

## Stronger whole-plane joint control

For every positive coprime1<r<s, put d=r+4s,z=xy⁴,W=d−3z and

    V=5x²y⁴∂x−2xy⁵∂y,
    A=x∂x+V/d,  B=y∂y+4V/d.

Both fields are polynomial on wholeC², divA=divB=1 and [A,B]=0: divV=0, [x∂x,V]=V and [y∂y,V]=4V. The weighted field rA+sB is the original rational-integrable control, with exactly one finite zero, origin, and spectrum(r,s). Its rational integral and companion remain those in the frozen single-flow author file.

The determinant and its cofactors are

    Δ=xyW/d, AΔ=Δ, BΔ=Δ.

For generic initial(x0,y0), z0≠0,d/3, the genuine joint flow is

    D=1+(3z0/d)(ρσ⁴−1), w³=D,
    x=x0ρw⁵, y=y0σw⁻².

Here ρ,σ∈C*, w(1,1)=1. Direct logarithmic differentiation gives exactly A and B. The composition identity D1[1+(k a1/D1)(a2−1)]=1+k(a1a2−1), for k=3z0/d and ai=ρiσi⁴, proves local group composition and commutation on the same source. It does not remove global branching.

At the smooth nonempty divisor D=0, ord(w)=1, ord(x)=5, ord(y)=−2 and ord(D)=3. The actual coordinate-and-parameter field contains w=(x/(x0ρ))(y/(y0σ))², so this is genuine index3 finite-parameter ramification and escape.

## Exact missing primitive outputs and translation frame

Every affine prime divisor of a rational simultaneous eigenfunction must be invariant under both fields: a pole in A(f)/f or B(f)/f cannot cancel with a distinct prime. A jointly invariant curve lies in the determinant divisor. Thus every rational eigenfunction is Cx^m y^n W^e with integer m,n,e. Exact differentiation gives

    A(f)/f=m+(5m−2n−3e)z/d,
    B(f)/f=n+4(5m−2n−3e)z/d.

The ENTIRE rational character lattice is therefore {(m,n)∈Z²:m≡n(mod3)}, index3. Weight(1,0) would require e=5/3 and weight(0,1) e=−2/3. Neither primitive output exists even rationally; polynomial characters further require nonnegative divisor exponents. Productweight(1,1)=xyW exists, so a polynomial product or a primitive leaf branch does not repair the missing separate outputs.

On a³=W the multivalued formal outputs P=x a⁵,Q=y a⁻² have the desired primitive weights and J(P,Q)=d, but Q has a pole at a=0. The x coefficient of A/P has a noncanceling order-five pole at a=0, so these proposed translations cannot become a common polynomial frame on the original whole plane. This exactly identifies which full source rows the control fails.

Intrinsically on W=0, A=−(2/3)y∂y and B=−(5/3)y∂y, so 5A−2B=0 while neither field vanishes. The actual Keller determinant PQ/κ has only coordinate isotropy: A vanishes on every component of P=0, B on Q=0. The control's extra mixed-isotropy divisor is therefore excluded by the full common-output frame. No conclusion about arbitrary actual-source infinity divisors follows.

## Scope, distinctness and explicit erratum

This defeats simultaneous commuting WHOLE-plane polynomial div1 dilations implying unramified joint algebraic torus flow, including determinant cofactors and actual local composition. It is distinct from exponential controls: the joint correspondence here is algebraic, and every positive integer weighted direction has a rational integral. It does not satisfy the required primitive polynomial outputs/common translations and does not refute the full Keller hypotheses or the at-most-one-zero count.

Monodromy prose correction preserving the original frozen control hash: w→ζw gives x→ζ²x and y→ζy, not two equal multipliers. Both are nontrivial; formulas, valuations and ramificationindex3 are unchanged. The explicit erratum is sol-flow-20261002-erratum.md.

The surviving first gap is a source-produced global constraint from primitive P,Q and the common polynomial translation frame; commuting dilation fields and their two-parameter algebraic composition alone are now ruled out as sufficient. WorkerA's full-affine product-normalization calculation separately explains why merely composing multivalued correspondences copies the existing omitted boundary rather than proving a global action.
