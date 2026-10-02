# Full-output formal corner algebra for the moving weighted Euler family

2 October 2026. NEW exact full-family relations and a precise boundary block.
No sign, properness, or JC2 promotion. Independent review pending.

## Frozen inputs and scope

Base commit: d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa.
Independently measured SHA-256 of `git diff --binary HEAD`, including staged
changes: fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825.
Read weighted-euler-globalization-20261002/result.md,
source-corner-obstruction-20261002/x-pole-exclusion.md, b0-path.md, and the
complete-corner conventions in residue-cross/campaign-20261002/luna-review.md.

Use ONE arbitrary P,Q in S=C[x,y], J(P,Q)=kappa in C*, without source degree
bounds, extra genericity, or restrictions to principal valuation extensions.
Let r,s in C* and a,b arbitrary. Use the ORIGINAL coordinate outputs and

    E_ab = (1/kappa)[(r(P-a)Q_y-s(Q-b)P_y) partial_x
                   +(s(Q-b)P_x-r(P-a)Q_x) partial_y].

The all-center relations below are unconditional polynomial identities.
Assertions about a two-corner residue presentation remain conditional on
its actual strict support and isolatedness hypotheses at that center; those
hypotheses are not automatically preserved by changing a,b. Positive RNS
weights, finite-etale centers, and strict Hamiltonian corners m,n>=2 are
included wherever the corner specialization is used.

## 1. The complete x-pole chart uses BOTH outputs

Put u=1/x, v=y, p=deg_x P, q=deg_x Q, and

    A=A_ab=u^p(P(1/u,v)-a), B=B_ab=u^q(Q(1/u,v)-b),
    L_A=u*A_u-p*A,              L_B=u*B_u-q*B.

A,B are actual polynomials, with no deleted lower row. L_A,L_B, A_v,B_v
are independent of a,b. The full Keller equation is exactly

    L_A*B_v-A_v*L_B = -kappa*u^(p+q-1),                 (J)

or equivalently

    u*(A_u*B_v-A_v*B_u)-p*A*B_v+q*A_v*B
      =-kappa*u^(p+q-1).

Define the full moving Euler numerators

    C=r*A*B_v-s*B*A_v,
    D=r*A*L_B-s*B*L_A
      =u*(r*A*B_u-s*B*A_u)+(s*p-r*q)*A*B.

Directly from the original source-coordinate formula,

    E_ab(x)=kappa^(-1)*u^(-p-q)*C,
    E_ab(y)=kappa^(-1)*u^(1-p-q)*D.                     (E)

These signs use P_x=-u^(1-p)*L_A and Q_x=-u^(1-q)*L_B.
Applying E to P-a and Q-b, or expanding and using (J), gives

    D*A_v-C*L_A = r*kappa*u^(p+q-1)*A,
    D*B_v-C*L_B = s*kappa*u^(p+q-1)*B.                 (S)

This is an exact simultaneous pair of full-output syzygies, not a
Hamiltonian-leading-form constraint.

Every center is retained explicitly. If A0=A_00,B0=B_00, then

    A=A0-a*u^p, B=B0-b*u^q,
    C=C00-r*a*u^p*B0_v+s*b*u^q*A0_v,
    D=D00-r*a*u^p*L_B0+s*b*u^q*L_A0.                   (F)

There are no omitted mixed a*b terms. This makes the full parameter
family concrete in the SAME formal carrier C[a,b][[u,v]].

## 2. Exact corner clearing and the new local-algebra consequence

At a fixed center suppose E=X_H+(r+s)x partial_x, with strict rectangle
H having deg_x H=m>=2 and its x-edge coefficient a_H*v^n, n>=2,
a_H!=0. Then deg_x E(x)=m and deg_x E(y)=m-1. Therefore

    ord_u C=ord_u D=h=p+q-m>=0,
    c=C/u^h, d=D/u^h

are EXACT minimal u-cleared denominators. The equality of orders follows
from those actual source degrees; it is not presumed for arbitrary
centers or an arbitrary H support. Extra cancellation is already included
in h. More generally C,D may have different u orders, in which case
the displayed equal-h specialization is not used.

Let O=C[[u,v]], and assume (c,d) is (u,v)-primary. This isolatedness is a
separate necessary hypothesis for the local Artin algebra and local
Grothendieck residue. Set B_corner=O/(c,d). Then (S), divided by u^h,
proves the new actual-output annihilator equations

    u^(m-1)*A=0, u^(m-1)*B=0 in B_corner.              (A)

The corner residue in the convention dx wedge dy/(E(x)E(y)) is exactly

    Res_(u=v=0) [-kappa^2*u^(2m-3) du wedge dv/(c*d)].  (R)

