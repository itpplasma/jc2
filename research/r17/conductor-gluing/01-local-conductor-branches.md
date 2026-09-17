# Actual finite collisions and the completed inverse-sheet gluing model

Status: AUTHOR-PROOF. Independent review pending. This note identifies
actual source branch data and does not declare their existence impossible.
Checker: `verify.py`, resultant, formal-sheet and conductor checks.

## 1. A polynomial collision equation, without discarded diagonal roots

In a legal monic direction set

    DP(x,y,z)=(P(x,z)-P(x,y))/(z-y),
    DQ(x,y,z)=(Q(x,z)-Q(x,y))/(z-y).

Both are polynomials. DP is monic of degree d-1 in z. For d=1 use the
empty-product convention H=1. For d>1 there is an exact identity

    BOXED: H(x,y)=Res_z(DP,DQ).                                (1)

To prove it, work first over the generic splitting field of P(x,Y)-p.
If y=y_i is one root, the resultant is

    product_(j!=i) (Q(x,y_j)-Q(x,y_i))/(y_j-y_i)
      = R_V(x,p,Q(x,y_i))/P_y(x,y_i).

Both sides extend polynomially, the right side by note 05. Equality on
the dense generic locus proves equality everywhere. This avoids division
by P_y at a selected ramified special point.

For actual Keller input, (P_y,Q_y)=A. At a closed point (a,b), the
resultant vanishes exactly when DP(a,b,z),DQ(a,b,z) have a common finite
root c; monicity of DP precludes a root escaping to infinity. A common
root c=b would force P_y(a,b)=Q_y(a,b)=0, which Keller forbids. Thus

    H(a,b)=0
      <=> exists c!=b with P(a,c)=P(a,b), Q(a,c)=Q(a,b).          (2)

These are literal finite points of the original source with the SAME x.
This is stronger than an abstract decorated conductor graph, but does not
identify any missing end of the original Keller map.

The affine collision scheme C=Spec C[x,y,z]/(DP,DQ) has z-y invertible:
a maximal ideal containing z-y would violate (P_y,Q_y)=A, so the ideal
(DP,DQ,z-y) is the unit ideal. Its projection to (x,y) is finite, since
DP is monic, and has set-theoretic image H=0. No unwarranted assertion
about a reduced elimination ideal is needed.

## 2. Localizing at a conductor prime: geometric branches matter

Let eta be a height-one prime of B meeting the conductor. The ring
A tensor_B B_eta is a finite semilocal one-dimensional normal ring. Its
localizations at maximal ideals q_i are DVRs A_(q_i); choose parameters
t_i there. This semilocal ring is not in general their direct product.
After completion it is a product of complete DVRs, and after a suitable
separable residue-field extension its geometric branches split further.

One must NOT assume that the number of primes q_i equals the number of
geometric branches. A single prime can have residue degree greater than
one and split into multiple branches geometrically. Formula (10) in note
05 retains precisely these residue degrees.

The residues of x,P,Q on every branch are the images of the same elements
of k(eta). On split branches their y-residues solve both

    P(x_bar,Y)=P_bar,             Q(x_bar,Y)=Q_bar.

Distinct geometric sheets have distinct y-residues: together with equal
x these would otherwise be the same finite source point, where the
normalization has only its one smooth local germ. The transverse jets
need not agree merely because their residue data agree.

## 3. Full Keller local model, retaining every jet

At a closed b in Spec B let a_1,...,a_m be its distinct normalization
preimages. Write target local parameters u=P-P(b), v=Q-Q(b), and
T=C[[u,v]]. Since J=kappa at every a_i, the formal inverse function
construction gives

    completed A_(a_i)=T,
    x=f_i(u,v),             y=g_i(u,v),
    df_i wedge dg_i=kappa^(-1) du wedge dv.                    (3)

Translate X by x(b). The completed hypersurface ring is, up to a unit
in its defining equation,

    completed B_b = T[[X]]/( product_i (X-f_i) )
                 subset product_i T,                         (4)

where x maps to (f_i) and u,v map diagonally. Here the f_i are distinct
formal series. A justification retaining finiteness: B is quasi-finite
over the target near b because its finite surjective normalization is;
its completion is finite over T. The injection into the product of
completed normalizations follows from flat completion. In T[[X]] its
kernel is the intersection of the distinct principal prime ideals
(X-f_i), hence their product. This is also the Weierstrass local factor
of the original relation, not a replacement global hypersurface.

The conductor in branch i is exactly

    product_(j!=i)(f_i-f_j) * T.                               (5)

Indeed interpolation of a tuple supported only in component i requires
divisibility by that product; conversely the product of the other
linear factors gives all such supported tuples. Equivalently apply
note 05 to the split monogenic T-order, whose normalization trace-dual
is product_i T. Formula (5) agrees with R_X=kappa H up to a local unit.
It retains contact orders, unlike just identifying branch values.

## 4. Full local symplecticity is compatible with gluing

NEGATIVE-CONTROL. For every n>=1 and a!=0 take two formal source germs
with inverse sheets

    f_1=u,        g_1=v,
    f_2=u+v^n,    g_2=v+a.

Both satisfy df_i wedge dg_i=du wedge dv. At v=0 their x-values agree
but y-values differ by a. The ring (4) is nonnormal; (5) gives conductor
v^n on both branches. For two branches the exact gluing condition is

    (b_1,b_2) belongs to completed B
      <=> b_1-b_2 is divisible by v^n.

In particular equal residues alone are insufficient if n>1. There is
no ramification of either normalization sheet over the target, and the
normalization over B is unramified. This is a local two-germ control,
not a global polynomial Keller map on one affine plane. The stronger
connected principal-open control in note 03 realizes finite gluing
with the full rational Keller identity in one original rational field.

## 5. What Attack A now requires

The exact local geometry is gluing of symplectic inverse sheets with
identical (x,P,Q)-values and different y-values. Their conductor orders
are the orders of differences f_i-f_j. Equations (1)-(5) do not exclude
this geometry. To close JC2 one must prevent its realization by one
polynomial pair on the ENTIRE A2, not infer a local critical point from
the equality of two inverse-sheet x-values. The latter inference is
refuted by section 4 and note 03.

Terminal: OPEN.
