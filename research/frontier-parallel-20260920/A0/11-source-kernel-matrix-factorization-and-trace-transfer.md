# A0-11 — Source-kernel matrix factorization and exact trace transfer

20 September 2026. **AUTHOR-PROOF; independent Luna review required.**
Authoring route: GPT-6 Astra Pro. Historical novelty: NOVELTY-UNRESOLVED.

Initial main: `5b3ade6a4c51750fed9e1cf408166b041890559a`.
Pre-write main: `48947e49447cb29105fe773a12019eb418d1a1d0`.
The comparison through 517da937 added a scoped Luna review of A0-09; it was
read. That review accepts the finite-frame and local formulas while retaining
the upstream source/saturation hypotheses and the annihilation gap. No review
of A0-10 or this note is claimed. The last comparison adds only D0 work.
A0-10's corrected blob is `c7cd58a30671738a3720a95f5f3284ba5394f649`,
at author correction commit `aad3577d7dd3e2c327c33d96be0a033507a63c0d`.

## 0. Exact new output

A0-10 constructs global polynomial classes from individual missing divisors.
Here the input is instead a FINITE KERNEL in the actual normalization,
computed by divisibility in the ORIGINAL polynomial plane. A square matrix
factorization gives its finite torsion module, both determinant factors, the
ramification-weighted missing-sheet multiplicities, and the very same global
polynomial class. An additional theorem computes exactly which component
classes disappear when the saturated hull is replaced by the scalar trace
kernel. No global D-module extension theorem or singularity classification is
used in these constructions.

This is not a new claim that a determinant being a unit proves JC2. The
proved advance is the finite original-source adapter and the polynomial
cohomology representative attached to it. The independently required
annihilation of that representative remains open.

## 1. Source and finite modules

Fix ANY polynomial Keller pair P,Q in B=C[x,y], J(P,Q)=1, and put

    A=C[P,Q]=C[U,V], K=Frac(A), L=Frac(B), mu=[L:K],
    Cbar=integral closure of A in L,
    X=Spec(Cbar), Spec(B) open in X.

All intersections occur in this one L. For an arbitrary nonzero target
polynomial a in A define

    J_a=Cbar intersect aB = ker(Cbar -> B/aB),
    L_a=a^-1 J_a=B intersect a^-1 Cbar,
    N_a=(B/Cbar)[a]={n in B/Cbar : a n=0}.                     (1.1)

The map in the first formula is the literal source inclusion followed by
reduction modulo a(P,Q). We do NOT assume B/aB finite over A. J_a is an
ideal of Cbar and hence finite; it lies between a Cbar and Cbar.

Let E_j be ALL actual missing height-one components, h_j their irreducible
target images, e_j=v_(E_j)(h_j), and f_j their residue degrees. For each
irreducible target h put

    k_h=ord_h(a),
    m_h=sum_(j:h_j=h) e_j f_j,
    D_a=sum_j v_(E_j)(a) E_j=sum_j e_j k_(h_j) E_j.             (1.2)

Set m_h=0 where no component is missing. The sum m_h counts full completed
field dimensions; it is NOT the number of normalized missing curves.

**Theorem SK.** For every a as above:

    L_a=I_(D_a),  J_a=a I_(D_a),
    J_a and L_a are finite free A-modules of rank mu,
    N_a ~= L_a/Cbar ~= J_a/a Cbar.                             (SK1)

Here I_D is the actual divisorial module of A0-10. Given A-bases g of Cbar
and q of J_a (written as rows), there are polynomial matrices M_a,N_a^mat
of size mu over A such that

    q=g M_a,  a g=q N_a^mat,
    M_a N_a^mat=N_a^mat M_a=a Id.                              (SK2)

The superscript distinguishes the matrix from the module N_a. Put

    r_a=det M_a, b_a=det N_a^mat.

They are nonzero target POLYNOMIALS, well defined up to nonzero constants,
and satisfy

    r_a b_a=a^mu,
    ord_h r_a=(mu-m_h) k_h,
    ord_h b_a=m_h k_h,                                       (SK3)
    Fitt_0(Cbar/J_a)=(r_a), Fitt_0(N_a)=(b_a).                 (SK4)

Thus b_a is obtained by a finite source kernel and a square determinant,
without selecting an anonymous branch or discarding an unramified one.

## 2. Source-faithful proof of the kernel and matrix formulas

### 2.1 Identify all divisorial conditions

