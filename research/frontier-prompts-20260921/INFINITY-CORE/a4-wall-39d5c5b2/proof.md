# EXACT TARGET

21 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Astra discovery worker; live main at authoring
`f9e5badf3d1c3cc062157578d41c30201d733d96`.

For the literal member

    P=s^4-s^6,
    Q=s^9-3s^7/2+3s^5/8+s^3-3s/2                    (d=45/64),

construct three actual local groups, at s=0 and s=+/-sqrt(2/3), with
connectors in ONE actual normal-circle tube, which jointly generate
G=pi_1(C^2 minus C). The two endpoint germs are A4 and the central point
is smooth. The conclusion concerns C as the COMPLETE reduced nonproper
divisor of a hypothetical polynomial Keller source, not a component of a
larger divisor. Its consumer is reviewed C/300 with C/201--202 and
C/284--285. N=6 is the target projection degree, not source degree mu.

This removes the need to specialize the generic family theorem through
the A4 wall or to invoke AB4's false equal-label endpoint adjustment.
The same exact estimates yield a corollary for every REAL d>=45/64 in
the original family

    Q_d=s^9-3s^7/2+3s^5/8+(19/64+d)s^3+(-3/32-2d)s.

No generic-to-special argument or independent rewhiskering is used.

## FIRST UNSUPPORTED BRIDGE

Before this construction the missing implication was: the actual
four-sheet hub can attach the two A4 caps in the common source frame.
The proof below supplies literal vertical disks and actual comparison
loops inside the acquired hub. It does not assert a universal wall-crossing
theorem for other families.

## 1. Falsification and full-braid controls

Equal labels cannot justify the attachment: in F(a,b,c), the Artin
automorphism sigma(b)=bcb^-1, sigma(c)=b, sigma(a)=a gives
sigma^2(ab)=abcb c^-1 b^-1, not conjugate to ab. More strongly, with
H=<a,b>, K=<a,c>, sigma^4(c)=(bc)^2 c (bc)^(-2), the representation
a=b=(12), c=(23) sends <H,K> onto S3 but <H,sigma^4(K)> onto order two.
This is a braid/group control, not a Keller realization.

The local A4 braid is also retained: its two punctures have difference
of order (c-x)^(5/2), so a local loop gives five half twists, not the
three of an A2 cusp. Both meridians remain in the full endpoint local
group; that group is never declared cyclic.
An exact mutation oracle sends the two local free meridians to the
reflections i -> -i and i -> 1-i on Z/5. They generate D5. The Artin
automorphism sigma(a)=aba^-1, sigma(b)=a fixes this evaluated pair after
five iterations but not after three. Thus an actual A4 local quotient
can retain data lost by substituting the A2 braid. This is a local-group
control, not a global Keller source.

The straight-corridor inequality itself has an exact hostile boundary.
For d=44/64 and inner/outer normalization ratio r=9/10, its cleared
difference numerator is 160971/1000000>0. At r=0 it is 5-44<0.
Thus the sign used below fails just below the A4 wall and an actual
inner/outer collision occurs between those ratios. This prevents
silently extending the literal strip through the generic side of the
wall. It does not refute another correctly based construction there.

## 2. Literal source and selected points

Keep Q_d from the target. P is finite of degree six, so the map from A1
to its image is finite. It is birational for every d: a nontrivial
polynomial right factor would have degree dividing both 6 and 9, hence
three. Write P=A o g with deg A=2, deg g=3. The local degree four at 0
forces g(s)-g(0)=lambda s^2(s-r), r!=0, and A ramified at g(0).
Then the two remaining critical points of P would be r and 2r/3, whereas
they are +sqrt(2/3) and -sqrt(2/3), a contradiction. Thus the given
parameter line is the actual normalization.

Set a=sqrt(2/3), c=4/27. The critical fibres of P are

    P=0: 0 (multiplicity four), +1, -1;
    P=c: +a,-a (multiplicity two each), +i/sqrt(3),-i/sqrt(3).

At d=45/64, Q(0)=0, Q(1)=-5/8, Q(-1)=5/8 and

    Q(a)=-74sqrt(6)/243,       Q(-a)=74sqrt(6)/243.

The other two P=c ordinates are nonzero and purely imaginary, so all
three selected images are unibranch with exactly one normalization
preimage. The centre is smooth since Q'(0)=-3/2. The endpoint A4
calculation is explicit: for h=s-a, X=P(s)-c, Y=Q(s)-Q(a),

    X=-8h^2/3-28sqrt(6)h^3/9-9h^4-2sqrt(6)h^5-h^6,
    Y+13sqrt(6)X/48-747sqrt(6)X^2/1024
                      =-81h^5/2+O(h^6).