No monomial approximation of c,d has been made. Removing their exact
common power u^h is denominator clearing, NOT ideal saturation by u.
Saturating (c,d) by u would erase its supported boundary algebra.

The original Keller coefficient matrix in (S) has determinant

    det [[-L_A,A_v],[-L_B,B_v]]=kappa*u^(p+q-1).

It is invertible off u=0 but degenerates at the corner. Consequently
(A) does NOT imply A=B=0 in B_corner: u is nilpotent there, and dividing
by u^(m-1) is invalid. A common first attempted elimination bridge is
therefore explicitly blocked, even before any residue sign is claimed.

## 3. The opposite complete corner and orientation

At the y-pole/x-zero corner put t=1/y, z=x, p'=deg_y P, q'=deg_y Q,
A'=t^p'(P(z,1/t)-a), B'=t^q'(Q(z,1/t)-b), and define L',C',D'
by the same displayed formulas with t,z,p',q'. The signs become

    L_A'*B_z'-A_z'*L_B'=+kappa*t^(p'+q'-1),
    E(y)=-kappa^(-1)*t^(-p'-q')*C',
    E(x)=-kappa^(-1)*t^(1-p'-q')*D',
    D'*A_z'-C'*L_A'=-r*kappa*t^(p'+q'-1)*A',
    D'*B_z'-C'*L_B'=-s*kappa*t^(p'+q'-1)*B'.

Here dx wedge dy=+t^(-2)dt wedge dz. Under the strict y-edge of degree
n, the exact common factor is t^(p'+q'-n). The local algebra annihilates
t^(n-1)A',t^(n-1)B'. The original ordered denominator tuple
(E(x),E(y)) clears to (d',c'), in that order. Thus its Grothendieck
residue is

    Res_(d',c') [+kappa^2*t^(2n-3) dt wedge dz/(d'*c')],

or, after explicitly interchanging the ordered denominator tuple,

    Res_(c',d') [-kappa^2*t^(2n-3) dt wedge dz/(c'*d')].

The rational differential has the positive coefficient, but its product
notation alone does not specify the ordered residue cycle. The minus
sign in the second convention is the denominator-permutation sign.
Again isolatedness and complete boundary support are separate premises.
Both corners remain; the x-heavy exclusion theorem cannot be transferred
to this opposite corner by discarding its reversed inequality sign.

## 4. The precise all-center boundary transport obstruction

The affine commuting transport fields are nabla_a=partial_a+D_P and
nabla_b=partial_b+D_Q. Their actual x-pole chart coefficients are

    D_P(u)=-kappa^(-1)*u^(2-q)*B_v,
    D_P(v)=+kappa^(-1)*u^(1-q)*L_B,
    D_Q(u)=+kappa^(-1)*u^(2-p)*A_v,
    D_Q(v)=-kappa^(-1)*u^(1-p)*L_A.                    (T)

These are exact Laurent expressions. Polynomial source coefficients in
x,y do not make (T) regular in O. To claim regular corner transport one
must prove the needed u-divisibilities of THESE numerators and preservation
of the complete moving corner ideal; an affine commutator identity alone
supplies neither. The exact rows (F) also show that center variation can
reduce the common u order h, changing the clearing and rectangle.

At a ramified missing branch, multiplication by a boundary power to
saturate the foliation changes its time field. One may not use the
saturated transport as regular transport for the original residues.
The frozen Laurent globalization control demonstrates this distinction:
its saturated foliation is regular transverse at a finite missing mark,
while its time field has pole order n-1 and its map has ramification n.
Its failed original-source row is P=1+x^(-n), not a missing lower H row.

## 5. Gain, first gap, and surviving suffix

NEW established output: exact full moving corner equations (J),(E),(S),
(F); exact strict-corner annihilator relations (A); both orientation
conventions; and an explicit full-output divisibility test (T) for any
proposed boundary extension. All lower coefficients and both outputs
are retained at all centers.

First gap for a sign producer: deduce from this actual-source system a
constraint on the complete local residue functional (R), or on its
source-derived marked branch allocation. The annihilators constrain the
Artin algebra but do not bound its residue functional. Complex corner
residues have no inherited order, and nilpotent boundary powers cannot
be divided out. The total scalar residue identity and its derivatives
are not used as a new allocation theorem here.

First gap for an all-center transport producer: establish regular
transport across every ramified boundary stratum using the actual
numerator divisibilities and the complete moving ideals. This is absent;
neither a selected finite prefix nor a leading H rectangle establishes it.

If a genuine marked source inequality is produced after this bridge,
the b0-path direct contradiction remains available with its complete
source-admission hypotheses. Alternatively complete coordinate residue
moment extension would imply finiteness by the earlier zero-scheme
consumer. Neither missing producer is asserted by this packet.