A rational element z lies in B exactly when it is regular at all source
height-one divisors, because B is normal. Under the actual open immersion
these are the retained normalization divisors. Therefore the conditions for
z in L_a=B intersect a^-1 Cbar are:

    retained q: v_q(z)>=0,
    missing q:  v_q(z)>=-v_q(a).

The first bound dominates -v_q(a) because a is regular everywhere. At any
missing q not above a factor of a, the second bound is zero. These are
EXACTLY the conditions defining I_(D_a). This proves the first equality of
SK1. It includes every normalization height-one divisor and uses no
assumption about what happens at a chosen endpoint.

The proof of A0-10 makes I_(D_a) finite A-reflexive and hence free on the
regular target surface by Quillen--Suslin. Multiplication by a gives the same
statement for J_a. It does not make either module principal over Cbar.

The map L_a/Cbar -> (B/Cbar)[a] sending z to its class is injective, and is
surjective by the definition of a-torsion. Multiplication by a then identifies
L_a/Cbar with J_a/a Cbar. This proves all of SK1, including finiteness of the
particular torsion truncation of a possibly non-finite module B/Cbar.

Equivalently there is an exact sequence at the first three terms

    0 -> J_a/a Cbar -> Cbar/a Cbar -> B/aB.

The last map is NOT claimed surjective or finite. Replacing this kernel by
reduction of B/Cbar modulo a would give the wrong object.

### 2.2 Actual polynomial matrix factorization

The inclusions a Cbar subset J_a subset Cbar give the two matrices in SK2.
The composition on Cbar is multiplication by a, so M_a N_a^mat=a Id. Over
K, M_a is invertible, hence the reversed product is also a Id; the equality
holds over A because all entries already belong to A. Taking determinants
proves r_a b_a=a^mu with no denominator assumption.

The row ell=q/a is an A-basis of L_a. The identity a g=q N_a^mat becomes

    g=ell N_a^mat.

Thus Cbar/J_a is the cokernel of M_a and L_a/Cbar is the cokernel of
N_a^mat. These are square finite presentations; their zeroth Fitting ideals
are the determinant ideals by the definition of Fitting ideals. This proves
SK4 and shows that both determinant factors have intrinsic meaning.

### 2.3 All completed factors give the exact multiplicities

Localize at R=A_(h), then complete. The actual finite normalizer splits into
its complete DVR factors. A0-05's source-open identity says the source factor
is the integral DVR at a retained prime, and its full fraction field at a
missing prime. Kernel formation commutes with flat base change. Consequently
J_a has completed factor

    a S_q at a retained prime, and S_q at a missing prime.

The completed quotient Cbar/J_a therefore has length
k_h sum_retained e_q f_q=k_h(mu-m_h) over R. The sum of all e_q f_q is mu.
The determinant of an inclusion of full free DVR lattices has exactly that
valuation, by elementary Smith indices. This proves the r_a formula in SK3.
The product r_a b_a=a^mu proves the b_a formula as well. Directly, L_a/Cbar
has a^-1 S_q/S_q at a missing factor and zero at a retained factor; its
length is k_h m_h, giving the same answer.

This argument distinguishes e_q=1 missing factors from retained factors.
It does not use a bound on coordinate pole orders or identify the missing
count with the different. For the original plane, M1's retained-prime
argument ensures m_h<mu, but the existence of that retained prime is not a
new result of the determinant calculation.

## 3. The same finite kernel produces a GLOBAL polynomial class

For any finite free fractional lattice I in the scope of A0-10, denote its
polynomial trace-frame form by alpha_I. Its coefficients and its dual frame
lie in B by that theorem. Set

    beta_a=alpha_Cbar-alpha_(L_a),
    d beta_a=c_a dP wedge dQ.                                  (3.1)

Write Hsat,Hsat_0,M=B/Hsat as in A0-09/10. Then

    c_a in Hsat_0,
    [beta_a] in H^1_dR(M), [c_a] in H^2_dR(Hsat_0),
    Tr(beta_a)=d log(b_a).                                    (SK5)

At each split factor of a missing E_j the ordinary normal residue of beta_a
is k_(h_j), and the tangent coefficient is zero modulo the local hull. Hence
if some missing component lies above a factor of a, BOTH classes in SK5 are
nonzero. The coefficients k are nonnegative, so the full scalar trace also
has a nonzero residue somewhere in this case.

### Proof of the exact global trace identity

Let d_0 and d_L be the trace Gram determinants in the bases g and ell. Since
ell=g M_a/a, their determinant ratio is

    d_L/d_0=r_a^2/a^(2mu)=b_a^-2.

