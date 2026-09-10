# Degree tests for the repaired torus lift, with exact scope controls

10 September 2026. Separate symmetry lane, not a restart of Magnus or Newton
research. Base f58b708559c33409e4e866bf79e3feb47644f95c; main observed through
2374da88a2509694230ce78b8f2082ba95765c7d. Author derivations, independent review
pending. The local-finiteness premise for an arbitrary plane Keller pair is
not proved. No counterexample to JC2 is asserted.

## 1. Local finiteness constrains the highest derivation symbol

Give polynomial derivations degree equal to coefficient degree minus one.
Suppose delta is locally finite and its highest homogeneous part delta_s
has s>0. Then delta_s is locally nilpotent.

For every homogeneous source f, the homogeneous piece of delta^n f in
degree deg(f)+ns is delta_s^n f. Local finiteness bounds the degrees of
all delta^n f, since they lie in a finite-dimensional space. Hence
that highest component vanishes for all sufficiently large n. This is
local nilpotence of delta_s on homogeneous polynomials, and therefore on
all polynomials. This elementary necessary condition is NOT a sufficiency
theorem for local finiteness of delta.

For a Keller pair with leading forms P_m=a H^p and Q_n=b H^q, the actual
lift delta_(alpha,beta) from lift-and-divergence.md has top candidate

  (ab/c)(alpha*q-beta*p) H^(p+q-1)
                              (H_y partial_x-H_x partial_y).    (1.1)

This is obtained from the full formula for the unique lift, not from
assuming that H itself is a source coordinate. Its derivation degree is
m+n-2. When alpha*q=beta*p it cancels and the lower layers must be kept.
These are exactly the weights suggested by the original leading symmetry.

Suppose H is a product of TWO nonparallel linear forms, both with positive
multiplicity. In suitable linear coordinates H=x^a y^b, a,b>=1. For
K=x^A y^B with A,B>=1, its Hamiltonian X_K={K,-} satisfies

  X_K(x^u y^v)=(A*v-B*u)x^(u+A-1)y^(v+B-1).

Its nth iteration has scalar factors A*v-B*u+j(B-A), j=0,...,n-1.
If A>=B, start from x: every factor -B+j(B-A) is nonzero. If B>A,
start from y: every factor A+j(B-A) is nonzero. Thus X_K is NOT locally
nilpotent. Applying this to K=H^(p+q), equation (1.1) shows:

  if alpha*q!=beta*p and H has two factors, the lift is not locally finite.

This is a conditional obstruction for that leading configuration, not
construction of a polynomial Keller map with that configuration. It cannot
be turned into a contradiction without already proving local finiteness.
It leaves the RESONANT ratio alpha:beta=p:q as the only candidate not
excluded by this first highest-symbol test. Cancellation of (1.1) does
not prove local finiteness of that remaining lift.

## 2. Resonant lifts can still have arbitrarily high polynomial degree

The following are ACTUAL polynomial automorphisms, not a relaxation of
the Keller equations. For integers a,b,c>=2 set

  U=x+y^a,       V=y+U^b,       P=U+V^c,       Q=V.

They are three polynomial shears composed. Their inverse is explicitly

  V=q,       U=p-q^c,       y=q-U^b,       x=U-y^a.

For the unique lift delta P=alpha P, delta Q=beta Q, the exact chain rule gives

  delta U=alpha U+(alpha-c*beta)V^c,
  delta y=beta y+(beta-b*alpha)U^b
                            -b(alpha-c*beta)U^(b-1)V^c,
  delta x=delta U-a*y^(a-1)*delta y.                     (2.1)

If alpha-c*beta!=0, its maximum coefficient degree is

  a*b*(c+1)-1.

The unique largest term occurs in delta x, with nonzero coefficient
ab(alpha-c*beta), and cannot be cancelled by the other displayed terms.
If alpha=c*beta and beta!=0, instead

  delta x=c*beta*x+(c-a)*beta*y^a
                          +a(bc-1)*beta*y^(a-1)*U^b,
  delta y=beta*y+(1-bc)*beta*U^b,

so its maximum coefficient degree is

  a*(b+1)-1.                                            (2.2)

