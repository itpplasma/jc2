# Genuine exterior covers survive the signed gluing test with BOTH signs

21 September 2026. Exact topological construction plus AUTHOR-PROOF.
Independent source review pending. This is NOT a polynomial Keller map,
not a proof of T1 or source T2, and not a counterexample to JC2.
Consumer: test the remaining source-forcing implication after packet 01.

## 1. Marked torus-knot group and actual finite cover

For the positive (3,4)-torus knot use

    h central, x^3=h^(-1), y^4=h, m=(xy)^(-1).

Its exceptional pairs are (3,1),(4,-1), so its signed relative Euler sum,
in the meridian section, is 1/3-1/4=1/12. This is the convention in 01.

On Omega={0,...,9}, with left composition, define

    x=(0 1 2)(3 4 5)(6 7 8),
    y=(0 1)(2 4 3 9)(5 8 7 6),
    h=identity.

These satisfy all relations. The orbit of 0 is all ten points. Standard
covering-space construction therefore gives a connected unbranched
finite cover of the marked torus-knot EXTERIOR, of degree ten.
This is a genuine topological cover, not just an Euler ledger.

The product xy has cycles

    (0 2 5 6 3 9), (1), (4), (7), (8).

The meridian has the inverse six-cycle and the same four fixed points.
Declare the four singleton boundary components retained and the six-cycle
boundary missing. The labels are invariant under the boundary peripheral
action <m,h>; this is not a claim about a larger global component
peripheral subgroup in an unspecified plane-curve complement.

## 2. Genus, inherited cones, and actual chosen filling

There are four x-cycles and three y-cycles. The orbifold cover has five
boundary circles. Its underlying surface therefore has

    2-2g = 4+3+5-10 = 2,

so g=0. The only genuine inherited cones are

    (3,1), (2,-1).

The three full x-cycles give order-one pairs (1,1), and the two full
y-cycles give order-one pairs (1,-1). Their net integer contribution is
+1. Thus the relative Euler sum is

    1 + 1/3 - 1/2 = 5/6 = 10/12.

It would be wrong to drop the integer +1 before imposing the caps.

Fill the four retained boundary components by their actual chosen meridian
sections. Fill the remaining boundary by the primitive slope

    lambda = h_0 - h,

where h_0 is the lift of m^6. In the notation of 01 this is

    e=6, a=1, alpha=1, L=7,
    e*a = L*alpha-1 = 6.

So it satisfies the source packet's canonical NUMERICAL relation. That
relation by itself does not supply a source corner or a global polynomial
map. The cap is a specified solid torus in this constructed 3-manifold.

Every filling is regular. The closed manifold is Seifert over S2 with
exactly two cones of orders 3 and 2, and

    E_Z = 10/12 - 1 = -1/6,
    |3*2*E_Z|=1.

It is S3, not merely a homology sphere: the two-cone manifold is a lens
space, and its genus-one gluing determinant has absolute value one.
After eliminating the order-one pairs and the cap relations, a reduced
presentation is

    <u,v,h | h central, u^3 h=1, v^2 h^(-1)=1, uv=1>.

Eliminating v=u^-1 gives h=u^-2 and u^3 u^-2=u=1, then h=v=1.
This supplies a second exact group check consistent with the lens-space
argument, not an appeal to abelianization as a general sphere test.

The signed global balance is also exact:

    chi_orb = 1/3+1/2=5/6,
    chi_orb - 7*E_Z = 5/6+7/6 = 2 = 2/a.

It realizes the TWO INHERITED, SMALLER ORDERS row of packet 01:

    (p,q)=(3,4), (A,B)=(3,2), k=1, epsilon=-1,
    2*k*A*B = p+q+A+B = 12.

## 3. A compatible local corner; still not a global source

The empty-tail local numbers

    b_0=1, e=6, l=2, k_corner=e*l=12,
    p=3, q=4, alpha=1, c=b_0=1

