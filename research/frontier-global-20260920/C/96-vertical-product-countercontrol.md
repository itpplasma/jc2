# Crossing total-root braids obstruct the marked vertical product

21 September 2026. FALSIFY / AUTHOR COUNTERCONTROL, pending fresh Luna review.
Scratch only; no repository edits, commit, promotion, or Keller-source claim.
Frozen research pin: `32db1437359d32966123a9499f355d08e10829dc`.

## 1. Exact statement

Let

    f(z)=z^4-2z^2,                 epsilon=1/100,
    h(t)=(-4t^3+4t, 3t^4-2t^2),
    D_+=h(C)+(0,epsilon),          D_-=h(C)-(0,epsilon),
    X=C^2 \ (D_+ union D_-).

Both components are ordinary degree-four graph-duals of type (3,4).
They meet at exactly eight smooth transverse affine nodes and there are
no triple points. Nevertheless, there are positive component meridians
`gamma_+,gamma_- in pi_1(X,(0,0))` with

    [gamma_+,gamma_-] != 1.                                (1)

The simultaneous component-root map sends this commutator to identity
in `B_4 x B_4`, but a global total-root map detects it as nontrivial.
Therefore the actual marked product assertion (P), which places every
D_+ meridian in one direct factor and every D_- meridian in the other,
is false for this literal ordinary vertical-translate example.

This refutes the marked product assertion, not an abstract isomorphism
with unspecified images of component meridians. The argument makes no
claim about the nonvertical sample in torsion/15, whose polynomials
have different linear coefficients.

The same construction works for every real `0<epsilon<1/100`, giving
an infinite family. More generally it works near an isolated simple
critical point of any fixed polynomial, for sufficiently close distinct
vertical shift levels, when the global ordinary/intersection conditions
hold. The explicit quartic alone is enough for the countercontrol.

## 2. Independent verification of the geometric hypotheses

The normalization quotient and puncture polynomial are

    q_(f,t)(z)=z^2+2tz+3t^2-2,
    H_f(t)=f''(t) disc_z(q_(f,t))
          =(12t^2-4) * 8(1-t^2).

Its four roots are distinct. The two cusp parameters are
`t=+-1/sqrt(3)`, and the node has parameters `t=+-1`. Thus each
component is in the literal squarefree-H ordinary family of C/70/C/79.

The only nonzero vertical differences which can place an intrinsic
singularity of one translate on the other are `+-1` and `+-3`:

* At the node abscissa a=0, the normalization parameters are 0,+1,-1,
  with b-values 0,1,1.
* At a cusp parameter t with t^2=1/3, the equation `f'(u)=f'(t)` has
  the double root u=t and the remaining root u=-2t. Their b-values
  are -1/3 and 8/3, with difference 3.

Our difference `2epsilon=1/50` avoids all of these. At any mutual
intersection the normalization parameters t,u satisfy f'(t)=f'(u)
and t!=u. Since both branches are smooth, their tangent directions
`(-1,t)` and `(-1,u)` are different. Hence all mutual intersections
are transverse and smooth on each component.

For an exact independent algebra check, the discriminant in z of

    f(z)-f(t)-f'(t)(z-t)+1/50

is a nonzero rational constant times

    K(t)=67500t^8-135000t^6+90450t^4-25300t^2+2401.

It has degree eight and `gcd(K,K')=1`. No intersection is at an
intrinsic singularity, so these eight normalization parameters give
eight distinct mutual nodes. With two components, triple points are
absent. This verifies the exact hypotheses of the proposed product-
Euler class, including `I=(3)^2-1=8`.

## 3. The global total-root map is the extra invariant

For (a,b) in X define

    p_+(z)=f(z)+az+b-epsilon,
    p_-(z)=f(z)+az+b+epsilon.

Each polynomial is squarefree by the definition of X, and they cannot
have a common root because `p_--p_+=2epsilon!=0`. Consequently

    F_tot:X --> UConf_8(C),
    (a,b) |--> roots[ (f(z)+az+b)^2-epsilon^2 ]             (2)

is defined on the entire complement. It induces a homomorphism from
the actual complement group to B_8.

Forgetting the roots of one colour gives the two usual B_4 root maps.
Forgetting colours is not injective on braid groups: (2) also records
how roots belonging to different component polynomials pass one another.
That additional information detects the commutator below.

## 4. Literal meridians and their local root motions

Restrict to the vertical target line a=0. Its intersections with the
union have b-coordinates

    epsilon, -epsilon, 1+epsilon, 1-epsilon.

The first two intersections are smooth points of their respective
components, corresponding to normalization parameter t=0; the vertical
line is transverse there. Use b=0 as basepoint and remain in `|b|<1/20`.

Put `eta=epsilon/4`. Define gamma_+ by the real segment from 0 to
`epsilon-eta`, a counterclockwise circle of radius eta about epsilon,
and the reverse segment. Define gamma_- by the real segment from 0 to
`-epsilon+eta`, a counterclockwise circle of radius eta about -epsilon,
and the reverse segment. These are positive meridians of D_+ and D_-.
They are genuine loops in X, with common literal target basepoint.

Near z=0 there is an explicit fixed holomorphic Morse coordinate:

    z=psi(w)= i w / sqrt(1+sqrt(1+w^2)),
    f(psi(w))=w^2,        psi'(0)=i/sqrt(2)!=0.

