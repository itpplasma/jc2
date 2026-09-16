# R12 conflict ledger — exact scope discriminators

Date: 2026-09-16. Controller: `worker/r12-ctl-synthesis-20260916`.
Paper base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.

This ledger distinguishes a false implication from a false theorem. The inspected returns do **not** assert mutually contradictory completed universal theorems. Entries C01–C09 record the initial packet-level review; C10–C12 and the delivery audit incorporate the later proof-note returns and explicitly refine those earlier verdicts. Several tempting compositions are invalid, or compare different domains. The controls below decide those issues without claiming H9, H10, or JC2.

Reproduction: `python3 scripts/check_r12_synthesis.py --graph docs/r12-proof-graph-candidate.yaml`. Exact scalar arithmetic is over Q; algebraic geometric interpretations below are over C. A computation on an auxiliary chart is not an original-plane Keller counterexample.

## C01 — signed correction versus a positive obstruction

**Participants:** R12-11 `5d9ec947aba6f03750d3add641a049c6f0523abd`, R12-01 `c517c440c1f8f9ca3d7d0622184419c2d0e557bc`; inherited Astra-B correction.

**Reviewed candidate, exact algebraic scope.** Let E be nonzero, v(t)=-b, and

    D=bW-aE,
    epsilon=v(F_delta)-a(mE-1)+bmW,
    C=(m-1/E)D-epsilon.

Expansion, without sign or nonvanishing assumptions on a,b,D,epsilon, gives

    C=-(bW)/E-v(F_delta),
    E*C=W*v(t)-E*v(F_delta).

Thus, on ONE smooth complete curve, with nonzero rational functions t,F_delta and FIXED integer E>0,W, the extension of these coefficients to all places is

    C_s=(1/E)*ord_s(t^W/F_delta^E).

The first formula is an identity; the divisor interpretation uses the same field and fixed E,W. Varying E,W from place to place does not define that one principal divisor. This formula is not a literal-parameter-ring construction and says nothing about nilpotent coefficient directions.

**Small full-monomial-source discriminator.** Specialize the published Astra family to

    F=delta^2*t^4+t^2,
    G=delta^3*t^6+(3/2)*delta*t^4.

Direct differentiation gives `J_(delta,t)(F,G)=-3*t^5`. On the fibre F=1 set

    t=2z/(1+z^2),
    w=(1-z^2)/(1+z^2),
    delta=w/t^2.

Then F=w^2+t^2=1. With E=1,W=2,m=2,

    t^W/F_delta^E = 1/(2w) = (1+z^2)/(2*(1-z^2)).

The correction is +1 at each t-pole z=i,-i, -1 at z=1,-1, and zero at infinity. Its total degree is zero. The numerator and denominator have disjoint simple roots. Independently differentiating the restricted G verifies

    dG=(-3*t^5/F_delta)*dt.

**Verdict:** `NEGATIVE CONTROL`; the algebraic rewrite is `REVIEWED-CANDIDATE` at its stated scope. The inference "a zero correction sum forces every correction to vanish" is `INVALID`. The full monomial source is retained, but original polynomial-plane descent is not supplied; this does not refute a theorem using all original Keller/source marks.

**Handoff:** R12-11 supplies the original-fibre different with chart ramification removed. R12-01 supplies any literal-family comparison and noncancellation theorem. Neither may identify the signed correction with a positive length without a new proved map.

## C02 — auxiliary chart ramification versus original finite different

**Participants:** R12-01, R12-08, R12-11; Sol's H-fold cover correction.

The original polynomial automorphism is (P,Q)=(x,y). On a generic P-fibre write u=y, and introduce the auxiliary chart u=t^2, x=delta. Then F=delta,G=t^2 and `J_(delta,t)=2t`. At t=0, `ord(dG)=1`; the chart has e=2, while Q=u on the original fibre has e=1. Removing the chart term gives

    ord(dG)-(e_chart-1)=1-1=0.

At this place, choose E=W=1 in the extended correction expression: C=1. A positive C therefore need not give a positive original finite different.