Thus among ALL nonzero weight pairs the smallest degree of a lifted
weighted Euler field is a*(b+1)-1, which is unbounded as a,b grow.
The minimizing pair can be chosen positive, (alpha,beta)=(c,1).
All these lifts are locally finite because the displayed inverse conjugates
them to a weighted Euler field. High coefficient degree is not evidence
against local finiteness. Conversely, searching for a uniformly low-degree
correction to the leading linear symmetry cannot cover even automorphisms.
A degree-dependent annihilator such as the preceding paper's Phi_d is a
different, legitimate target; this example does not refute it.

## 3. A diagonal tangent action and constant divergence are insufficient

Consider the polynomial vector field

  V=x(1-2xy)partial_x+y(1+2xy)partial_y.

It has divergence 2, unique zero (0,0), and linear part the ordinary Euler
field. Uniqueness of its zero follows at once: a zero with xy!=0 would
require simultaneously 2xy=1 and 2xy=-1, and if xy=0 both x,y must vanish.
It also has a polynomial eigenfunction V(xy)=2xy. Nevertheless its highest
homogeneous part gives

  [V^n(x)]_(2n+1)=(-2)^n x^(n+1)y^n,

so the orbit span of x is infinite. There is no local-finiteness conclusion.
The formula follows by iterating the highest part on a monomial: its
coefficient is 2(v-u), which equals -2 on these successive exponents.

This is ONLY a vector-field control. It is not asserted to possess two
algebraically independent polynomial eigenfunctions with constant Jacobian.
Indeed the positive-weight criterion would forbid such a full Keller
realization. It tests an attempted replacement of that missing polynomial
information by divergence, fixed-point count, or tangent weights alone.

## 4. Dimension and signature gates checked on the actual stored control

For the literal three-variable polynomial from the repository, put h=1+xy and

  F1=h^3 z+y^2 h(4+3xy),
  F2=y+3x h^2 z+3xy^2(4+3xy),
  F3=2x-3x^2 y-x^3 z.

Exact polynomial expansion verifies det JF=-2 and the collision

  F(0,0,-1/4)=F(1,-3/2,13/2)=(-1/4,0,0).

It also verifies equivariance for the LINEAR, locally finite source field
x partial_x-y partial_y-2z partial_z and target weights (-2,-1,1).
Thus the all-signature equivariant conclusion cannot be generalized from
TWO variables to arbitrary dimension. This is the same recorded control,
not a new construction or an appeal to an unverified announcement.

The positive-weight local-finiteness criterion in lift-and-divergence.md is
valid in all dimensions. On this actual polynomial control its positive
lift therefore fails local finiteness, since the displayed collision excludes
inversion. This is failure of the CRITERION'S PREMISE, not of its proof.

## 5. The first remaining positive obligation

The literal divergence-free leading lift is ruled out. The repaired fixed-
weight polynomial lift is unique and automatic. Off-resonant weights can
be ruled out by the top symbol in the two-factor branch. Resonant weights
have no universal degree bound independent of input degree, even on actual
automorphisms. Local tangent data are insufficient. None of these steps
proves or disproves local finiteness of the legitimate resonant lift for
an arbitrary plane Keller pair.

The finite scalar-Euler certificate in euler-annihilator-certificate.md is
an alternative exact representation of the same obligation. Its whole
coefficient ideal equals the full inverse-residual ideal, including all
nilpotents. It can be handed to the coefficient lane without claiming
that the torus construction has supplied the missing radical membership.

A new continuation must prove actual finite orbit spans, or a nilpotence
identity for their finite annihilator residuals, from additional use of the
FULL polynomial Keller equations. Repeating the eigenfunction identities,
tangent diagonalization, or a leading-weight match is not such an input.

## Provenance and checks

The polynomial lift and its divergence are established in Regeta's
arXiv:1311.0232v1, Remark 3.1 and Lemma 3.2. The leading-form hypotheses
come from the native coefficient packet at their exact stated scope.
The top-symbol and shear calculations here are written explicitly, with
no imported classification of locally finite derivations. The three-variable
control and its mixed grading are independently checked and credited to
Shaska, arXiv:2607.20210v2, Section 2.1; Theorem 3.4 has a two-variable gate.
No external proof text/code is reused and no novelty claim is made.

check_gm_lift.py supports these equations with exact symbolic identities
and stated fixtures. Its finite iterate checks are not the all-n arguments
in Sections 1 and 3, which are proved above. The author papers have not
received independent mathematical or Lean verification in this run.