Take the square-root branches with value 1 and sqrt(2) at zero.
This gives a holomorphic embedding on a sufficiently small disc;
the displayed inverse branches show it covers all four small roots
for `|b|<1/20`. In these coordinates the four roots are exactly

    w=+-sqrt(epsilon-b),       w=+-sqrt(-epsilon-b).         (3)

At b=0 they occupy the four points `a,ia,-a,-ia`, where a=sqrt(epsilon).
The positive-colour pair is the horizontal pair; the negative-colour
pair is the vertical pair.

There is no hidden transport of the other colour in the vanishing
arcs. Along the real approach to +epsilon, the horizontal pair shrinks
toward zero while the vertical pair moves out along the imaginary axis.
An ambient isotopy along that approach keeps the horizontal segment
as the vanishing arc. The small circle at its end gives a positive
half twist. Returning along the inverse isotopy gives the half twist
about the horizontal diameter at the common base configuration.
Along the real approach to -epsilon the roles are reversed, giving
the positive half twist about the vertical diameter. Equivalently,
these conclusions follow directly by shrinking the lasso circles in
the exact family (3); no choice of unrelated vanishing paths is made.

The other four roots lie in two disjoint small discs near +sqrt(2)
and -sqrt(2), with two roots in each. They are given by the analytic
outer branches

    z=+-sqrt(1+sqrt(1+xi)),       xi=+-epsilon-b.

In each outer disc their two-point configuration extends over the
whole b-disc, including b=+-epsilon, and remains distinct because
their polynomial values differ by 2epsilon. Their motion on either
lasso is therefore trivial. The four inner roots stay separated from
these discs. Thus the total braids of gamma_+ and gamma_- are the
two crossing-diameter half twists in the inner B_4, with trivial
outer braid factors. In particular their noncommutation in B_4
implies noncommutation in B_8 (extend a four-punctured-disc mapping
class by identity, or forget the outer four strands).

## 5. Exact noncommutation certificate

Number the four inner punctures cyclically 1,2,3,4, starting on the
positive real axis. In the standard band-generator frame, the two
positive diagonal half twists are

    A=sigma_2 sigma_1 sigma_2^-1,
    B=sigma_3 sigma_2 sigma_3^-1.

Their diagonal arcs connect (1,3) and (2,4), respectively. A common
change of braid frame only conjugates both words, and does not change
whether they commute.

Here is a small exact representation certificate, requiring no
faithfulness claim for that representation. Map B_4 to SL_2(Z) by

    sigma_1, sigma_3 |--> U=[[1,1],[0,1]],
    sigma_2         |--> V=[[1,0],[-1,1]].

This is a homomorphism: `UVU=VUV`, and the two distant generators
sigma_1,sigma_3 have the same image and therefore commute. The two
diagonal images and their commutator are

    image(A)=VUV^-1=[[2,1],[-1,0]],
    image(B)=UVU^-1=[[0,1],[-1,2]],
    image([A,B])=[[17,-4],[-4,1]] != identity.              (4)

Thus [A,B]!=1 in B_4. Applying (2) now proves (1).

Separately, the component-root projection of gamma_+ is
`(half twist,1)`, since its lasso bounds a disc in the D_- complement;
the corresponding projection of gamma_- is `(1,half twist)`. Their
commutator consequently belongs to the kernel of the simultaneous
root map to B_4 x B_4. Equation (4) proves that kernel is nontrivial.

## 6. Consequences and limits

In a direct product marked by components, every meridian of D_+
belongs to its first factor and every meridian of D_- to its second.
All such meridians commute. The literal loops above contradict that
conclusion. This is stronger than merely failing to identify a
particular abstract presentation: it directly falsifies marked (P).

The peripheral root-image theorem in the separate frozen packet
`/tmp/astra-product-geometry.md` is compatible with this countercontrol.
It concerns the image in the product quotient. That image can be
exactly the proposed centralizer product even while the actual
complement and peripheral groups retain nontrivial additional braids.
One must not use the quotient to transport arbitrary actual-source
monodromy or retained labels without proving that they kill its kernel.

The nonvertical pair in torsion/15 is not refuted here. If component
polynomials differ by a nonconstant linear term, roots of different
colours can coincide at points outside the component discriminants.
Then (2) is not defined on the whole original complement, and the
crossing-braid certificate does not supply the same obstruction.

This is a target-geometry control, not a polynomial Keller source or
a JC2 counterexample. It invalidates the vertical-translate product
adapter proposed for the Euler consumer, while preserving the
consumer as a theorem under its explicitly stated product hypothesis.

## 7. Reproduction and review targets

Exact algebra and the 2x2 matrix certificate were replayed by

    sage /tmp/astra-vertical-product-control.sage

on 21 September 2026, with exit status 0. The checker computes q,H,K
from the literal f by polynomial division and discriminant; it checks
squarefreeness and the Artin matrix relations independently of the
displayed expected polynomials. It is not a topology verifier.

Fresh independent review should specifically check the whole-domain
total-root map, the common based vanishing paths in (3), the identification
of the two crossing half twists, and that the literal marked product
assertion would force these particular component meridians to commute.
No finite group fingerprint, numerical continuation, or independent
review result is asserted by this author packet.
