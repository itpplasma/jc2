# W16 strategy refresh at 5bdfe9ac

26 September 2026. Advisory memo for the controller. Reviewed base:
`5bdfe9ac7c8e3f99640d00bf01c27d1aab1b2e58`. The corrected cubic review and
positive-weight-gap result arrived during this assessment; their inspected
bytes are now committed at supplemental revision
`740781e372c26e529bc2d2b5d2f4901af1741228`. No authoritative status, queue,
or allocation is changed here.

**Continue W16, concentrating on finite-array endpoint arguments and one
extension of the proven chart-intersection mechanism.** The repaired cubic
argument now excludes an entire fixed slice. The quintic result cuts its
parameter locus without emptying it. The q=2 results retire several proposed
obstructions while leaving the complete constant-Jacobian system open. This
supports a change within the coefficient method, rather than another round
of increasingly long unconstrained prefixes. It supplies no new source-wide
integrality producer or chart selector.

The root PLAN and current graph/queues were read. The requested
`--node W16_INTEGRALITY --tree 3` interface no longer exists; the supported
`proof_context.py status` and the live consumer records were used instead.
`docs/repo-atlas.md` was read at the graph's pinned archive
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`. Its historical coverage and
integrality failures remain relevant: an admitted chart obstruction does
not select that chart, and chart gluing computes the normalization, not the
source ring. No literature import is needed for the recommendations below.

**The implications actually narrowed**

| Evidence | Mathematical change | Remaining implication |
|---|---|---|
| Constant rho [C] | Exact membership allows arbitrary retained source-line values and first normal jets, including a nonzero restricted Jacobian. | Later source-Jacobian coefficients must interact with membership; line jets alone cannot exclude this branch. |
| Nonconstant rho [R] | A root fibre either supplies the stated degree-one/injective-line trigger, or both coordinate restrictions have degree at least two. | Nothing forces a trigger at any root. Constant rho has no root. |
| Corrected q=2 recursion [M] | The next high Jacobian row is an exact affine differential equation, with root pole conditions and sharp membership ceilings. | Its nonzero-U intersection is not universally empty; the explicit controls below already disprove that proposed intermediate statement. |
| Quintic-simple [Q] | On the fixed (4,3,2,2,5) gate, R4 is equivalent to (s-2)^3(s-5) dividing J; R5 imposes a further exact local-order condition. | A nonempty family still satisfies R0–R5 and R18–R20. R6–R17, later Jacobian rows, lower membership, and endpoints remain open. |
| Corrected cubic [K], supplemental | Full same-array power/Jacobian rows exclude the normalized d=6,h=2,k=3, A1=B1=0, G2=G3=0 slice. The prior recurrence gap is repaired and independently passed. | G2/G3 free, other first jets, other degrees, and chart entrance remain open. This is a fixed-slice exclusion, not a cubic-profile theorem. |
| Positive-weight gap [P], supplemental | One polynomial controls each full weight block; its free coefficients permit the required constant-in-Y Jacobian coefficient. | Cumulative membership deficits cannot force that coefficient to vanish. The other Jacobian rows remain decisive. |

The genuine advance toward incompatibility is the cubic slice exclusion and
the strict quintic parameter cuts. The q=2 operator is a sharper formulation;
the line and weight results mainly strengthen the controls which a new
obstruction must distinguish.

**A stronger q=2 hostile control — unreviewed strategy lead**

Write `Z=XY^2`, `b*=X^2Y^2-X`, so the reviewed intersection contains
`C[Y,Z,b*]`. For either choice below, set
`P=H^2-kappa*b*`, `Q=H^3+Y`, with `kappa!=0`.

| H | (d,R,h,k,G) | U=A/lc_Y(P) |
|---|---|---|
| Z^3+Y^5 | (6,3,2,3,3) | 2/X^3 |
| (b*)^3 Y^3+Y^8 | (9,6,2,3,3) | 2/X^6 |

Both complete source polynomials pass every membership row, preserve their
terminal profiles, have nonzero U, satisfy the high R2/J2 equation, and have
`[Y^0]Jac(P,Q)=kappa`. In both examples
`[Y^2]Jac(P,Q)=-2*kappa*X`, so they fail the full constant-Jacobian identity.
Their full Jacobian Y-degrees are respectively 19 and 28, below the high J2
exponents 27 and 42. These facts were checked by direct source differentiation
and the actual substitution `X=u^-2, Y=u^3*c-u`, not just a weight predicate.
The repair is the reviewed construction in [P]; its combination with these
nonzero-U common powers is an unreviewed control, with exact replay in
[check_strategy_controls.py](check_strategy_controls.py).

Consequently, even combining nonzero U, membership, R2 and a nonzero constant
Jacobian coefficient does not distinguish the residual. The equation also
compresses algebraically to
`(d*d/dX+2*rho'/rho)(W-(h/k)T+(k-h)U^2/(2h))=0`.
Rewriting or solving that homogeneous equation alone will not address the
remaining nonconstant Jacobian coefficients.

**Quintic continuation: join the middle rows to the finite endpoints**

Keep this with the existing quintic author, to whom the controller has
forwarded the following diagnostic. The theorem-sized target is an exact
existence or exclusion result for the complete fixed corrected-J2 gate,
with the whole R4/R5 surviving locus, every free endpoint, all G coefficients,
all Jacobian rows and literal membership. Do not replace that locus by the
convenient subfamily `J=rho*S`, or fix A12/B8 to their control values.

**Unreviewed strategy lead.** Put `F^3=A^2`, `F0=B0`, in `C(s)[[z]]`.
The full power rows below D=18, together with `deg_z B=8`, force
`F9=...=F17=0`. The coefficient of z^19 in `3*A*F'-2*A'*F=0` is then

    60*A0*F20 + 55*A1*F19 + 50*A2*F18 = 0.

Combining this with R18–R20 predicts

    G2 = (5/12)*(A1/A0)*G1 + (1/2)*(A2/A0)*G0
         - (1/3)*(A1/A0)^2*G0.

Substitution of the reviewed gate leaves exactly `gamma*rho^2`, so it
predicts `gamma=0`. The replay script checks the formal coefficient identity,
the three convolution eliminations, and this substitution. This is a
conditional strategy diagnostic awaiting the author's verification and fresh
review; the formal root is an auxiliary series, not a replacement target ring.

**Decisive checkpoint:** prove the complete endpoint recurrence on the full
R4/R5 locus, then determine whether the zero block and all remaining
polynomial/Jacobian constraints are incompatible after gamma=0. Return a
uniform constraint on that locus or an exact description of its simultaneous
middle-row solutions. A computation of one R6 extension is insufficient.

**Closest hostile control:** [Q]'s family with `J=rho*S`, arbitrary allowed
L, nonzero eta, and **gamma=0** still passes every row claimed there. Thus
removing gamma alone cannot exclude the family. The already excluded R4
survivor that fails R5 is no longer a fresh target.

**Cubic continuation: remove the G2=G3=0 restriction**

The corrected exclusion belongs to its existing author. The next
theorem-sized scope is the same normalized d=6,h=2,k=3, A1=B1=0 carrier
with G2 and G3 free and all finite endpoints preserved. Retain the valid
formal-root and differentiated-power identities from [K]; reconstruct every
low-row specialization which previously used G2=G3=0.

**Unreviewed strategy lead and limitation:** the same endpoint comparison
with G2 retained predicts `G2=(2/3)*(A2/A0)*G0=(2/3)*x^-6*A2`.
Substituting this expression into the actual J2 row makes that row
identically zero for arbitrary A2. The replay script verifies this identity.
For example, every `A2 in x^6*C[x]` gives a polynomial G2 at this stage.
This is a low-row compatibility control; membership and the complete arrays
are not asserted.

**Decisive checkpoint:** couple the free-G2/G3 endpoint relations to the
complete differentiated-power syzygy and later Jacobian/polynomiality rows,
and obtain a restriction beyond that identity, or a precise surviving
parameter module. A proposed repeat of the C2 kill must pass this control.
If no new restriction survives, retain the reviewed slice exclusion and
stop this extension before creating further fixed low-jet variants.

**One distinct new chart task: nonzero tails for q>=3**

Use the already queued `W16_REFILL/general-q-source-intersection/
e1-nonzero-tail-family` capsule when a scope-consumer slot is available.
This does not duplicate the pure-q2 support/Poisson workers. The family is
conditional on an admitted chart with
`e=1, beta=w^q*a(w^q), q>=3, a(0)=1, m=deg a>=1`.

**Unreviewed strategy lead.** With the actual source embedding
`X=u^-q`, `Y=u*(u^q*c-a(X))`, put

    F=Y^q-(-1)^q*(a(X)^q-1)/X,   nu=(q-1)*m-2.

The precise proposed theorem is `I_beta=C[F]` when `(q,m)=(3,1)` and
`I_beta=C` otherwise. Either conclusion excludes a nonzero source Jacobian
for this entire tail family in all source degrees.

**Decisive checkpoint:** prove both directions of the intersection formula
using `C[X,Y]=direct_sum_(epsilon=0)^(q-1) Y^epsilon*C[X,F]` and the full
Laurent substitution. Different epsilon occupy different u congruence
classes. Within one class, tied leading terms must be proved independent
through their powers of c; the proposed leading X-degree of F is nu.
This is a complete generation/cancellation test, not a finite monomial scan.

**Closest hostile controls:** at q=2,m=1 the reviewed answer is the larger
ring `C[F,FY,FY^2]` [T]. At m=0, the admitted-profile intersection already
contains the algebraically independent elements Y and `XY^q`, so neither
proposed small ring applies. Preserve both thresholds. Even a successful
theorem does not treat pure beta, arbitrary mixed residue classes, e>1, or
prove that an actual prime lies in this family.

Keep the current q=2 negative-weight and Poisson-tail owners on their distinct
tasks, armed with the repaired controls above. The positive-weight-deficit
mechanism has now returned its scoped no-go; do not reopen it under another
row count. A useful next q=2 result must constrain simultaneous nonconstant
Jacobian coefficients with finite support, or prove a named mechanism cannot
do so. No duplicate whole-B2 solver or fresh line-jet audit is justified.
Every new mathematical result still needs fresh independent review before
controller promotion.

**Evidence and replay**

The base results and their reviews are linked through the two queues. The
following are the decisive packets used here; the two supplemental reviews
were read directly. The replay command exits 0 and reports the two q2
controls, the conditional quintic gamma residual and the cubic J2 identity:

    python3 research/jobs/W16/strategy-astra-max-20260925/refresh-5bdfe9ac/check_strategy_controls.py

The exact input revisions and hashes, plus the patch digest for this advisory
memo and replay script, are recorded in [freeze.json](freeze.json).

[C]: ../../../W16_REFILL/q2-subdiagonal/constant-rho-unbounded/result.md
[R]: ../../../W16_REFILL/q2-subdiagonal/rho-root-incidence/result.md
[M]: ../../../W16_REFILL/q2-subdiagonal/subdiagonal-nonpower-recursion/result.md
[Q]: ../../delta-one-survivor-lifts/quintic-simple/continuation-r4-r5-divisibility-20260926/result.md
[K]: ../../delta-one-survivor-lifts/cubic-root/continuation-C2zero-full-array-20260925/review-independent-luna-low-corrected-20260926/review.md
[P]: ../../../W16_REFILL/q2-subdiagonal/positive-weight-gap/review-independent-luna-low/review.md
[T]: ../../q2-general-beta-jacobian-20260925/result.md
