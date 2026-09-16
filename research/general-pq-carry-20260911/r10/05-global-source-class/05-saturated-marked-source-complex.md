# A saturated marked source complex, with exact nonvanishing obligations

Decision: INVENT A NEW PATH. Status: AUTHOR PROOF of the algebraic theorems
below; universal nonvanishing and unrestricted JC2 remain unproved.

This replaces the unmarked cohomology model tested in 01--04. It does not
claim that defining a cokernel solves its membership problem. The purpose
is to identify exactly which global class a valid residue/duality proof
must separate, and which localization and descent steps are legitimate.

## 1. The complete, finite source presentation

Fix one finite support label for a normalized corner. Let A be its exact
coefficient ring, with only the declared nonzero quantities inverted.
Keep original-plane coefficients, or impose the exact binomial pullback
relations if translated Laurent coefficients are used. Let g be the
vector of ALL allowed coefficients of G. For a fixed F, write

    B g = beta                  (affine coefficient/face marks),
    L_F g = kappa e_source      (every Jacobian coefficient).

All expressions are over A. The target includes every support row, not
just the first or last nonzero rows. In Laurent coordinates u,t, the
contribution of f_(p,i) u^p t^i and g_(q,j) u^q t^j is

    (p*j-i*q) f_(p,i) g_(q,j) u^(p+q-1) t^(i+j-1).

Thus L_F is explicit without division by a leading coefficient. Put

    T = (B; L_F), b = (beta; kappa e_source),
    M_raw = coker_A(T), sigma_raw = [b].                 (1)

### Exact source criterion

For any specialization A -> k to a field, with the prescribed support
label and nonzeros retained,

    sigma_raw tensor k = 0
      iff there exists g in k^N with T_k g = b_k.       (2)

Proof: cokernels commute with base change, and membership in the image is
exactly solvability of the finite linear system. QED.

Over a field, nonvanishing in (2) is equivalent to existence of a row
covector ell such that

    ell T_k = 0, ell b_k != 0.                           (3)

This is finite-dimensional duality, proved by extending a basis of the
image to a basis of the target. It neither produces ell universally nor
justifies replacing a fibrewise rank calculation by a generic rank claim.

The correct H5 two-row functional is a quotient of (3), conditional on the
proved full polar-image restriction. A bottom-moment row alone is not (3):
it need not annihilate the full allowed image. B16's square reconstruction
is an additional graph relation, discussed in section 6.

## 2. Rees transport must have an explicit torus certificate

Let R=A[X,Y]. Suppose a polynomial matrix H and polynomial source b_R
come with diagonal Laurent monomial matrices D_out,D_in satisfying

    H = D_out T D_in^(-1),
    b_R = D_out b                                      (4)

in R[(XY)^(-1)]. This is the required certificate for a proposed two-ended
homogenization. It must be verified for the FULL presentation, including
marks, not assumed from matching leading terms. Any finite matrix admits
such a homogenization after sufficiently large row shifts; useful graded
choices have to preserve the intended support information as well.

Put M_R=coker_R(H) and

    Gamma_(XY)(M_R) = {m : (XY)^N m=0 for some N>=0},
    M_sat = M_R / Gamma_(XY)(M_R).                       (5)

This is degree-zero local cohomology supported on the UNION of the two
Rees boundary divisors. It is not local cohomology of the curve at infinity.
The two should not be identified without another construction.

### Theorem 1: saturated source criterion

Under (4), the following are equivalent:

    (i)  b belongs to Im_A(T);
    (ii) [b_R] is zero in M_sat;
    (iii) (XY)^N b_R belongs to Im_R(H) for some N>=0.
                                                               (6)

Proof. (ii) and (iii) are the definition of (5). If b=Tg, (4) gives
b_R=H D_in g after localization; clearing a sufficiently large power of
XY proves (iii). Conversely, (iii) gives a solution to T v=b over
A[X^+/-1,Y^+/-1] after applying (4). Evaluation X=Y=1 is an A-algebra map,
so it gives an A-valued solution to T g=b. This proof does not require A
to be a field, a domain, or a reduced ring. QED.

Equivalently, the faithful image submodule is

    Im(H):(XY)^infinity,

not merely Im(H). A class nonzero in the raw Rees cokernel but killed on
the torus is not an obstruction to the original complete finite system.
If the intended problem fixes a particular filtered degree, the allowable
degree must also be retained: (6) concerns raw solvability of the full
presentation T, not a stronger, separately imposed homogeneous-degree
condition omitted from T.

### Exact false-obstruction control

Take T=[1], b=1, H=[X], b_R=1. Equation (4) holds with D_out=1 and
D_in=X^(-1). The raw equation has solution 1. Nevertheless

    [1] != 0 in R/(X), but X[1]=0.

A proposed argument using just that unsaturated Rees class would falsely
exclude a solvable raw system. The saturated class is correctly zero.