**Local identity review.** Assume smooth characteristic-zero curves pi:Y->X, nonconstant Q on X, G=Q composed with pi, t and F_delta nonzero rational functions on Y, and `dG=c*t^p/F_delta*dt`, c a nonzero constant. At s over x with Q(x) finite, local parameters give

    ord_s(dG)=e_s(pi)*(e_x(Q)-1)+(e_s(pi)-1).

Substitute C=(W/E)*v_s(t)-v_s(F_delta):

    C+(p-W/E)*v_s(t)+ord_s(dt)-(e_s(pi)-1)
      =e_s(pi)*(e_x(Q)-1).

This proves the local identity at those hypotheses, not a global vanishing theorem. At poles of Q the displayed finite-point expression does not apply. Source/chart field definitions and separability cannot be dropped.

The same degree-two chart has cover degree H=2 over an original degree-one map. Its valuation ramification is 2. It satisfies the cover degree budget 2<=H*1 and refutes a budget with the factor H omitted. This calibrates the cover issue, not the full terminal `D*m*n*E` formula.

**Verdict:** local identity `REVIEWED-CANDIDATE`; chart control `NEGATIVE CONTROL`; omitted-cover and uncorrected-different implications `INVALID`. Global vanishing and literal family lift remain `OPEN`.

## C03 — literal nonzero class, dual separation, and all field fibres

**Participants:** R12-03, R12-10, R12-12, R12-15.

Take R=Q[lambda], T:R->R multiplication by lambda^2, and b=lambda. Then

    [b] != 0 in coker(T)=R/(lambda^2),
    [b]^2=0,
    [b] maps to 0 in R/(lambda).

The nonmembership proof is exact: lambda is not divisible by lambda^2 in R. After passing to Q(lambda), the equation Tu=b has the solution u=1/lambda. On every field-valued specialization it also has a solution: for lambda=0 both sides are zero; for lambda!=0 use 1/lambda. Thus field-fibre membership everywhere does not imply a literal polynomial primitive.

Every R-valued left-kernel separator is zero: a row scalar ell with ell*lambda^2=0 is zero because R is a domain. Consequently nonzero cokernel classes need not be detected by scalar-valued syzygies. A quotient-valued functional detects this class, but using the cokernel itself as the detector is only a restatement unless its marked class is independently controlled.

**Verdict:** `NEGATIVE CONTROL`, an independent replay of the inherited nilpotent/torsion warning, not a new source theorem. Generic/reduced replacement and universal completeness of scalar dual separation are `INVALID` without additional hypotheses. A split/torsionless dual-detection theorem for the **actual complete marked cokernel** could repair the method; a field-rank calculation cannot.

**Further distinction:** a class nonzero over a universal coefficient ring is not thereby nonzero after every specialization. H10 requires its actual all-strata quantifiers, not just generic or universal-module nonzeroness.

## C04 — fixed (lambda^2) obstruction versus later defect completion

**Participants:** R12-10 `693aa818df54f40f4a505f49e22486774510d423`, R12-03, R12-12, R12-15.

R12-10 prediction P3 is independently checked here as an exact rational identity. Put W=t^2-lambda/3 and

    F=z^2*t^6/W^2+W,
    G=z^3*t^9/W^3+(3/2)*z*t^3.

Then direct rational differentiation and multiplication give

    J_(z,t)(F,G)=-3*t^4,
    G^2-F^3=t^6*(-3*z^2/4-1)
              +lambda*t^4-lambda^2*t^2/3+lambda^3/27.

A separate hand calculation writes q=z*t^3/W. The Jacobian of `(q^2+W,q^3+(3/2)qW)` with respect to (q,W) is `-(3/2)W`, and that of (q,W) with respect to (z,t) is `2*t^4/W`, proving the source identity independently of expanded differentiation. The defect is `-(3/4)z^2*t^6-W^3`.

This does not contradict the old fixed-line ideal `(lambda^2)`: additional defect coordinates have been turned on. At lambda=3, F has an uncancelled denominator `(t^2-1)^2` and is not polynomial in z,t. A formal expansion at t=infinity has a tail. Original-plane descent and finite marked caps have not been established.

