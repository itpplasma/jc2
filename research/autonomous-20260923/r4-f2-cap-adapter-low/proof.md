# Higher-residue peripheral map of a smooth missing cap

23 September 2026. AUTHOR-PROOF, awaiting fresh independent review.
Owner: r4_f2_actual_cap_adapter_low. Base: c575a723da6686c02a6961dcc6f6066e5fdde9e0.

The reader is a reviewer of the actual R4 source adapter. The claim is a
necessary peripheral map, not an exclusion. It removes residue degree one
from the selected smooth-prime corner and cap calculation in Bridge B.
Other missing primes, singularities away from the selected prime, and
other target components are retained throughout.

## Claim and consumer

Let X=A2 be the original Keller source, Y its full finite normalizer,
and pi:Y->A2 the finite map. Select a missing prime M=A1 along which Y
is smooth. Let e be its normal ramification index and f the degree of
M->C^nu=A1, where C is its individual image component. Use an affine target
frame in which the normalization has degrees 0<n1<n2. A generic linear
frame followed by canceling the common leading term supplies such a
frame. The claim also works with n1=0 when the image is a line.

Let J be the individual end knot of C, m its positive complex meridian,
and ell its preferred longitude in the target sphere. Let w_Q be the
exponent sum of its braid over the Q circle, and set

    c=w_Q-n2+1,       C_f=f(c-1)+1.

The symbol c is defined by this braid; no positivity or genus formula is
assumed for an arbitrary end. Let m_M be the positive normal meridian of M
and lambda its disk-cap meridian in the orientation specified below.
Then the actual torus above J has degree ef and

    pi_*(m_M)=e m,
    pi_*(lambda)=-f ell-C_f m.                         (1)

This torus and its disk cap occur in the original full source boundary.
Keeping every other boundary piece and applying its actual filling
recovers S3. Equation (1) does not replace those other pieces by a knot
exterior or impose any one-prime trace formula.

When an actual adjacent Seifert piece has primitive boundary fibre
h=t m+ell, write B=t-c and g=gcd(e,fB+f-1). Its primitive positive lift is

    h_*=(fB+f-1)/g m_M - e/g lambda,
    pi_*(h_*)=(ef/g)h.                                (2)

For the R4 component e=3,f=2 this specializes to

    image lattice = <3m, -2ell-(2c-1)m>,
    h_*=(2B+1)/g m_M-(3/g)lambda,  g=gcd(3,2B+1),
    fibre degree = 6/g.                              (3)

For a supplied cable h=ma m+ell, t=ma. The consumer is a full covering
and filling analysis at this marked end, retaining all other pieces.
No global Seifert structure is inferred from local cusp data. The first
checkpoint was the signed map (1), including its f=1 limit and the
reviewed degree-12 hostile control; all three are derived below.

## Actual compactification with other primes retained

Resolve the normalization of target P2 in the original source field,
without changing X and without modifying a neighborhood of the selected
smooth M inside Y. Denote the resulting smooth projective surface by V.
Resolutions of singularities on other missing primes remain in V minus X.
Let B be the reduced inverse image of target infinity and D=V minus X
the full reduced SNC boundary. The source-plane boundary is S3; its full
dual graph is a rational tree. The support B of the nef and big pullback
of the line at infinity is connected. These are precisely the hypotheses
and conclusions used in C/126, sections 1--2, including its allowance
for finite exceptional curves on other omitted primes.

The closure Mbar is a smooth P1. It meets B once transversally and meets
no other component of D at finite points: M is smooth in smooth Y and is
disjoint from the other omitted primes. The unique infinity attachment
can be arranged SNC by blowups over infinity. Two attachments would give
a cycle through the connected B. Further boundary-only blowups separate
all retained ends from that corner. These operations leave all other
missing and exceptional curves in D. Write Mbar^2=-b.