Hence the primitive pair is (2,5); odd symmetry gives the other endpoint.
For real d>=45/64 the centre is smooth and the three selected points
remain isolated unibranch values. The endpoints are A2 when d>45/64,
since P''Q_d'''-Q_d''P'''=3(64d-45) modulo 3s^2-2.

## 3. Exact strict separation on the whole corridor

For 0<x<c, the three roots of z^2-z^3=x consist of two positive roots
u^2,v^2 and one negative root -b^2, with

    0<u<a<v<1,         0<b^2<1/3.

Thus the six actual normalization roots are +/-u,+/-v,+/-ib. Put r=u/v,
so 0<r<1. The equality P(u)=P(v) gives

    v^2=(1+r^2)/(1+r^2+r^4).

Write d=45/64+epsilon, epsilon>=0, and define

    m=r^2-r+1,             p=r^2+r+1,
    G_-=5r^4-7r^3+13r^2-7r+5
        =(1-r)^2(5r^2+3r+5)+9r^2,
    G_+=5r^4+7r^3+13r^2+7r+5.

Both G_- and G_+ are strictly positive. Direct substitution into the
literal Q_d, retaining its full nine-degree expression, gives

    [Q_d(v)-Q_d(u)]/v
      =-(1-r)^3 [8(1-r)^2 G_-+64epsilon m^3]/(64m^4),

    [Q_d(v)+Q_d(u)]/v
      =-(1+r)^3 [8(1+r)^2 G_++64epsilon p^3]/(64p^4). (1)

Consequently Q_d(v)<-|Q_d(u)| throughout the open corridor. At epsilon=0
the difference vanishes as (1-r)^5 at its right endpoint; no strict
interior inequality is lost.

There is also no central collision. Write Q_d(s)=s H_d(s^2), where

    H_45/64(z)=z^4-3z^3/2+3z^2/8+z-3/2,
    H_d(z)=H_45/64(z)+epsilon(z-2).

For 0<=z<=1, z^4-3z^3/2<=-z^3/2 and
3z^2/8+z-3/2<=-1/8, so H_d(z)<0. For 0<=z<=1/3,

    H_45/64(-z)=z^4+3z^3/2+3z^2/8-z-3/2
                    <=71/648-3/2<0,

and epsilon(-z-2)<=0. Therefore Q_d(u), Q_d(v) are strictly negative,
and Q_d(ib) is strictly negative imaginary. Define the positive numbers

    A(x)=-Q_d(u),   C(x)=-Q_d(v),   B(x)=-Im Q_d(ib).

The ACTUAL six punctures, throughout this same real corridor, are

    +/-A(x), +/-iB(x), +/-C(x),       0<A(x)<C(x), B(x)>0. (2)

No permutation has been substituted for a braid. Formula (2) is an
explicit collision-free motion in the punctured fibre. In particular no
finite singularity of the complete curve projects to 0<x<c.

## 4. The acquired hub is an actual cyclic local image

Choose x_*<c sufficiently close to c, to be specified for the caps below.
For 0<=x<=x_*, take the vertical rounded rectangle

    |Re y|<w(x)=(A(x)+C(x))/2,
    |Im y|<M,

where M exceeds max B(x) by a positive margin; at x=0 use A=B=0 and
C=d-5/64>0. Its corners may be rounded far from the real punctures.
It contains exactly the four central punctures and excludes the two outer
ones. Its boundary has positive distance from the curve on this compact
interval. Extend these disks over a sufficiently thin simply connected
complex neighborhood W of [0,x_*], avoiding c and all other discriminant
values. Only the central projection branch value 0 is included. Compactness
and the strict margins provide a vertical disk bundle E over W with
curve-free boundary collar and a proper degree-four central multisection.

Let b_* be a basepoint in the regular hub fibre and H the image of
pi_1(E minus C,b_*) in G. A punctured regular fibre surjects onto
pi_1(E minus C): after removing the finitely many exceptional base values,
the punctured-disk bundle has fibre generators and section lifts of base
loops; the curve-free collar supplies a section over W and contracts
those base loops on restoring the exceptional fibres. Choose the regular
fibre near 0, where its four punctures all lie in a small local ball B0
around the smooth central germ. Its punctured-fibre group maps into the
image K0 of pi_1(B0 minus C), with its connector inside E minus C.
Conversely B0 is contained in E. Therefore

    H=K0.                                                     (3)

Since the germ is smooth, K0 is a cyclic image of its normal meridian.
The proof uses all actual hub monodromy; it is not a claim that the four
strands have trivial braid. Any path comparison made INSIDE this acquired
region has image in H.

## 5. Literal A4 caps and the one-tube connector certificate

Choose disjoint sufficiently small local balls B_+,B_- at the two endpoint
images, containing no other branches. Their vertical slices over x_* are
round disks E_+,E_- containing respectively the two local punctures
Q_d(u),Q_d(v) and their negatives. This is possible for x_* close enough
to c because each selected endpoint has just one normalization preimage
and local P-degree two. No assumption on cusp order is needed here.

