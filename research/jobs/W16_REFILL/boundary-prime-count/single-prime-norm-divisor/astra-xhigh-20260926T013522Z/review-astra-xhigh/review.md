# Independent mathematical review of the frozen norm-at-infinity candidate

**VERDICT: PASS.** The all-prime identity and strict infinity inequality follow
for every actual polynomial Keller source over `C` with `d>1`, after the stated
generic common linear choice. This is a necessary degree budget, not a
singleton-boundary exclusion or a proof of JC2.

**REVIEWED SCOPE:** Equations (1)--(3), the common-frame adapter, complete
projective norm divisor, and the candidate's stated limits. The object reviewed
is only `/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-5/review-norm/candidate.md`.
Its SHA256 is
`2b3bf5cfe768f1ed4e4917266372ceb0b3cbf8f22ebc30190577047520561a89`,
matching the adjacent immutable freeze. The base commit is
`8d79d4c75b1371c08145689836c485408e20c8ab`. Later author metadata is outside this
review. File-level evidence and controls are recorded in `provenance.json`.

**FIRST BAD BRIDGE:** None in the reviewed theorem. In particular, the step
from the source center to `m_j>=E_j+1` is valid. The stronger conclusion
“there cannot be exactly one missing prime” is not supplied by this theorem.

**EVIDENCE: independent reconstruction.**

1. **Actual source and finite projective carrier.** Write
   `R=C[P,Q]`, `S=C[x0,y0]`, `K=Frac(R)`, `L=Frac(S)` and `mu=[L:K]`.
   A nonzero constant Jacobian makes `P,Q` algebraically independent and
   `X=Spec(S)->Spec(R)` étale and quasi-finite. Thus `L/K` is finite separable.
   The integral closure `A` of `R` in `L` is finite over `R` and lies in `S`:
   its elements are integral over the normal ring `S`. The induced
   `X->Y=Spec(A)` is quasi-finite, birational, and separated with normal
   target, hence is an open immersion by Zariski's Main Theorem.

   Normalize the target `P2_[1:P:Q]` in this same field `L`. Finiteness of
   normalization for complex varieties gives a finite normal `Ybar->P2`;
   it is projective, and normalization commutes with restriction to give
   `Ybar|A2=Y`. No morphism `Ybar->P2_source` is being assumed. The argument
   below uses only the center of each valuation on the proper source plane.
   No Kummer field, chart function field, or cover degree replaces `L` or `mu`.

2. **One lawful generic frame.** There are finitely many missing divisorial
   components `M_i` of `Y\X`, and finitely many `W_j` above target infinity.
   At every `M_i`, at least one source generator has a pole. Here is a direct
   proof avoiding any chart-admission premise. If both generators belonged
   to the DVR `O_(Y,M_i)`, then `S` would be contained in that DVR. The
   resulting morphism `Spec O_(Y,M_i)->X->Y` would equal the canonical
   morphism to `Y` (the ring inclusions agree on `A`). Its closed point would
   put the generic point of `M_i` in `X`, a contradiction.

   At any `W_j`, `v(P)=v(Q)=-E_j<0`, since `P,Q` each have order `-1` at the
   generic point of target infinity. Polynomiality again forces at least
   one of `x0,y0` to have a pole. For every valuation in this finite combined
   list, put `h=min(v(x0),v(y0))<0`. The initial-form map from `C^2` to the
   degree-`h` valuation graded piece is nonzero. Its kernel has dimension at
   most one over `C`, even if that graded piece has a larger residue field.
   Consequently at most one projective slope fails to attain `h`.

   Choose the first row outside the finite union of these bad slopes and
   outside the zeros of the degree-`d` leading form restricted to the line
   `x=0`. The latter exclusion is finite because one output has a nonzero
   leading homogeneous form of degree `d`. Choose a second good row
   independent of the first, and rescale it to determinant one. This is a
   nonempty Zariski-open condition on frames in `SL2(C)` and gives
   `v_M(x)=v_M(y)=-q_i` and `v_W(x)=v_W(y)=-m_j` simultaneously.
   The source ring, literal functions `P,Q`, target subring, and fields are
   unchanged; only their coordinate expressions change. Total degree and
   the constant Jacobian are preserved. A previously chosen chart profile,
   in particular a prescribed `q=1`, is not promised to survive this choice.