**Verdict:** `NEGATIVE CONTROL` with checked rational identities. Neither "one calibration obstructs every completion" nor "source-compatible rational completion is an actual marked source solution" is valid. R12-10 P4/P5's all-order ideal equalities were still predictions at this initial head. The later scoped proof and updated review are in C11; they do not promote a universal H9/H10 theorem.

**Handoff:** preserve the cap and original-image ideals when transporting any source-response determinant or nilpotence calculation. The completion example must be rejected by those exact marks, not by pretending its Jacobian fails.

## C05 — unrestricted source-response splitting versus capped resonances

**Participants:** R12-10 P1 versus R12-15 `5afdd815ed353f902cc516b345f649f46acd67e5`, P1/P3.

This is a **scope conflict resolved**, not an incompatible pair of proved universal theorems. Use d=2, B=z^2+1, M=2, S-j=1, and

    Theta(U,V)=(U'+V, B'U+2BV).

For every low defect e=a+bz (degree <2), choose

    U=b/2-a*z/2,  V=a/2.

Then B'U+2BV=e but U'+V=0. The capped response is resonant. Equivalently, on U=z,

    H_theta(z)=1-(theta/2)*quo(2z^2,z^2+1)=1-theta,

which is zero at theta=1.

On the other hand, the unrestricted section for response r=1 uses U=z,V=0 and hence

    e=B'*integral(1)=2z^2,   U'+V=1.

That defect has degree 2, outside the low cap. Thus unrestricted surjectivity and capped resonance coexist in the smallest nontrivial degree. We have not proved all-degree splitting or determinant predictions by this calibration.

**Verdict:** `NEGATIVE CONTROL` / `SCOPE RESOLVED`. The inference "the unrestricted section removes a resonance while preserving the low cap" is `INVALID`. At the initial prediction heads the all-degree propositions remained `CONDITIONAL`. C11 reviews the subsequently returned unrestricted split-row proof; the capped R12-15 all-degree predictions still await their own returned proof.

**Handoff:** R12-10 owns cap-aware ideal transport; R12-15 owns the exact response minor/residue; R12-03 owns the complete marked nonmembership consumer. Do not call the response-block determinant a determinant separating the full raw source.

## C06 — a Koszul boundary does not become an obstruction by tensoring

**Participants:** R12-12 and unified source-class proposals.

If d(e)=b in a complex C and f:C->D is a chain map, then f(b)=d(f(e)). Likewise, for a cycle z in another complex, b tensor z is a boundary in the total tensor complex (with the ordinary total differential). Merely adding a compatible layer therefore does not resurrect an already nullhomotopic source. A relative/lattice restriction that excludes the primitive must be specified and proved, not assumed.

The exact elimination control is

    f1=w-lambda, f2=w^2,
    w^2-(w+lambda)*(w-lambda)=lambda^2.

Consequently `Q[lambda,w]/(w-lambda,w^2)` is `Q[lambda]/(lambda^2)`, not its reduction. Direct substitution and a Groebner basis independently retain the square. The checker also verifies the two-step Koszul differential squares to zero; this is infrastructure, not nonvanishing.

**Verdict:** `NEGATIVE CONTROL`; repeating the same cokernel/Koszul definition as a new terminal theorem is `DUPLICATE`. Universal relative source survival is `OPEN`.

## C07 — saturation needs a power certificate, not necessarily first-power membership

For an ideal I in a commutative ring R,

    I:kappa^infinity=R  iff  exists N>=0, kappa^N in I
                         iff kappa in radical(I).

Proof: 1 belongs to the union of the colon ideals exactly when some kappa^N belongs to I. This is elementary ideal algebra, not a reduction to geometric points. The exponent may depend on the actual finite presentation/stratum; a single exponent for all degrees is a stronger requirement and must not be silently demanded.

For I=(lambda^2), kappa=lambda, first-power membership fails but saturation is the unit ideal. An explicit certificate after adjoining u is

    1=(1-u*lambda)*(1+u*lambda)+u^2*lambda^2.