## 3. Saturation must follow specialization, unless base change is proved

In general

    (M/Gamma_(X)(M)) tensor_A k

is NOT the saturated quotient of M tensor_A k.

### Exact control

Let A=k[a], R=A[X], and M=coker(R -> R^2) for the column (a,X).
There is no X-torsion in M. Indeed, if X(f,g)=h(a,X), then Xa divides
the first equality in the form Xf=ah. Reducing modulo X in k[a,X]
forces h divisible by X, say h=Xh1. Cancellation yields (f,g)=h1(a,X).
The same argument inducts on any power of X.

After a=0, however,

    M tensor_A k = k[X] e1 direct-sum (k[X]/X) e2,

which HAS X-torsion. The source presentation is a legitimate homogenization
of the constant column T=(a,1), using D_out=diag(1,X), D_in=1.

Consequently a universal source-survival proof must either specialize
first and apply (6) in every fibre, or prove the exact flatness/base-change
statement it needs. Generic saturation alone does not settle special
corner fibres. This is an algebraic control, not a purported Keller pair.

## 4. The affine shift prevents an automatic class proportional to kappa

Even if L_F is linear in g, the marks B g=beta need not be homogeneous.
Thus generally

    sigma_raw = [(beta,0)] + kappa[(0,e_source)].        (7)

To identify the actual source class with a pure kappa multiple, it suffices
to construct a marked zero-source baseline g0 such that

    B g0=beta, L_F g0=0.                                (8)

Then subtraction of T g0 removes the first term in (7). A formal power
F^(n/m) is not automatically an allowed plane polynomial baseline.
Without (8), declaring all completion modes homogeneous hides an affine
obstruction rather than proving it.

For an exact control take P=x+y^2 and G=c0+c1*y, with the face mark c1=1.
The mark/Jacobian matrix has columns (0,0) and (1,1), and the source is
(1,kappa). The annihilator (-1,1) pairs to kappa-1, NOT kappa. At kappa=1
there is the actual automorphism mate Q=y. No marked zero-source baseline
exists for this chosen face normalization.

Since kappa is invertible on the Keller locus, calling an arbitrary class
'proportional to kappa' after that localization says nothing by itself.
A substantive result needs the class and its nonzero dual evaluation to
be constructed before that trivial rescaling, with all marks retained.

## 5. Relation to global principal parts and residues

File 01 constructs the fibrewise marked primitive quotient

    H^0(O(D))/(W+k),

as the kernel between marked and ordinary de Rham quotients. Any geometric
identification with (1) must prove that the literal allowed coefficient
image equals W, that EVERY boundary place is represented, and that the
coefficient-field descent is correct. Until then (1), with its exact
coordinate changes, is the faithful global algebraic object.

When such an identification is available, a finite dual covector can be
written as a local meromorphic residue pairing. Files 02 and 03a explain
why its extra poles and jet costs cannot be discarded. Serre duality only
supplies the holomorphic dual of the unmarked principal-parts connecting
class; it does not supply every dual of a marked proper subspace.

## 6. Nonlinear descent is part of the same presentation, not a linear slogan

For the global defect Delta=G^m-Lambda F^n, adjoin its coefficients d_alpha
with the graph equations

    d_alpha = coeff_alpha(G^m-Lambda F^n).              (9)

Retain every declared valuation, support and nonzero condition as polynomial
equations/inequations on this graph. Similarly B16's q-square requires the
literal equations for q and the correct character of its square root.
Replacing q^2 by an independent variable without its graph enlarges the
configuration space.

The full marked solution functor is therefore the fibre of the explicit
coefficient map (Tg, graph relations) over (b,0), on the prescribed open
locus. The additive source class is a necessary obstruction, not a complete
linear substitute for all nonlinear graph conditions. A proof excluding
the LARGER affine linear fibre is sufficient; a solution in that larger
fibre is not automatically a point of the marked graph.

In B16 the residual multiplicative class [S] in k(y)^*/k(y)^{*2} and its
deck character are a concrete extra descent obstruction. This is why all
three calibrations cannot honestly be identified with one ordinary linear
H^1(O) class solely by rewriting their tests as residues.

## 7. Exact remaining universal theorem

A sufficient replacement for both H9 and H10 is:

  For every nontrivial support/corner label supplied by the exact H6
  normalization, and every field-valued F-specialization satisfying its
  retained marks, the saturated source class in (6) is nonzero; or,
  whenever that class vanishes, the associated full marked graph fibre
  is empty by a separately proved descent obstruction.

The stronger first alternative would supply a single additive invariant.
The second permits the B16-type character obstruction when a primitive
exists in a relaxed space. To replace H10 only, restrict this assertion
to the EXACT H9 adapted-collapse locus, keeping that input conditional.

This file proves the object, its source criterion, its localization
criterion, and its falsifiers. It does NOT prove either universal
nonvanishing alternative. No H9/H10 or unrestricted JC2 claim is promoted.