give a=alpha*l-c=1 and augmented neighbor coefficient
k_corner-p-q=5=c*e-1. For example the literal Laurent germ

    Q=u^-4,
    P=u^-3*(1+u^12*w^6)

has

    dP wedge dQ = 24*u^4*w^5 du wedge dw.

Thus the proposed corner exponent, adjunction equation, angular lift,
primitive cap slope, and global Seifert sphere test are numerically and
locally compatible. This does NOT show that the local volume form is a
constant-Jacobian polynomial coordinate form on A2. Nor does it supply an
actual minimal source compactification or a nonproper divisor.

## 4. An explicit positive-sign cover also survives the numerical test

The positive-sign single-cap conclusion in packet 03 is not itself an
exclusion. For the positive (2,3) exterior use pairs (2,1),(3,-1), so
3*1+2*(-1)=1. On six sheets choose

    x=(0 1)(2 3)(4 5),
    y=(0 1 2)(3 4 5), h=identity.

The action is transitive. The product xy has cycles

    (0), (1 3 5 2), (4).

There are no existing genuine cones, and the base is a sphere with three
holes: 3+2+3-6=2. Retain its two singleton boundaries, and fill the
four-cycle boundary by lambda=6*h_0-5*h. The numbers are

    mu=6, d=2, e=4, a=6, alpha=5, L=5,
    e*a=24=5*5-1,
    E_fill=6/6-5/6=1/6.

The single new cone has order six. The integral determinant is +1; this
constructed Seifert filling is S3. It realizes exactly the positive row
with a=L+1 and one missing cap.

Even the finite-tail numbers can be matched locally: use b_0=1 and tail
[-5], so alpha=5,beta=1,c=4; set l=2,k_corner=e*l=8. Then
 a=alpha*l-c=6 and alpha*(k_corner-L)=15=c*e-1.
This is NOT an actual affine Keller source. In particular the known
complete (2,3) plane-curve exclusions are not contradicted: no compatible
source complement or finite singularity filling has been constructed.

## 5. The T1/source-realization issue is essential

Filling only the four retained meridian boundaries leaves a Seifert
manifold with base a disc and two cones of orders 3 and 2. Killing its
regular fibre maps its group onto C3*C2, a nontrivial group. Thus the
exterior plus retained discs does not already provide the required simply
connected affine source. No argument identifies this 3-manifold group
with the full T1 quotient for an unspecified plane-curve source: that
would require its actual finite-stratum kernel and attachments.

This example proves only the following negative statement:

    exterior cover + N=1 + local canonical cap numbers
      + retained boundary discs + full S3 filling
    do not, by themselves, contradict degree greater than one.

Consequently one must neither delete epsilon=-1 from the global balance
nor claim that 01's finite list has no survivors. What is still required
is an actual-source argument tying T1 and the FINITE source Euler/defect
budget to these remaining filling patterns. Positive Jacobian in an affine
chart is not a proved sign condition on the relative Seifert Euler sum.

A possible positivity route would need to identify a complete algebraic
source link, not merely selected lifted fibres as a sublink. Generic
quasipositivity is insufficient as a replacement: B. Bode's primary paper
Quasipositive links and electromagnetism, arXiv:1907.10349v1, Theorem 1.2,
constructs arbitrary links as sublinks of transverse complex links. The
statement was read in parsed PDF text; the web screenshot failed (cache
miss). No large-radius or actual-Keller strengthening is imported from it.
URL: https://arxiv.org/abs/1907.10349

## 6. Verification boundaries

The companion checker independently computes cycles, connectedness, genus,
all order-one contributions, and the determinant of the full integer
presentation before cancellations. It verifies the Laurent differential
by integer exponent arithmetic. These finite checks do not prove any
unwritten algebraic source interface or the universal T123 theorem.

The search used to find this witness fixed x and tried the finite cycle
type (4,4,2) for y. Only the displayed witness, not completeness of that
search, is used in the theorem/control. No stronger model, independent
reviewer, GAP, Sage, or Lean run is claimed.