This distinction does **not** license replacing an H10 source quotient by its reduction, nor prove a source class vanishes from radical membership. The objects and goals are different.

**Verdict:** exact algebraic clarification; all actual H9 certificates remain `OPEN`. Reject both the excessive demand for first-power membership and the illicit reduced-class replacement.

## C08 — globalization, Sol exclusion, and four inverse identities

**Participants:** R12-04 `a86f49a060a1b7674f9aea37f0c34ea32b56ef02`, R12-05 `99606d25d3bd95dccaa36a8d97dcce81cebf286e`, Sol note 08 at paper base.

Both sides must use the SAME generic target translation `(P0,Q0)`, the SAME derivation `V0=mP0*dP+nQ0*dQ`, the ORIGINAL field C(x,y), and the EXACT normalized leading term `t^(-H)` with eigenvalue `-H/D`. Algebraicity, a function on C(z,t), or a different leading coefficient is not that interface. Generic translation must transport the complete marks, not merely the top face. Uniqueness of a formal solution is not needed for the contradiction; existence of the required rational solution would suffice.

At the inspected heads the globalization worker has not returned that producer; the Sol reviewer has not returned a final review. Their planned investigations are compatible. The composition stays disabled. Published closed-invariant-field inputs and the Kummer/residue argument have not been independently re-audited by this controller; that is R12-05's assigned lane.

A terminal contradiction must exclude every hypothetical Keller nonautomorphism, not just one contact without coverage. The inverse theorem must retain all four identities. No conditional assembly signature supplies its own hypotheses.

**Verdict:** `CONDITIONAL` composition with `OPEN` producer/review gates; not a terminal proof.

## C09 — remaining compatibility and stop checks

The B16 parameterizations agree: replacing theta by -theta in `lambda=1/(4*(2theta+1))`, `xi=(d+theta)/(2*(2d-1))` gives R12-14's minus pair. Both retained roots remain necessary. The m0=0 sector and the localization m0!=0 are disjoint over fields. For a scheme-level union argument, nilpotent m0 and gluing must be handled explicitly; a field partition alone is not an all-ring decomposition. Neither worker has returned universal emptiness at the inspected head.

Inherited stop checks remain: Euler-bridge differentiation reproduces the H10 recurrence (`DUPLICATE`), fixed-V degree growth is not descent, the leading radial inequality is not a contradiction, and a rational curve need not have an avoiding affine line. For the parabola y=x^2, substituting any nonconstant affine line gives a nonconstant linear or quadratic polynomial over C and hence an intersection. This is not a Keller nonproperness-set counterexample. Keller-specific line existence remains `OPEN`; the Fable conditional implication still needs its independent review.

## Replay scope and limitations

The controller's exact checker passes the listed identities/controls and separately validates the candidate DAG. It does not prove the full marked comparison maps, all-degree worker predictions, any universal exclusion, the full repository gate, or any Lean theorem. Source packets are SHA-pinned; no AUTHOR-PROOF claim is promoted just because it is cited here. The source and graph gates remain separate from these replay results.

## C10 — Homogeneous source nilpotence versus literal base-ring nonmembership

Sources: R12-03 `158ff88c371694f8a073ad2d956f618814d54a4e`,
`00-check-predictions.md`, predictions 2–5 and 10; C03 above.
Verdict: **REVIEWED-CANDIDATE** for the following elementary certificate interface;
**INVALID** if `affine inconsistency` is read merely as absence of an R-valued solution.

For a finite matrix T and source b over a commutative ring R define

    A_aff=R[g]/(Tg-b),
    S=R[g,h]/(Tg-bh), deg(g_i)=deg(h)=1.

Here h is a NEW homogenizing variable, not a contact parameter. Substitution
u_i=g_i/h gives `S[h^-1] = A_aff[h,h^-1]`. Consequently

    A_aff=0  <=>  h is nilpotent in S.