Let D be the hub rectangle over x_*. Take the balls small enough that their
slices meet only the two vertical sides of D, away from its corners. Each
E_j intersects D in a single disk containing the inner puncture only:
its two local punctures lie on opposite sides of the corresponding line
Re y=+/-w(x_*). The disks E_+,E_- are disjoint. Their successive unions
with D are disks, and D union E_+ union E_- contains all six punctures.
These are the original explicit rectangles and caps, not a replacement
of a transported disk by a same-label disk.

Choose v_j in (D intersect E_j) minus C on a small normal circle about
the corresponding inner branch. Choose the global b_* on such a normal
circle inside the hub. Fibre stems sigma_j from b_* to v_j may be taken
inside D minus C. Source connectors tau_j can also be taken inside
E minus C: follow the inner normalization branches s=+/-u toward the
endpoint neighborhoods, joining the positive and negative arms by a
small source-parameter detour around s=0. Their images are smooth and
have no self-intersections on the real corridor by (2). The short detour
and its normal push-off lie inside the hub near the smooth central germ.

Use the oriented normal-circle tube over the union of those compact
smooth-curve paths. Shrink its radii so it stays in E until v_j; near
the endpoints it already enters the chosen local balls. The connector
to K0 is chosen in this same tube and inside E. Thus all three source
connectors belong to one actual tube, with no arbitrary rewhiskering.

The comparison loop h_j=tau_j sigma_j^(-1), with the common endpoint
and common basepoint, lies in E minus C. By (3), h_j belongs to H.
Hence, writing L_j for the endpoint local image with fibre stem sigma_j,

    <H,L_+,L_->=<H,h_+L_+h_+^-1,h_-L_-h_-^-1>.              (4)

This is an explicit H N_G(L_j) certificate, with normalizer factor 1.
It does not require either endpoint group to be cyclic. The A4's five
half twists remain inside its actual local group.

Van Kampen on the three punctured disks, whose overlaps are connected,
puts the entire six-puncture fibre image inside the group on the left
of (4). The monic affine fibre-surjection then yields all of G: bounded
P bounds s, hence Q_d(s), so there is no finite-base escape. Equation
(4) proves that the SAME tube-based K0,K_+,K_- generate G.

## 6. Complete-source consumer, remaining scope and controls

If this complete irreducible A1-normalized curve were the nonproper
divisor of a polynomial Keller map of field degree mu>1, C/201--202
supplies the actual finite normalization and retained source cover.
The three selected points are unibranch and their component-point graph
is a star. Apply C/300 with the actual tube connectors just constructed.
It gives a common retained sheet fixed by all three local groups.
Their joint generation contradicts transitivity of the actual connected
complement cover. This excludes the A4 member, and by the identical
proof every real d>=45/64, at AUTHOR-PROOF level pending review.

All other finite singularities and the actual infinity germ are retained;
none was removed by deformation or a guessed source. At the A4 member,
the exact collision resultant, with the diagonal divided out first, is

    Res_t((P(t)-P(s))/(t-s),(Q(t)-Q(s))/(t-s))
      =(3s^2-2)^4 U(s^2)V(s^2)/2^15,
    U(z)=8z^4-12z^3+3z^2+8z-12,
    V(z)=225z^4+15z^3-119z^2+279z+225.

U,V are squarefree and disjoint, and neither vanishes at 0 or 2/3.
Their sixteen simple normalization parameters are not projection critical.
A simple resultant zero at an immersive parameter has exactly one
transverse partner: tangency or two partners would raise its multiplicity.
Consequently these give eight ordinary nodes outside the two A4 points.
At infinity, with t=1/s, x=P/Q and zeta=1/Q, x has order three,
zeta has order nine, and

    zeta+x^3+(2d+15/32)x^5=-135t^17/64+O(t^19)  (d=45/64).

Its infinity branch is therefore (3,17), with line contact nine. These
identities are checked in `check_controls.py`; the consumer also permits
arbitrary additional nonnegative defects, so the node count is not a
hidden generation premise.

SCOPE: the requested A4 wall and the infinite real ray d>=45/64. In the
conditional thirteen-value envelope, only d=45/64 lies on that ray; thus
this removes one previously uncovered wall after review. The ray also
contains d=1, an alternative direct seed outside that envelope.

RESIDUAL: arbitrary complex d outside this ray are not covered by THIS
construction. The cofinite marked-continuation packet and its reviews
remain separate. No generic-to-special theorem, all-but-four theorem,
universal special-infinity producer, or unrestricted JC2 proof is claimed.

MUTATION CONTROLS: dropping the actual-region comparison condition fails
by the S3 pure-braid control; changing d to 44/64 breaks strict separation;
replacing the A4 local braid by A2 loses its order-five endpoint contact;
identifying N=6 with mu would change the actual source problem.
