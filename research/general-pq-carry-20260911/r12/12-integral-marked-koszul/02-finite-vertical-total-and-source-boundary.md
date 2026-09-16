# A finite vertical marked complex and its exact Koszul totalization

Date: 2026-09-16. Status: **AUTHOR PROOF, independent review pending**.
This file defines every differential and the lifted total source. It also
proves an obstruction to the proposed closure mechanism: that lifted source
is an explicit boundary on the full incidence. This does NOT refute H9/H10;
it refutes claiming nonvanishing merely from the totalization.

## 1. Finite denominator data, not the entire ambient local cohomology

Use the literal ring A, P, M, F, D, and full mark map B:M->N of note 01.
For the complete homogeneous-numerator assertion use its unit-corner and
smoothness hypotheses. Write d in N for the affine mark vector.

Choose a monic polynomial s(T) in A[T] of degree ell>=1 and an integer k>=1.
Let f=s(P)^k and set nG=n+k*ell*m. Define the finite free numerator and target
rectangles

    G=A{ x^i y^j : 0<=i<=nG U, 0<=j<=nG V },
    H=A{ x^i y^j : 0<=i<=(m+nG)U-1, 0<=j<=(m+nG)V-1 }.

All products fM and fF fit these envelopes. Let DG=J(P,-):G->H. Let

    C_G:A^(rG+1)->G, C_G(c)=sum_(j=0)^rG c_j P^j,
    rG=floor(nG/m).

Under note 01's hypotheses this is the **entire** kernel of DG over A and
every A-algebra, not merely a fibrewise constant-space guess. The leading
monomial of f has a unit coefficient, so multiplication by f is injective
on A[x,y] and stays so after arbitrary base change. Also Df=0.

This is a finite model for the specified denominator s(P)^k. It is not
claimed to encode all denominator places and orders in one finite A[P]-module.
R10-11/06 proves why that stronger ambient assertion can fail. Polynomial
descent itself is still enforced exactly by the literal q variables; the
chosen denominator is comparison data, not a replacement for that condition.

## 2. The three-term finite marked vertical complex

Use cohomological degrees -1,0,1 and define

    V^(-1)=M direct-sum A^(rG+1),
    V^0=G direct-sum F direct-sum N,
    V^1=H,

    d_-1(q,c)=(f q+C_G c, -Dq, -Bq),
    d_0(g,b,n)=DG g+f b.                               (18)

Every entry is a polynomial coefficient-matrix entry in the stated finite
rectangles. There are no nonzero terms outside these degrees. Directly,

    d_0 d_-1(q,c)=DG(fq)+DG(C_Gc)-fDq=0.                 (19)

Here the first and last terms cancel because Df=0; DG C_G=0 is the actual
power identity. Thus d^2=0 over any A-algebra.

For a prescribed numerator g with DGg=f*kappa*1, set

    z_g=(g,-kappa e,-d) in V^0.                         (20)

It is a cycle. Its boundary criterion is **exactly**

    z_g in im d_-1
       iff exists q,c with
              g=fq+C_Gc, Dq=kappa e, Bq=d.              (21)

Thus a rational primitive g/f must descend to a literally supported marked
polynomial q after an allowed bounded horizontal correction C_Gc/f.
Neither arbitrary A(P)-coefficients nor independent component selectors were
adjoined. Complete homogeneous marked variations q0 with Dq0=Bq0=0 change
the numerator by fq0, a boundary. A change of the prescribed numerator by
C_Gc is also a boundary. Nonlinear marks must still be tested; not every
Jacobian-homogeneous variation is a symmetry of those marks.

The module presentation

    Evert=coker(d_-1:V^-1->V^0)

commutes with arbitrary base change. The source vanishing test (21) can
therefore be performed after any base change without losing nilpotents.
The cycle condition d0 z_g=0 is retained separately as its full coefficient
equations. We do **not** assert that H^0(V), which involves a kernel, commutes
with arbitrary nonflat base change. Using a finite free complex does not by
itself prove that stronger claim.

On a field fibre this compares directly with the bounded part of
B[1/s(P)]/(B+k(P)); equation (21) supplies the exact bounded support and affine
mark correction missing from the unbounded ordinary de Rham quotient. Over
nonreduced A the polynomial presentation (18)-(21), not a fictitious field
A(P), is the definition.

## 3. Coupling to complete nonlinear incidence

Let R=A[kappa,q,c,g,b_aux] be the literal polynomial coefficient ring. Take
the full polynomial row list containing

    r_G = g-fq-C_Gc,
    r_F = Dq-kappa e,
    r_N = Bq-d,                                         (22)