This is universal scheme emptiness, including all nonzero R-algebras. It is
stronger than `b notin im(T:R^n->R^m)`. In the C03 control
`R=Q[lambda], T=[lambda^2], b=lambda`, literal nonmembership holds, but
`lambda=0, h=1, g=0` defines a point of S with h invertible. Thus no power of
h vanishes. The two proposed objectives must not be silently identified.

The interface is nevertheless useful when full incidence emptiness is the
actual target. For `R=Q[a]`, `T=(a,0)^T`, `b=(1,a^q)`, put
`L1=ag-h`, `L2=-a^q h`. For EVERY q>=1 the polynomial identity

    h^(q+1)=-h*sum_(r=0)^(q-1) h^(q-1-r)*(ag)^r * L1 - g^q*L2

follows by telescoping the difference of powers. Eliminating h gives
`S=Q[a,g]/(a^(q+1)g)`, with h=ag. Thus h^q is nonzero (its monomial is not
divisible by a^(q+1)g), and the nilpotence index is exactly q+1. Global linear
adjoints have source values in (a^q), not the unit ideal, although A_aff=0.
This is an exact higher-degree certificate, not a missing scalar linear adjoint.
The checker verifies the q=2 certificate and exact index independently by
Groebner reduction; the displayed argument proves all q.

Likewise `T=[1], b=1` is linearly soluble, but adding the nonlinear mark g^2=0
makes the incidence algebra zero since `g^2-(g+1)(g-1)=1`. Such a certificate
belongs to the full nonlinear incidence, not to the linear cokernel of T.

Handoff: R12-03 owns the actual full homogeneous incidence and certificate.
R12-10 owns transport of every mark. R12-12 must preserve the chosen module
versus nonlinear-algebra distinction. No actual H9/H10 nilpotence exponent
has been supplied by this controller.

## C11 — Source-free nilpotent completion versus a unit descent mark

Source: R12-10 `fa11a81b95530f01250a1d89bd75148a7f40bcc4`, notes 001 and 002.
Verdict: note 001 Theorem 1 is **REVIEWED-CANDIDATE** at its explicit
Bezout/unit-leading-coefficient hypotheses; its actual marked decoder and
stopping-bound application remain **CONDITIONAL** on their upstream scopes.
Note 002 Theorem 5 and the finite-expression form of Theorem 6 are
**REVIEWED-CANDIDATE** at the scopes below. Neither implies unrestricted H9.

For Theorem 1, the zero-defect kernel is exactly `(BW,-B'W/M)` since B'
is a unit modulo B and B has unit leading coefficient. Its source is
`L_j(W)=BW'+(1-(S-j)/M)B'W`. The leading multiplier
`lc(B)*(ell+(1-(S-j)/M)*d)` is a unit for each ell>=0. Division therefore
splits the polynomial target into im L_j plus degree <d-1, even over
nilpotent coefficient rings. The lift of a remainder r is
`U=integral_0^z r,V=0`, whose defect is B'U. This rederives the split exact
row sequence without a field or a kernel-base-change assumption. C05 still
applies: this lift can violate a prescribed defect cap.

In note 002 the binomial expansion of `(1-lambda/(3t^2))^-2` and its cube
shows that the first omitted even F/G row has a coefficient which is a
rational unit times lambda^e, where

    e=min(floor(N_F/2)+1,floor(N_G/2)+1).

All other omitted coefficients are divisible by lambda^e. These two
containments prove the exact tail ideal `(lambda^e)` over every Q-algebra,
not merely on points or for sampled caps. It is a scalar-defect calibration,
not the entire actual source space.

Now suppose an ACTUAL source chart has

    x=a(t)+z*t^R, y=t^-H,
    H>0, L=deg a>R, a_L a unit, ell=L-R>0,
    F=t^alpha(h(z)+sum_(j>=1) f_j(z)t^-j),
    alpha>0, deg h=A>0, lc(h)=h0 a unit,
    ell*deg f_j-j < ell*A for every nonzero lower row.