A disk Delta obtained by deleting the infinity disk from Mbar lies in the
smooth neighborhood of M, so its normal disk bundle exists regardless of
singularities elsewhere in Y. The complement D minus Mbar, with all its
components, is retained when describing this selected disk attachment.
The local replacement is S1 times D2 by D2 times S1; it does not identify
the rest of the boundary with a knot exterior. After every omitted piece
is restored, the boundary of a neighborhood of the FULL D is S3.

The full-boundary tree and curve adjunction are dimension-two inputs.
They do not apply to the threefold control in docs/control-normalization.md.

## Corner and marked collar

On the normalization of the target end choose u so Q=u^(-n2), and write
P=u^(-n1)A0(u). Since the residue map is polynomial of degree f, its
infinity local degree is f. On Mbar there is a coordinate v with u=v^f:
a unit multiplying v^f has an analytic f-th root. Near its SNC corner,
Q has pole order fn2 only along B. Taking the corresponding root of its
unit gives Q=v^(-fn2) throughout the corner, extending that parameter.

Put Mbar={w=0}, B={v=0}. The Keller form omega=dP wedge dQ has, in this
corner, divisor A{v=0}+(e-1){w=0}. There are no additional divisors there:
Keller etaleness removes them on X; other missing curves and retained
ends have been separated. Integrating the w derivative of P and absorbing
an analytic unit into w by an e-th root gives the exact corner

    Q=v^(-fn2),
    P=v^(-fn1)(A0(v^f)+v^k w^e),
    A=k-f(n1+n2)-1.                                  (4)

The possible exponent k is an integer, with no assumed sign. Adjunction
on Mbar now yields

    A-(e-1)b=-2+b,
    A=eb-2,       k=eb+f(n1+n2)-1.                   (5)

Other primes contribute zero to this intersection because they are
disjoint from Mbar. This is where multiplying the entire residue-one
formula by f would be wrong: the canonical degree of Mbar is always -2.

Define the actual target tube by

    (u,eta) -> (u^(-n1)(A0(u)+eta),u^(-n2)).

At a fixed small |u|=epsilon, choose eta radius below the minimum
separation of the actual normalization branches. This gives an embedded
tube even for a noncoprime or deep end, and it can be chosen disjoint from
all other target end tubes. No deformation to a monomial knot is used.
On the selected source component the exact map is

    u=v^f,     eta=v^k w^e.                           (6)

Thus its core wraps f times and its normal disk e times: its degree is ef,
not e, and its boundary torus is connected.

For completeness the cap is marked by the same collar mechanism as the
reviewed residue-one construction. The morphism to target P2 makes
P/Q regular at the corner, hence k+f(n2-n1)>=0. On a smaller full corner
|P/Q| is small, so the homogeneous target exhaustion can be chosen to
agree with |Q|^2. Its pulled-back logarithm is -2fn2 log|v| there.
Choose the plumbing norms to give the same logarithm on that corner.
Every other infinity chart has positive logarithmic coefficients plus a
smooth remainder. The interpolating level flow

    Z_s=-(h-h0)V / d(h0+s(h-h0))(V)

uses an inward radial field V positive on every interpolated level.
It is identically zero on the selected corner, where h=h0. Choose it
tangent to every retained end. This is the reviewed Lemma B construction;
finite exceptional curves elsewhere lie in the compact interior and do
not alter an infinity collar. Compactness and a finite partition of unity
supply a single flow while preserving all other components.

At |v|=epsilon^(1/f), take rho small enough that
|v|^k rho^e is below the chosen tube radius and the source corner size.
It can be made arbitrarily small even if k<0. The resulting solid torus
|w|<=rho agrees pointwise with the infinity collar of the normal bundle
of Delta. All retained neighborhoods are restored; their finite contacts
with M do not puncture Delta. No other missing neighborhood is discarded.

Let d0 be the positive v-circle and h0 the positive w-circle. The finite
normal frame is w_fin=v^b w up to a unit of winding zero, because the
normal bundle of Mbar has degree -b. Thus

    m_M=h0,         lambda=d0-bh0.                    (7)

This fixes the sign from the actual disk, not from a lattice determinant.