Taking half of the logarithmic derivative, with the source trace-frame
identity of A0-09, gives SK5 including its sign. It is the trace of the SAME
polynomial beta_a, not a separately chosen logarithmic form on the target.

Closedness and nonvanishing follow from A0-10 applied to D_a. Explicitly its
local formula gives beta_a=k_h dh/h on a missing factor, and zero on retained
ones. A normal derivative has zero ordinary residue. If [c_a] had a primitive
with coefficients in Hsat_0, subtracting that primitive from beta_a would be
a closed polynomial form on B and hence df for f in B; the normal residue
calculation contradicts this. An arbitrary B-valued primitive already exists:
it is beta_a itself. No annihilation is inferred from that ordinary primitive.

If a is a reduced equation of the COMPLETE nonproper divisor, D_a contains
e_j E_j for every missing component. Then beta_a is exactly the all-missing
class of A0-10, obtained here from a finite source kernel. If a intersects a
missing target component only at isolated points but does not contain it,
that component contributes NOTHING to b_a. The theorem concerns height-one
missing branches, not the transverse point-defect beta of other packets.

## 4. All powers: exact reflexive formula, not ordinary-power saturation

For every integer n>=1,

    J_(a^n)=(J_a^n)^(**_Cbar),
    L_(a^n)=I_(n D_a),
    (b_(a^n))=(b_a^n), (r_(a^n))=(r_a^n).                      (SK6)

In the first formula the double dual is over the NORMALIZER Cbar and J_a^n
is the ordinary product ideal. The equality does NOT assert that ordinary
powers themselves are reflexive. It holds because both reflexive modules
have the same DVR exponents: n v_q(a) at retained primes and zero at missing
primes. The remaining statements follow from SK1 and the determinant
valuations. Since these determinants are polynomials, equality of all
height-one orders gives equality of their principal ideals over A.

Moreover the constructed cohomology classes satisfy

    [beta_(a^n)]=n[beta_a], [c_(a^n)]=n[c_a].                   (SK7)

Indeed D_(a^n)=nD_a and A0-10 proves additivity with an Hsat_0-valued correction.
Thus taking more powers supplies coherent finite source modules but no new
independent cohomology directions. This explicitly blocks a hidden claim
that arbitrarily many target moments automatically create arbitrarily many
independent annihilation conditions.

## 5. Exact loss under transfer to the scalar trace kernel

Let

    K0=ker(Tr:B->K).

It is a differential A-submodule, and Hsat_0 subset K0. Let V be the
s-dimensional subspace of H^2_dR(Hsat_0) spanned by the independent A0-10
classes tau_j=[c_(E_j)-c_0]. Let r be the number of DISTINCT target images
of all the missing E_j. Then the induced map on this subspace has kernel

    ker(V -> H^2_dR(K0))
      ={sum_j lambda_j tau_j :
          sum_(j:h_j=h) f_j lambda_j=0 for EVERY target image h}. (TK)

In particular its rank is r and its kernel dimension is s-r. This is a
statement only about the displayed finite-dimensional subspace. It neither
computes the entire H^2(K0) nor imports the C0 intersection-module theorem.

### Proof

For beta=sum_j lambda_j (alpha_(E_j)-alpha_0), A0-10 gives the exact identity

    Tr(beta)=-sum_h w_h dh/h,
    w_h=sum_(j:h_j=h) f_j lambda_j.

If every w_h is zero, both coefficients of beta belong to K0 and d beta is
the specified linear combination of the c coefficients. Thus this curvature
class becomes exact in K0, though it is generally NONZERO in Hsat_0 by A0-10.

Conversely, if that curvature class becomes exact in K0, choose its K0-valued
polynomial primitive rho. Then beta-rho is a closed polynomial one-form on
the original plane, hence df for f in B. Taking trace gives

    -sum_h w_h dh/h=d Tr(f).

Residue at each target h gives w_h=0. This proves TK in both directions.
The matrix grouping the s columns by target image, with nonzero coefficients
f_j, has one independent row for each of the r images. Its rank is r.

Thus scalar trace forgets precisely these s-r combinations in the constructed
class space, not every missing-component class. A trace-blind combination is
not a vanishing source class. Replacing Hsat_0 by K0 silently loses exactly
this part of the new obstruction.

## 6. Finite source specification and controls

For exact computable coefficient data, suppose a finite presentation of the
actual normalizer and its verified source embedding are supplied as

    Cbar=C[Z_1,...,Z_N]/I, Z_i |-> g_i(x,y).

