# Off-line simple roots: exact allocation and local differential obstruction

Status: AUTHOR-PROOF, awaiting independent review. Mode: FALSIFY the
pointwise full-J-only exclusion tactic. This is not an actual-source
counterexample or an upper bound on the complete residual.

## Actual-source statement

Fix the exact actual m=7 carrier of ROW8C_M7_SOURCE_NORMALIZER_BUDGET:
one original polynomial Keller pair P,Q in C[x,y], its finite normalizer Y,
both marked primes M_i with cubic multiplicity three, and every actual
B over Gamma_3. Write H_i=g_i(P,Q), h_i=H_i restricted to normalized B,
Delta_B=P_B-x_*, and retain the complete source ledger

    ord_b(h_i)=3 I_b(Bhat,Mhat_i)+tau_iB,b,
    delta_B d_i=3 I_iB+T_iB,   T_iB=sum_b tau_iB,b.

Here tau includes every other retained-source, missing, and resolution
exceptional component, with its actual coefficient and intersection.
Work on a common smooth resolution on which Bhat is smooth. No sign of
a_B=v_B(xy) is excluded.

**Lemma 1 (simple-root allocation).** If Delta_B(b) is nonzero and
ord_b(h_i)=1, then exactly one local component D of div_0(H_i) meets Bhat
at its lift b. Its coefficient is one and I_b(Bhat,D)=1. In particular

    I_b(Bhat,Mhat_i)=0,   tau_iB,b=1,   ord_b(h_{1-i})=0.

The last assertion follows from H_1-H_0=c(P-x_*), c nonzero. The others
follow because the complete local divisor sum is a sum of positive integers
equal to one. Equivalently, in a smooth local ring with Bhat=(u), H_i mod u
is a parameter, so u,H_i are regular parameters. Thus H_i itself defines
one smooth reduced transverse divisor. This proof includes exceptional D:
it does not silently identify D with a retained-source closure.

If S_iB is the set of these simple off-line roots, the complete residual
decomposes as

    T_iB=|S_iB|+sum_{b not in S_iB} tau_iB,b.

This is an exact allocation and lower bound, not an upper bound. Multiplicity
greater than one remains in the second sum. It adds source labels to the
target-root count but is already forced by the complete ledger; it supplies
no new numerical capacity beyond it.

If z=q_B(b), composition of curve parameters also gives

    1=ord_b(h_i)=e_b(q_B) ord_z(g_i(p,q)).

Hence both factors are one. In particular the target parametrized branch
is immersed at z, and the marked cubic is smooth and transverse to that
branch. Other branches of Gamma_3 at the same target point need not be absent.

## Exact obstruction to adding only the local full Jacobian

The following construction is in the category of meromorphic surface germs.
It is not asserted to descend to original polynomial source coordinates.
Its purpose is to test precisely whether local residue data plus the full
two-form identity can forbid the simple root established above.

**Lemma 2 (simultaneous residue-preserving differential lift).** Let p(v),q(v)
be holomorphic germs at v=0 such that (p'(0),q'(0)) is nonzero. Fix arbitrary
integers r>=1, rho>=1 and a<=rho. There are meromorphic germs x,y and
holomorphic germs P,Q on the smooth (u,v) surface such that:

* B=(u=0), (P,Q)|_B=(p,q), and v_B(x)=-r;
* v_B(xy)=a, preserving an arbitrary permitted signed a;
* dP wedge dQ = dx wedge dy, with exact normal order rho-1;
* both restrictions g_i(P,Q)|_B equal g_i(p,q), simultaneously and exactly.

Choose constants A,C such that W'(0) is nonzero, where W=Aq-Cp. Set

    P=p(v)+A u^rho,   Q=q(v)+C u^rho,
    x=u^(-r),         y=F(u)-(rho/r)u^(r+rho) W(v).

Direct differentiation, retaining both outputs, gives

    dP wedge dQ = rho u^(rho-1) W'(v) du wedge dv,
    dx wedge dy = rho u^(rho-1) W'(v) du wedge dv.