together with every nonlinear original/source/contact/endpoint/deck equation
from the record. Equation (22) does not project or forget q. Its numerator
part is a graph extension. One may normalize c=0 to make this graph extension
unique; keeping c as a free horizontal auxiliary gives a polynomial-affine
extension over the original incidence, not a different existence test.

For all these rows r_i let K have exterior generators e_i of cohomological
degree -1, with d_K e_i=r_i. This is (13) written in cohomological degrees.
Extend V to R and define

    Tot^n = direct-sum_(p+q=n) V^p tensor_R K^q,
    d(v tensor omega)=d_Vv tensor omega+(-1)^p v tensor d_Komega,
                         v in V^p.                     (23)

This is a finite complex of finite free R-modules. The two mixed contributions
in d^2 have coefficients (-1)^p and (-1)^(p+1); they cancel, while d_V^2 and
d_K^2 vanish by (19) and the exterior calculation. Thus d^2=0 **before** imposing
the incidence equations. No curvature is left implicit. Termwise base change
commutes with (23); arbitrary base change of its homology is not asserted.

## 4. A full, explicit total source and its nullhomotopy

Let v_i be the standard basis vectors of V^0 and let e_i denote the Koszul
generators for the corresponding three blocks (22). In R,

    z_g - d_V(q,c) = sum_i r_i v_i.                     (24)

Define the degree-zero total element

    Z = z_g tensor 1 + sum_i (d_V v_i) tensor e_i.        (25)

It is a cycle. Indeed d_V z_g=sum r_i d_Vv_i by (24), and the differential
of (d_Vv_i) tensor e_i is -r_i d_Vv_i, because d_Vv_i has degree 1. These
terms cancel exactly, not merely modulo the incidence ideal.

More importantly, define a degree-minus-one element

    U=(q,c) tensor 1+sum_i v_i tensor e_i.

Then the explicit total differential gives

    d U = d_V(q,c)+sum_i r_i v_i+sum_i d_Vv_i tensor e_i
        = Z.                                           (26)

Therefore the most direct three-layer lifted source is an **explicit
boundary**. Extra nonlinear Koszul generators do not invalidate (26).
The identity survives every base change and includes the complete marks.
It is not a nonvanishing theorem and cannot become one by naming the
resulting group hypercohomology.

The simpler raw marked version makes the same point. Put C^-1=M,
C^0=F direct-sum N, d_C=T=(D,B), beta=(kappa e,d), and let e_i be Koszul
generators for r=Tq-beta. In C tensor K,

    d(q tensor 1 - sum_i n_i tensor e_i)=beta tensor 1.   (27)

This identity holds for an arbitrary matrix T and any additional incidence
equations, with no regular-sequence or reducedness premise.

Equations (26)-(27) block exactly the inference that attaching nonlinear
Koszul relations to the existing additive source automatically makes that
same source survive. They do **not** rule out a genuinely different secondary
class with a proved separation property. Such a class needs a separate
nonzero evaluation theorem and cannot be inferred from d^2=0.

## 5. What a genuine terminal certificate would look like

For a fixed full finite record with equation list f_i in R0, the following
are equivalent by elementary localization, without passing to closed points:

    (R0/(f_i))[1/kappa]=0,
    kappa^N=sum_i g_i f_i for some finite N>=0 and g_i in R0.       (28)

A certificate yields a contraction of the localized incidence Koszul DGA:
with v=sum_i kappa^(-N)g_i e_i one has dv=1, so

    h(omega)=v wedge omega,
    dh+hd=1.                                            (29)

Conversely a nullhomotopy of the unit in degree zero gives an expression of
1 in the localized ideal and hence (28) after clearing powers of kappa.
This does not prove that the g_i exist. On the split stratum note 01 transports
(28) to the much smaller ideal in its equation (11), with the same literal
nonlinear information.

For H9 and H10 jointly, (28) must be produced uniformly for **every** actual
full-source/contact and adapted-collapse record, with a proof that the chosen
record list covers the reviewed route. There is no such uniform certificate
in this packet. A contraction for the finite calibration does not meet that
quantifier, and (26) is not a substitute for (28).

## 6. Checks

`check_integral_marked_koszul.py` independently expands the vertical matrix
square for s(P)=P-lambda, k=1 on finite exact rectangles; checks every adjacent
Koszul and total differential product; checks the graph Euler contraction on
100 monomial/exterior inputs; and tests the raw nullhomotopy. The file also
checks polynomial chain rules, deck characters, nilpotent graph residuals,
and a nonflat specialization of the all-ring split. The all-parameter proofs
are the algebraic identities above, not the number of tests.

Standard total/cone sign conventions were cross-checked against Stacks tags
0621 and 09K9. The vertical differential (18), total lift (25), and boundary
(26) are explicitly specified here rather than delegated to an unnamed
geometric cover or spectral sequence.