3. **The exact volume order above target infinity.** At its generic point
   put `t=1/Q`, `u=P/Q`. Then `dP wedge dQ=t^(-3) dt wedge du`.
   Normality makes `Ybar` smooth near the generic point of `W_j`. Choose a
   local uniformizer `s`. The residue of `u` is transcendental over `C` and
   separating, since `C(W_j)/C(u)` is finite separable. Hence
   `ds wedge du` generates the canonical sheaf at that generic point.
   Write `t=s^E a`, with `a` a regular unit. Direct differentiation gives

   ```text
   dt wedge du = E*a*s^(E-1) ds wedge du + s^E da wedge du.
   ```

   The first coefficient is a unit times `s^(E-1)` in characteristic zero;
   the second term has order at least `E`, so cancellation cannot raise the
   order. Therefore

   ```text
   v_W(dx wedge dy) = v_W(dP wedge dQ) = -3E+(E-1) = -2E-1.
   ```

   This proves the needed form-order calculation directly. The candidate's
   terminology citation is accurate: the residue-characteristic-zero case
   is tame in [Stacks, Definition 15.113.7](https://stacks.math.columbia.edu/tag/09E9).
   The definition alone is not being used as a theorem about differentials.

4. **Why the source center gives the strict increment.** Properness gives
   the valuation of `W` a center on `P2_[1:x:y]`. It is at source infinity
   because a source coordinate has negative valuation. If the center were
   the generic point of its infinity line, its valuation ring would equal
   that line's DVR: domination between DVRs in the same field, with
   normalized value group `Z`, identifies the valuations. Thus
   `v(dx wedge dy)=-3` and `v(P)=-deg(P)`, `v(Q)=-deg(Q)`.
   The preceding calculation then gives `E=1`, and the two output degrees
   would both be one. This contradicts `d>1`.

   The center is therefore a closed point. Since both coordinates have the
   same negative value `-m`, the center is in the source chart where their
   ratio is a unit. Its residue `lambda=res(y/x)` belongs to `C` (the base
   field is algebraically closed), so `v(y-lambda*x)>=-m+1`.
   For any nonzero rational functions `a,b` on a smooth generic divisor,

   ```text
   v(da wedge db) >= v(a)+v(b)-1.
   ```

   Indeed, expand `a=s^A a0`, `b=s^B b0` with regular units. Each derivative
   can lower the order by at most one, but the two order-lowering terms are
   multiples of `ds` and wedge to zero. Taking `a=x`, `b=y-lambda*x` gives
   `-2E-1=v(dx wedge dy)>=-2m`. Integrality gives exactly `m>=E+1`.
   This argument keeps every `W_j` and needs no bound on an expansion tail.

5. **Retained line, closure, and residue degree one.** Put `ell={x=0}`
   and parametrize it by `y`. At least one of `p(y)=P(0,y)`, `q(y)=Q(0,y)`
   is nonconstant; their derivatives cannot vanish simultaneously because
   `J(P,Q)=kappa`. The ring `C[y]` is finite over `C[p,q]`: a nonconstant
   one of `p,q` gives a monic equation for `y` after division by its leading
   coefficient. Thus `ell->Gamma_0` is finite. The morphism `ell->Y` is
   proper because `ell` is proper over the target and `Y` is separated over
   it. Being also an immersion, it is closed. Consequently the affine
   closure `H` really is this retained `A1`; its projective closure may
   acquire points at infinity, which do not change its function field.

   Factor through the normalization `D` of `Gamma_0`. The induced finite
   map `g:A1->D` has no ramification: zero tangent map for `g` would force
   the derivative of `(p,q)` to vanish. The curve `D` is smooth, and a finite
   map of smooth curves is flat, so `g` is finite étale. For completeness,
   let `n=deg(g)` and compactify it to `P1->Dbar`. The nonempty boundary of
   the affine curve `D` has preimage exactly the one point at infinity of
   `P1`. Hence the boundary consists of one point, with ramification index
   `n`. There is no ramification elsewhere. Riemann--Hurwitz gives
   `-2=n(2g(Dbar)-2)+(n-1)`, or `-1=n(2g(Dbar)-1)`, forcing `n=1`.
   Thus `f_H=[C(H):C(Gamma_0)]=1` and `v_H(x)=1`.

   This is birationality onto the image, not injectivity at its singular
   closed points: distinct parameters could map to different branches of
   a node. No injectivity criterion for Keller maps is obtained here.

   The chosen line direction gives `max(deg p,deg q)=d`. Homogenizing its
   parametrization to degree `d` gives a basepoint-free morphism
   `P1->[1:p:q]` in `P2`. Its pullback of `O(1)` has degree `d`. The map
   has generic degree one by the preceding argument, so the projective
   image has degree `deg(Gamma_0)=d`. Singular image points cause no change
   to this degree formula.

6. **Complete supports and norm identity.** Every divisor of `Ybar` has
   generic point over the affine target or over its infinity line: a finite
   map cannot contract a divisor to a point. Over the affine target, the
   retained primes have value zero except for `H`, with value one. Every
   actual missing prime has value `-q_i`. The remaining divisors are exactly
   all the `W_j`, with value `-m_j`. Thus, writing bars for closures,

   ```text
   div_Ybar(x) = [Hbar] - sum_i q_i[Mbar_i] - sum_j m_j[W_j].
   ```

   The norm valuation formula uses residue degrees, not ramification
   indices. Pushing to the projective target yields

   ```text
   div Norm_(L/K)(x)
     = [Gammabar_0] - sum_i q_i f_i[Gammabar_i]
       - (sum_j F_j m_j)[Linf].
   ```

   All affine missing primes remain, including those with affine
   ramification index `e_i=1`. Additional retained primes above the same
   target curve contribute zero unless they are `H`. If target images
   coincide, their coefficients add; neither distinctness nor absence of
   cancellation has been assumed. The same symbolic equality remains
   valid even for a putative coincidence `Gamma_0=Gamma_i`; the resulting
   positive degree budget in fact rules that coincidence out in this frame.

   Degree zero of a projective principal divisor now gives exactly

   ```text
   d = sum_i q_i f_i deg(Gamma_i) + sum_j F_j m_j.
   ```

   At the generic target infinity DVR, its finite integral closure in `L`
   is a torsion-free module of rank `mu`, hence free. Computing its reduction
   modulo the target uniformizer gives `sum_j E_j F_j=mu`. This uses the
   complete list above infinity, with no global flatness assumption.
   Combining this equality with every `m_j>=E_j+1` proves

   ```text
   sum_i q_i f_i deg(Gamma_i) + mu + sum_j F_j <= d.
   ```

   There is at least one prime over infinity and every `F_j` is positive.
   For one affine missing prime this implies `q f deg(Gamma)+mu+1<=d`.
   Likewise `v_Linf Norm(x)=-sum_j F_j m_j<=-mu-sum_j F_j`.

7. **Closed singular points and the degree-one exception.** Every valuation
   and form-order computation above is at a generic divisor on a normal
   complex surface, where the surface is smooth. Singular closed points of
   `Y` or `Ybar`, singular image points, and intersections of closures add
   no terms to a Weil divisor or to its degree. No regularity of the entire
   projective normalization is required. For `d=1`, the map is an affine
   automorphism, there are no missing primes, and `mu=E=F=m=1` at infinity.
   The exact norm identity survives, but the proposed strict increment does
   not. This is the necessary exception, not an omitted singular case.

**REPLACEMENT ARGUMENT:** None required. The direct DVR proof of the affine
pole in item 2 and the expanded retained-line argument in item 5 remove
unnecessary dependence on charts and make the cited standard steps explicit;
they do not impose new hypotheses or repair a false inference.

**BOUNDED MATHEMATICAL CONTROLS:** I wrote and ran a separate exact SymPy
calculation, rather than running the author's checker as a correctness
oracle. The full short program and its results are in `provenance.json`.
For `(P,Q)=(X,Y+X^n)`, `n=2,3,5`, inverse substitution at target infinity
and elimination of the source-line parameter give `m=deg(Gamma_0)=d=n`,
`E=F=mu=1`, and volume order `-3`. For
`(P,Q)=(Y+X^2, X+(Y+X^2)^3)`, the same independent operations give degree
six, `m=6`, and volume order `-3`; its inverse and line resultant were
checked exactly. The exceptional coordinate `x=X` in the triangular maps
has `m=1`, showing why the common generic-frame qualification matters.
The identity map tests the `d=1` failure. Finally, multiplication by `X+Y`
on the basis `1,X,Y,XY` for `C(X,Y)/C(X^2,Y^2)` gives norm `(P-Q)^2`:
this nonconstant-J mutation has `E=F=2`, `m=1`, source volume order `-3`
and target volume order `-5`. It diagnoses precisely the failed constant-J
step. These are bounded hypothesis and sign controls, not a universal proof
or examples of a noninvertible Keller source. No mirror-patch tests were used.

**CONDITIONAL SUFFIX THAT SURVIVES:** The full all-prime identity, strict
infinity bound, and singleton necessary condition survive. For a singleton,
a separate same-source theorem `d<=q f deg(Gamma)+mu` would contradict the
proved inequality. More generally, an upper bound strictly below
`sum_i q_i f_i deg(Gamma_i)+mu+sum_j F_j` would exclude the admitted source.
Such a comparison must use this frame or supply a lawful frame adapter.

**UNNECESSARY DEPENDENCIES:** The inequality needs no BGV chart construction,
Kummer compositum, discriminant, derivation lattice, beta support bound,
boundary class group, or selected `q=1` profile. The local reviewed norm,
frame, and volume results agree with the reconstruction; their used portions
are proved here directly. The rank-six target-infinity ledger remains a
formal compatibility example under its older, weaker scalar constraints.
Its infinity order `+7` is incompatible with the present actual-source
generic-frame theorem; it was never an actual Keller realization.

**NON-CLAIMS:** No opposite bound on `d` is established. Neither `r>=2`,
singleton exclusion, `A=S`, reciprocal integrality, W16 closure, nor JC2
follows. A generic frame cannot be silently identified with a previously
selected profile. No classification of singular points or theorem about
all auxiliary chart parameters has been audited or promoted.

**REOPENING CONDITION:** For exclusion, supply the missing same-source
upper degree bound (or another independent contradiction) with a lawful
frame comparison. Reaudit the inequality if characteristic zero,
polynomiality, constant nonzero Jacobian, complete prime support, or use of
the actual field `L` is changed. The controller alone decides promotion.