For a finite expression F, inverse substitution at x=0 has highest t power
`alpha+ell*A`, with coefficient `h0*(-a_L)^A`. Lower h monomials and ALL
lower rows have strictly smaller t powers. This coefficient is a unit and
positive in t, whereas an original polynomial in x,y=t^-H has only
nonpositive t powers at x=0. Thus the complete inverse-image mark ideal is
unit on this precisely stated chart. No geometric fibre or reduction is
used. The scalar-defect family in C04 has all angular degrees <=2, hence is
excluded on these charts even after every nilpotent tail truncation.

**Strict-boundary discriminator.** Let alpha=1, h=z, a(t)=t^2, R=1, H=1 and
`F=tz+z^2`. The lower row j=1 has `ell*deg(f_1)-1=1=ell*deg h`. Its exact
inverse substitution is `x^2*t^-2-x`, a genuine polynomial in x,y=t^-1.
The equality row cancels the proposed forbidden top coefficient. It is
therefore INVALID to replace the strict bound by a weak one. This example
is a descent control, not a Keller counterexample.

Cross-lane consequence: on the stated unit-leading high-centre charts,
every remaining actual descended candidate must have a lower row on or
above the angular-growth threshold. R12-02 must handle coverage/centre
strata, R12-07 can attack this escape dynamically, and R12-10 must retain
it in exact mark transport. Nilpotent or nonunit leading centre
coefficients are not included by silently localizing them.

## C12 — Avoidance versus polynomial parametrization; do not duplicate the pencil lane

Source: R12-06 `65a15654a6d85b42b1a91f37d4d8fcbe93e9f4a1` working packet.
Verdict: the elementary parametrization lemma is **REVIEWED-CANDIDATE**;
its Keller nonproperness application remains **CONDITIONAL** on the exact
external geometric inputs being audited by R12-06/R12-16.

Let a nonconstant polynomial map t |-> (p(t),q(t)) have image not contained
in an affine line. If a target line `ap+bq+c=0`, (a,b) != (0,0), avoided
that image, the polynomial `ap(t)+bq(t)+c` would have no root over C.
It would therefore be a nonzero constant. The image would lie in a parallel
affine line, a contradiction. Thus EVERY affine line meets that image.
This is stronger than the parabola control, and requires polynomial
parametrization, not just rationality.

Do not label this a counterexample to JC2, or a refutation of an implication
whose Keller antecedent may be impossible. The packet's proposed pivot is
to retain one proper inverse-line component even when the target line meets
the nonproperness set. That is a different certificate from an avoiding
line and must have its own producer and reviewed consumer.

R12-06 owns retained-sheet existence and properness; R12-09 owns actual
pencil/Euler boundary accounting; R12-16 owns the independent implication
review. Trivial monodromy alone cannot supply the missing limit: C* -> A1
is the elementary missing-value control. No global existence statement is
established in this checkpoint.

## Delivery audit for the late return

R12-11 note 01 at `cb59b23c13217fa6f25a24177bcd2cad4dd5847b` adds the exact
original-chart relation `Theta^H=pi^*(Xi)`, with
`Xi=y^(ER-W)/P_x^(EH)`. It follows by substituting `F_delta=t^R P_x` and
`t^H=y^-1`, and is **REVIEWED-CANDIDATE** on the specified source chart.
A connected geometric cover component has degree h; h must NOT be replaced
by H without a connectedness/degree argument.

Its effective finite-different formula is compatible with C02. Conditional
on the quoted smooth-curve different/Riemann-Hurwitz foundations, it yields

    Bcorr = 2g-2+d+r_infinity >= d-1,
    Bcorr < 1 => d=1.

This is a **CONDITIONAL** terminal consumer until a producer of Bcorr<1
from the complete marked system is proved. A principal signed sum being
zero does not provide that producer. The note's final birational Keller
argument recovers all four inverse identities; it does not prove d=1.

At that exact branch head, the compare result contains only working packet
00 and note 01. Note 02 and `check_place_fibre.py` are referenced but NOT
present in that delta. The stated 215 assertions were not independently
replayed or treated as delivered executable evidence by this controller.
The controller's own checker has 43 exact assertions, separately recorded.
