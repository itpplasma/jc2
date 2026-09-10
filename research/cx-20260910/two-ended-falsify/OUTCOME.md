# Audited finite-order results and the surviving full-equation gap

10 September 2026. Local input main cbd911a0090748908c5a4455c8ce313c60aa761a.
All work is confined to this lane. The user subsequently authorized committing
and pushing this packet; integration was prepared after refreshing main to
2d29814. No dashboard change is included. Original unrestricted JC2 and the
full residual exclusion remain OPEN.

The proposed conductor comparison has a valid mathematical core. Its exact
identity passed independent audit. The attempted deductions from marked rows,
selected-component rationality, or fixed finite jets do not complete it.
Several of those weaker deductions now have exact countermodels. None of
those countermodels satisfies all the admissible fixed-parameter tail
equations, so none refutes the full residual claim.

## Proved and independently audited

[The finite coefficient order](finite-order.md), Sections 1–4, gives

    O=C[x^L,uhat_2(x),...,uhat_n(x)] subset B=C[x],
    Delta=gamma*x^N,
    N=(L-1)+2d+e,
    d=dim_C(B/O), e=length_(C[x^L])(O/(Delta O^vee)).

The normalization and trace are those of C(x)/C(x^L), not of the original
inverse-sheet extension. The determinant inclusion Delta O^vee subset O
does not require the selected order to inherit the entire tail presentation.
That distinction retains the extra term e.

The [independent audit](audit/finite-order-review.md) passed the frozen
statement and reconstructed the trace argument. It supplies one proof detail
for marked-row normalization: O_hat[f,g] is a finite C[[X]]-submodule of
C[[x]], hence closed, so the formal inverse of a row with nonzero linear
coefficient really belongs to it.

The [marked-row theorem](jet-controls/marked-row-bound.md) proves, when
P_x(0,0) is nonzero,

    d<=Lp(L-1)/2,    c<=Lp(L-1),

where c is the conductor exponent. Use q if the usable derivative is Q_x.
The proof is a completed semigroup calculation at x=0; the independent
[audit](audit/jet-bound-review.md) also checked it via a trace discriminant.

These are upper bounds on intrinsic singularity, so they imply only

    e>=N-(L-1)(Lp+1).

They do not supply the upper bound on e needed by the proposed finishing
step. For L=1 the order is already C[x], d=c=0, and e=N.

## Exact refutations with their hypotheses retained

**Marked-row information does not control a general presentation's e.**
Let O=C[x^L,x^(Lp+1)] and preserve the entire divided marked row f=x.
Replacing its defining equation F by F(F-X^r) leaves the selected order,
normalization and marked row fixed while changing e to Lr. Both generic
factors are retained and generically separable. This refutes the deduction
from these order/row data alone. It is not a Magnus-tail counterexample.

**The same rational component with two marked ends does not determine
both contact contributions.** The [global contact model](audit/global-contact-review.md)
glues U(U-x^r)=0 to V(V-y^s)=0 by y=1/x and V=y^(r+s)U.
The selected component is P1 with intrinsic conductor zero, yet
e_0=r and e_infinity=s. The full normalization retains both P1 components.
The ambient conductor is nonzero. At fixed transition degree D=r+s the
sum is fixed, so this is not a counterexample to a theorem using more
information from the actual tail presentation.

**No fixed finite x-adic jet order suffices alongside the stated two-ended
geometry and original descent.** For every K>=1, the independently audited
[polynomial family](jet-controls/two-ended-arbitrary-jets.md) has

    alpha=K+1, beta=K+2, L=1, p=6, q=6K+3,
    H=y+x^alpha(y^beta+y^(beta-2)),
    P=H^6+x,
    Q=y+sum_(r=0)^K binom(K+1/2,r)x^r H^(6K+3-6r).

It satisfies the rectangles, signed strip, original polynomial descent,
both nontrivial proper-power ends, and the exact marked rows P(x,0)=x,
Q(x,0)=0. Moreover [P,Q](x,0)=1 and [P,Q]=1 modulo x^K for every y.
Nevertheless the exact coefficient

    [x^K y^2]([P,Q]-1)=3 binom(K+1/2,K)

is nonzero. This proves the stated finite-jet refutation for all K, not
merely the two checked examples. Degrees grow with K. A degree-dependent
verifier, the full tail equations, and the full residual claim are not
refuted. No full-tail e is assigned to this family.

## The remaining positive attempt stops at a specific parameter issue

In the [homogeneous specialization](jet-controls/homogeneous-cover-bound.md),
weighted scaling and the constant Wronskian prove that the scalar covering
degree is greater than beta. This excludes the required low-degree cover
on that specialization. The [audit](audit/arbitrary-jets-review.md) passed
that statement, with the nonzero last tail also forcing d_support to divide
m+n-1 in the orbit calculation.

The scaling changes each lower parameter nu_i by its weight i. It therefore
does not act on a fixed nonzero-parameter fiber. Neither generic finite
etaleness nor the coefficient-ring theorem preserves component degrees
under the needed specialization. Applying the homogeneous bound to arbitrary
permitted constants would be an unsupported inference. This result is not
advertised as a new all-parameter obstruction or historical discovery.

## Exact unresolved claim

No consequence of the full admissible G_l equations and all original
polynomial descent jets has been proved here that bounds e, couples its
two endpoint contributions sufficiently, or excludes every degree-L
coefficient component. No admissible component satisfying all those
hypotheses has been constructed either. The original request for a proof
or refutation of that full claim is therefore not fulfilled.

The reviewed results justify retiring the conductor-only and fixed-jet
shortcuts. They do not justify declaring this entire research direction
false, completed, or hopeless. Any continuation must use the exact
nonzero lower-parameter equations, not silently specialize them or replace
them by the endpoint and marked-jet conditions refuted above.

## Evidence

The original scalar-tail checker passed its reported 1374 assertions after
uv installed SymPy 1.14.0. The local finite-order checker verifies five
orders using derivative determinants, independent semigroup membership,
and trace lattices. The full-tail control has decomposition 25=2+2+21.
Two further checker scripts verify the marked-row controls and directly
differentiate the arbitrary-jet family at K=1,2. Controller replays passed.
The general proofs, not their bounded checks, establish the all-K statements.

The audit reports identify frozen input hashes and distinguish hypotheses
from independently checked conclusions. The finite-order and marked-row
reviews, global contact review, and arbitrary-jets/homogeneous review have
distinct scopes. None independently re-proves every upstream JC2 reduction
or certifies unrestricted JC2. File hashes and replay comparisons are in
run-manifest.json.