The preimage ideal defining J_a is exactly

    (Z_i-g_i(x,y), a(P(x,y),Q(x,y))) intersect C[Z_1,...,Z_N],

modulo I. Elimination therefore specifies a finite source-side computation.
It does not use a synthetic normalization or assume the normalizer was
computed from an unspecified hypothetical source. After giving A-module
bases, the two identities q=gM and ag=qN and both products MN=NM=aId are
finite exact certificate targets. The proof supplies applicability of these
identities; no implementation, degree cap or execution is claimed here.

Controls:

1. For F_2=(x,y+xy^2), use the ACTUAL normalizer
   Cbar=C[u,v,w]/(w^2+w-uv), w=xy. With a=u,

       J_u=A u + A w, g=(1,w), q=(u,w),
       M=diag(u,1), N=diag(1,u), r_u=b_u=u.

   The missing branch has e=f=1. Thus this finite-kernel detector sees it
   even though its local ramification class of A0-09 is zero. In source
   coordinates the trace-frame difference is

       beta_u=y dx/(1+2xy), Tr(beta_u)=du/u.

   This is NOT polynomial on the source: the Jacobian 1+2xy is nonconstant.
   The matrix calculation is a non-Keller compatibility control, not a
   counterexample to the polynomial theorem.
2. For all F_m=(x,xy^m+y), at the target DVR u=0 the retained field dimension
   is 1 and the missing field dimension is m-1. Hence ord_u(r_u)=1 and
   ord_u(b_u)=m-1. This is a local determinant calculation only unless a
   full normalizer presentation is supplied. It is not a claim that J=1.
3. Automorphisms: Cbar=B, J_a=aB, L_a=B, mu=1. Then r_a=a and b_a is a
   nonzero constant; N_a=0 and the constructed classes vanish.
4. The localized exact-Keller controls require their full inverse-generating
   source algebra in (1.1). Their nonzero H^1 does not support the curvature
   nonvanishing argument. P=x+x^2y alone supplies no two-coordinate Keller
   extension and cannot enter this construction at that P-only scope.
5. Two distinct missing components with the same target h give a trace-blind
   vector f_2 tau_1-f_1 tau_2. It is nonzero in H^2(Hsat_0) but zero after
   transfer to H^2(K0), by the explicit primitive in the proof of TK. This
   is an exact conditional source identity, not a constructed Keller example.
6. At a node, cusp or non-Cartier endpoint, no decomposition into global
   branch idempotents was used. The source kernel and its reflexive powers
   keep the actual scheme structure. Ordinary powers must not replace SK6.

## 7. Dependency effect, Luna obligations, and the remaining gap

The producer of the all-missing global polynomial class is now a finite
source kernel, its trace-dual frames, and a square matrix factorization.
This removes the need to FIRST classify every missing divisor or solve the
A0-07 exceptional-point extension merely to construct this class. The actual
source normalizer and polynomial codifferent adapter remain explicit inputs.
The result does not make the infinite Hsat or B/Cbar finite over A.

SK-L1 check the literal kernel and divisorial equality, including mixed support
of a and isolated intersections which contribute no height-one term.
SK-L2 verify both free presentations, matrix orientations, Fitting ideals and
all e,f multiplicities after the ACTUAL open-source completion.
SK-L3 check the Gram-determinant ratio and the sign in Tr(beta_a)=d log(b_a).
SK-L4 check the Cbar-reflexive power, not an ordinary-power assertion, and the
class additivity for all n.
TK-L1 independently prove both directions of TK; preserve same-image branches
and distinguish Hsat_0 from K0.
CTRL-L1 replay the explicit F_2 matrices, nonpolynomial beta and actual trace.

The first unsupported implication is still an independent theorem forcing
c_a to have an Hsat_0-valued polynomial primitive when b_a is nonconstant,
or an independent contradiction for the source-kernel matrix factorization.
SK1--SK7 produce and measure that obstruction; they do not annihilate it.
No A0, C0, or E parent is marked complete.

Primary literature: Stacks 07Z6, Lemma 15.8.2, Definition 15.8.3 and Lemma
15.8.4 were read in official HTML on 20 September 2026,
https://stacks.math.columbia.edu/tag/07Z6 . Only the presentation definition,
basis independence and base-change of finite Fitting ideals are imported.
The divisor/reflexive interfaces are the checked Stacks 0EBK/0AVC/0AVT inputs
of A0-10; all source-kernel and trace-class formulas are proved above.

No CAS, repository gate, Lean or independent review was executed for this
note. Only the authorized A0 directory is written; shared updates are for
coordinator integration after fresh review.