## Peripheral pushforward and fibre lift

Let h_eta denote one negative u-turn with eta fixed. Formula (6) gives

    pi_*(h0)=e m,     pi_*(d0)=-f h_eta+k m.

The reviewed Bridge B linking argument is entirely on the target tube:
the fixed-eta push-off is P(t)+eta t^n1 over Q=t^n2, t=1/u.
Its diagonal linking contribution is n1 and its off-diagonal contribution
is the braid writhe w_Q. The tube separation bounds justify shrinking eta
in the off-diagonal differences. Consequently

    h_eta=ell+(w_Q+n1)m.

Combining this with (5) and (7) gives

    pi_*(lambda)=-f ell+[f(n1+n2)-1-f(w_Q+n1)]m
                =-f ell-[f(c-1)+1]m,

which proves (1). Its lattice has determinant -ef. In particular at f=1
it is exactly the reviewed image -ell-cm, and (2) reduces to the reviewed
B/g m_M-e/g lambda, with fibre degree e/g.

To prove minimality in (2), suppose a m_M+b lambda maps to d(t m+ell),
where d>0. Comparing longitude coefficients gives b=-d/f, so d=fq for
an integer q>0. Comparing meridians then gives

    e a=q(ft-C_f)=q(fB+f-1).

The smallest q is e/g. The resulting coefficients are coprime because
g=gcd(e,fB+f-1). This proves both the primitive lift and its degree,
including the zero case fB+f-1=0. No monodromy-triviality premise is used.

## Degree-12 and finite-germ controls

The reviewed finite-map control has source coordinates (a,b),
F=ab and
G=-a^2/2-ab^3-ab^5/2+b^6/6+b^8/4+b^10/10, with Q=-60G.
Its sole ramification curve is E={a=b^3+b^5}; Jac(F,G)=(a-b^3-b^5)^2.
The residue parameter is s=b^2 and its image has

    p=s^2+s^3,       q=80s^3+135s^4+54s^5.

The end has degrees (3,5), hence its coprime end knot is T(3,5), w_Q=12,
c=8, and h=15m+ell. The proposed adapter predicts, consistently,

    pi_*(lambda)=-2ell-15m,       pi_*(m_E)=3m,
    h_*=5m_E-lambda,              fibre degree=2.

The local corner/adjunction calculation applies to this smooth finite
map as well, because its entire ramification divisor is 2E. It gives
no contradiction. Its etale complement is A1 times G_m, not A2; the full
source boundary has the topology of S1 times S2, not S3. Its cost is 12,
not the actual-plane budget mu-1=11. Thus retaining the actual source
sphere is essential for any later exclusion. This control does not kill
(1); it kills any assertion that (1) alone excludes f=2.

The LC-k signatures concern links of finite germs around a chosen point,
with local residue degree k. Here f is the global degree at infinity and
lambda bounds the affine disk of the whole selected M. Their tori,
framings and carriers are different. None of the LC-k fibre identities
is substituted for (6) or for h_eta. The reviewed C3 theorem supplies
smoothness along an actual e=3,f=2 prime, so this theorem applies to that
prime without changing its carrier.

## Scope and next mathematical bridge

This is an actual-source peripheral adapter at a smooth selected prime,
with arbitrary other missing primes left in place. It supplies neither
a one-prime trace nor a central fibre on the full target complement.
For e=3,f=2 a supplied end fibre has degree two or six, according as
3 divides 2B+1 or not. Turning this into an exclusion requires the full
covering-piece gluing and the simultaneous original-source fillings.
That is the next missing bridge; a local finite-cusp signature does not
supply it. R4 and unrestricted JC2 remain open.

Source inputs and read depth are pinned in freeze.json: C/126 sections
1--3, the marked collar sections 1--3, Bridge B sections 0--2 and its
independent review, CAP_hM and its Opus review, CAP-SI sections 0--3,
the actual C3 statement, and the degree-12 proof and scoped Luna review.
This packet imports these project theorems at their stated scope, and
makes no new literature certification or priority claim.