If a<rho, take F(u)=u^(r+a). Then

    xy=u^a-(rho/r)u^rho W(v),

which has exact valuation a, including a=0 and negative a. If a=rho,
take F(u)=c0 u^(r+rho), choosing c0 so c0-(rho/r)W(0) is nonzero.
All claims follow. The two-form is nonzero for u nonzero near the point,
so x,y are local analytic coordinates there and the Jacobian of P,Q in
these local coordinates is exactly one, not merely a leading-order value.

The target map (w,v) -> (p(v)+Aw,q(v)+Cw) has invertible derivative at
the origin. Composing w=u^rho shows the (u,v) germ is a finite analytic
map germ of normal degree rho onto the smooth image branch. Thus this
construction even retains finite local mapping and arbitrary normal index.
It does not provide a global finite normalizer or markings for M_0,M_1.

Apply the lemma to the residues P_B(v),Q_B(v) at any candidate simple root.
Lemma 1 guarantees their derivative vector is nonzero. Every local identity
in both cubic restrictions and their difference is preserved by this lift.
In particular, a simple off-line root remains simple and off-line; it has
one reduced transverse divisor, just as the actual-source ledger requires.
The construction does not substitute a target curve for a Keller source.

**Precise no-go scope.** Allowing arbitrary meromorphic x,y near one
smooth boundary point, full differential equality and residue restrictions
cannot exclude such a root, force a>0, or strengthen the generic inequality
a<=rho. The construction realizes every integer a<=rho and every rho>=1
while fixing both residues. It does not refute an implication that uses
the specified original x,y, their global polynomial algebra, their
common resolution proximity data, or prescribed additional boundary jets.
It makes no assertion at singular/exceptional configurations it does not model.

## Missing source datum and next test

The exact discarded datum is simultaneous polynomial descent in one fixed
original source algebra: P,Q must both lie in C[x,y], those same x,y must
generate the source function field, and their expansions at all boundary
points must come from that single pair. Arbitrarily chosen local Darboux
coordinates do not satisfy this datum. Even a rational full-J pair can fail
descent: in a simpler germ P=v,Q=u,x=u^(-1),y=u^2 v gives

    P=x^2 y,   Q=1/x,   J_(x,y)(P,Q)=1.

This is only a rational chart; Q is not a polynomial. It is an explicit
check of the first missing bridge, not a model of the m=7 carrier.

The tested tactic therefore stops before any pole-divisor bound for q_B:
local germs at unramified finite roots contain neither its global pole
divisor nor the compatibility of the original x,y expansions around it.
To reopen, supply an actual-source restriction on that compatibility, such
as a bounded complete divisor of the first nonzero transverse source
Wronskian, with its singular, exceptional and infinity corrections, or an
evaluated common-resolution proximity table. Such a restriction must be
derived for the original polynomial pair, not imposed on a fresh germ.

This packet does not construct those data. For every actual B the complete
ledger and all signs of a_B remain unchanged; no retained, other missing,
exceptional, repeated-root or infinity term is canceled. Neither a uniform
T_iB bound nor m=7 exclusion nor JC2 follows.

## Review and narrowing record

Claim/consumer: exact simple-root allocation plus scoped local differential
no-go for the off-line part of NORMALIZER_DIVISOR_BRIDGE.
Falsifier: an algebraic error in the lift, a simple-root divisor sum with
two positive terms, or a claimed implication using only the stated germ
data that the construction violates.
Oracle: full symbolic differentiation above and the independent local-ring
regular-parameter argument for the simple-root divisor; no finite search
is used as universal evidence.
First gap: simultaneous descent and proximity of the original polynomial
source, including the complete pole and exceptional divisors.
Sharpness before/after: L3/L3. Information removed: full local differential
equality alone is not the missing extra constraint at a simple off-line root.
Wall: proved only for the meromorphic-germ tactic; actual-source wall unknown.
Next distinct action: constrain actual polynomial descent/proximity globally.
This is author-level evidence, with promotion reserved to the controller.
