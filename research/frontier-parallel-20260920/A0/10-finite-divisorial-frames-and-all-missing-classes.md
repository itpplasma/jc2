# A0-10 — Finite divisorial frames produce all missing-component classes

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**
Authoring route: GPT-6 Astra Pro. Historical novelty: NOVELTY-UNRESOLVED.

Initial live main: `5b3ade6a4c51750fed9e1cf408166b041890559a`.
Pre-write refresh: `6fc18e4edd481a5ef61b878daf2972e51000f8d9`.
The comparison since d98ef466 adds A0-09 and other lanes, but changes no
A0-04/05 source dependency. The current A0 PLAN slice was reread.
A0-09 is frozen at `8270d686bcaae8d32ddaaf26bac929b2f02743df`, blob
`088b84c3d2497c18ab21ae70176ef7128079f476`.

## 0. Claim and change of mechanism

The canonical ramification class of A0-09 is silent on unramified missing
components. A0-07 gives an abstract global missing-curve realization, whose
review retains exceptional-point extension/holonomicity dependencies. This
note supplies a DIFFERENT finite-algebra construction: for each actual
missing component it gives a finite polynomial trace-dual frame, a global
closed quotient one-form, and an independent nonzero polynomial curvature
class. Neither that global D-module realization nor its exceptional-point
extension is used. No missing component is identified with another merely
because they have the same target image.

This removes the global producer and nonvanishing inputs for the displayed
classes, at author-proof level. It does NOT annihilate them. No top-level
A0/C0/E parent is claimed solved.

## 1. Literal source and quantified theorem

For EVERY P,Q in B=C[x,y] with J(P,Q)=1, use

    A=C[P,Q]=C[U,V], K=Frac(A), L=Frac(B), mu=[L:K],
    Cbar=integral closure of A in L,
    X=Spec(Cbar), Y=Spec(A), U_source=Spec(B) open in X.

Let E_1,...,E_s be ALL missing height-one components of X minus U_source.
For E_j let h_j define its irreducible target image, e_j=v_(E_j)(h_j),
and f_j=[C(E_j):C(V(h_j))]. Distinct E_j may have the same h_j. All rings,
valuations, ideal modules and traces below are those of this ONE finite map.

Use D_U,D_V,H,Hsat,Hsat_0,M from A0-09. In particular Hsat is an intersection
INSIDE B and is an additive differential submodule. It is not assumed finite
over A. Every module I_D below, in contrast, is PROVED finite over A.

For any SIGNED integer divisor D=sum_j n_j E_j define the fractional module

    I_D=Gamma(X,O_X(D))
       ={z in L : v_q(z)>=-n(q) for every height-one q of Cbar},
    n(E_j)=n_j, n(q)=0 otherwise,
    I_D^vee={z in L : Tr(z I_D) subset A}.                       (1.1)

These are divisorial/reflexive modules, not powers of a guessed principal
ideal. In particular, for a missing prime ideal p_j,
I_(E_j)=Hom_Cbar(p_j,Cbar)=(Cbar:p_j) inside L, and I_(-E_j)=p_j.

**Theorem DF (finite source frames).** For every D as above:

    I_D and I_D^vee are finite free A-modules of rank mu,
    I_D subset B, I_D^vee subset B,
    I_D I_D^vee subset Cbar^vee subset Hsat.                    (DF1)

Choose any A-basis g_i^D of I_D and its trace-dual basis h_i^D of I_D^vee.
They are actual polynomials. Define

    alpha_D=sum_i h_i^D d(g_i^D) in Omega_B^1,
    d alpha_D=c_D dP wedge dQ,
    c_D=sum_i J(h_i^D,g_i^D) in B.                              (1.2)

The base D=0 has I_0=Cbar. Put

    beta_D=alpha_D-alpha_0,
    z_D=c_D-c_0,
    theta(D)=[beta_D mod Hsat] in H^1_dR(M),
    tau(D)=[z_D] in H^2_dR(Hsat_0).                             (1.3)

**Theorem BC (all-component global classes).** These definitions are valid:
c_D belongs to Hsat_0, beta_D is globally closed modulo Hsat, and the
classes are independent of both chosen bases. The assignments theta,tau
are additive in D. More strongly, beta_(D+D')-beta_D-beta_D' is an
Hsat_0-valued polynomial one-form, so additivity holds before taking
quotient cohomology.

At the completed target divisor, on EACH split factor belonging to E_j,

    alpha_D mod H_e = ((e_j-1)/2-n_j)/e_j * dh_j/h_j,
    beta_D mod H_e  = -n_j/e_j * dh_j/h_j.                      (BC1)

The tangent coefficient is zero in the quotient. There are f_j conjugate
factors; these are not counted as extra global components.

The C-linear maps determined by the component classes are INJECTIVE:

    C^s -> H^1_dR(M),       (lambda_j) |-> sum_j lambda_j theta(E_j),
    C^s -> H^2_dR(Hsat_0),  (lambda_j) |-> sum_j lambda_j tau(E_j). (BC2)

This includes e_j=1 and includes linear combinations with identically ZERO
scalar trace. No A0-07, IC-module theorem, global curve-connection extension,
missing-curve A1 theorem, or finite-generation hypothesis on Hsat is used in
BC2. We claim an injection, not a new proof that either full cohomology space
has dimension exactly s. Its surjectivity would consume the separate global
realization theorem at its actual reviewed scope.

Let w_h(D)=sum_(j:h_j=h) f_j n_j, with irreducible equations fixed up to
nonzero constants. There is the exact global scalar formula

    Tr(beta_D)=-sum_h w_h(D) dh/h.                              (BC3)

Thus the construction simultaneously gives finite polynomial representatives,
individual-branch nonvanishing, and the exact cancellation under scalar trace.

## 2. Proof of the finite-module and source adapters

### 2.1 Coherence and finite local freeness over A

On a normal Noetherian affine scheme, O_X(D) is a coherent rank-one reflexive
sheaf. Its module is exactly the intersection (1.1); its localization at q
is the DVR lattice t^-n(q) Cbar_q. These are standard divisor/reflexive facts,
used for the actual affine X. Coherence makes I_D finite over Cbar and hence
over A. Its generic fibre is L, so its A-rank is mu.

It is also reflexive as an A-module. Indeed I_D is the intersection of its
Cbar height-one localizations in L. Every such height-one prime lies over a
target height-one prime: the finite dominant morphism between the two affine
surfaces preserves dimension of its prime image. Grouping all those primes
above each target h gives

    I_D = intersection_(height h=1) (I_D tensor_A A_(h)).

The grouped localization is the corresponding semilocal fractional ideal.
For a finite torsion-free module over a normal domain, this intersection is
its A-double dual. Thus I_D is A-reflexive. Since A is regular of dimension
two, it is finite locally free. Quillen--Suslin applies and makes it free.
No freeness over Cbar, Cartierness at a missing endpoint, or principal
fractional generator over Cbar is claimed.

Nondegenerate field trace identifies I_D^vee with Hom_A(I_D,A). Extending an
A-linear functional to K proves the identification, since I_D tensor_A K=L.
Hence I_D^vee is finite free of the same rank. These statements concern only
the displayed finite lattices, not the infinite localized source or Hsat.

### 2.2 BOTH frame halves lie in the original polynomial plane

At any source height-one divisor, the original open immersion identifies its
DVR with a retained normalization DVR. It is outside the support of D, so
I_D has integral lattice there. Elements of I_D therefore are regular at
EVERY source divisor, and normality of B gives I_D subset B.

For the dual, complete the target DVR. The actual retained factor is finite
etale; I_D is its integral lattice, so its local trace dual is integral too.
At this factor a global element of I_D^vee therefore has no pole. This applies
to every source divisor, again giving I_D^vee subset B. It is the same
Keller-specific retained-etaleness argument as A0-05, now for every signed D.
It remains valid when I_D neither contains nor is contained in Cbar.

Finally for g in I_D, h in I_D^vee and a in Cbar, ag belongs to I_D.
Thus Tr(gha) lies in A for every a, which says gh belongs to Cbar^vee.
Taking sums proves the product inclusion DF1. No multiplicative closure of
I_D, its dual, Hsat, or Tr(B) is inferred.

## 3. Trace, fractional discriminants, and all signs

Write G_D=(Tr(g_i^D g_j^D)), d_D=det G_D in K*. Its entries and determinant
are allowed to be FRACTIONAL target functions. The same Gram derivative
calculation as A0-09 proves

    Tr(alpha_D)=(1/2)d log(d_D).                               (3.1)

At R=A_(h), I_D is an invertible fractional ideal of the semilocal Dedekind
normalizer S. After completing, on a branch it is t^-n(q) S_q. Multiplication
by t^-n(q) has determinant of h-order -f_q n(q); changing both entries of the
trace pairing therefore gives

    ord_h(d_D/d_0)=-2 sum_(q over h) f_q n(q)=-2 w_h(D).         (3.2)

One can also prove this by a local fractional generator of I_D and the norm
of multiplication. A global principal generator is not used. Smith indices
may have either sign because D is signed.

Since A=C[U,V] is factorial, a rational function with the divisor (3.2) is

    d_D/d_0=C_D product_h h^(-2w_h(D)), C_D in C*.

Taking its logarithmic derivative in (3.1) proves BC3 EXACTLY, not only its
residue version. It covers the trace-blind case w_h(D)=0 for every h.

## 4. Closedness, local residue calculation, and canonicity

Use the original open/completion description from A0-05 and the full local
hull from A0-04. In a split factor h=t^e its integral differential hull is

    H_e=O plus direct_sum_(1<=r<e) F t^r,
    O=k'[[h]], F=k'((h)).                                      (4.1)

For I_D=t^-n S take the O-basis t^(r-n), r=0,...,e-1. Its trace-dual basis
is t^(n-r)/e. The adapted one-form is therefore

    sum_(r=0)^(e-1) (t^(n-r)/e)d(t^(r-n))
      = ((e-1)/2-n)dt/t
      = (((e-1)/2-n)/e)dh/h.                                  (4.2)

This holds for EVERY signed integer n, including n outside 0,...,e-1.
For e=1 it gives -n dh/h, so an unramified missing factor is NOT silent.
The chosen tangent derivation kills t and gives zero tangent coefficient.

The completed global basis and this adapted product basis differ by an
invertible matrix over the completed target coefficient ring. Under a basis
change the difference of the two alpha forms is a sum of terms gh times
regular coefficient one-forms. Here g belongs to I_D and h to I_D^vee;
DF1 puts gh in the codifferent, which lies in H_e on every factor. Derivatives
of formal regular coefficients are regular in the two-direction continuous
connection under consideration. This proves (4.2) modulo the local hull.
We do not use all abstract Kahler differentials of a formal field.

The adapted form is closed. The hull is differential, so d alpha_D belongs
to the local hull at each target height-one prime. Faithful descent then
puts its ORIGINAL polynomial coefficient c_D in Hsat. Equation (3.1) gives
Tr(c_D)=0. This proves existence of the global classes in (1.3).

Under a global basis change the matrix is in GL_mu(A), so its determinant
is constant. The correction is codifferent-valued by DF1 and has trace zero
by (3.1); it is therefore Hsat_0-valued. This proves basis independence.
For additivity, subtract the three formulas (4.2) and the base formula.
The result is zero modulo the local hull at EVERY target divisor, hence is
Hsat-valued globally. Its trace is zero by BC3. Thus the correction is
Hsat_0-valued and its exterior derivative is a boundary in that module.
This proves all additivity assertions, including those for tau.

There is no postponed extension across finite exceptional points: alpha_D
and c_D were defined as global polynomials before local calculation. The
height-one intersection defines membership in the ACTUAL Hsat, including at
those points. No analytic primitive was declared algebraic or polynomial.
This bypass concerns THESE constructed classes, not classification of every
possible cohomology class or a replacement for all of A0-07.

## 5. Independence with scalar cancellation retained

Let beta=sum_j lambda_j beta_(E_j). At a factor belonging to E_k its normal
residue in the ordinary quotient F/O is -lambda_k/e_k, by BC1.

If its global quotient class is exact, there is an element of M with a
source polynomial lift f for which beta-df is Hsat-valued. On that factor,
projection of f to its ordinary Laurent sector commutes with the normal
derivative. The residue of its derivative is zero. An Hsat-valued one-form
also has zero ordinary normal residue. Therefore lambda_k=0. This works for
every k, proving the first injection BC2 without taking total field trace.

For the second injection, suppose sum_j lambda_j z_(E_j) is a de Rham
boundary in Hsat_0. Let rho be its Hsat_0-valued polynomial primitive.
Then beta-rho is a CLOSED polynomial one-form on B. Polynomial Poincare
integration gives f in B with beta-rho=df. The same individual-factor
residue argument gives lambda_k=0 for every k. This proves the second
injection, even if all the grouped scalar residues in BC3 cancel.

This is why the source must be the WHOLE polynomial plane. The existence of
a globally regular logarithmic form on a localization does not provide a
polynomial primitive, and the injection into curvature cohomology can fail
there. The exact control in Section 7 exhibits that failure.

## 6. A single global class detects the entire missing set

Normalize component forms by

    b_j=-e_j beta_(E_j), a_j=-e_j z_(E_j).

Their ordinary residues are one on E_j and zero on every other missing
component; their global classes are independent. In this finite-frame space
A0-09's ramification class is

    [alpha_0 mod Hsat]=sum_j (e_j-1)/(2e_j) [b_j mod Hsat].      (6.1)

Equality follows coefficientwise from (4.2) and the definition of Hsat.
Thus the previously constructed canonical vector is a SPECIFIED vector in
this larger all-component space, not all of it.

Let D_full=sum_j e_j E_j, including unramified e_j=1, and set

    beta_full=alpha_0-alpha_(D_full),
    c_full=c_0-c_(D_full).

This is a global polynomial one-form with residue one on EVERY missing
component in M. It satisfies

    Tr(beta_full)=sum_h m_h dh/h,
    m_h=sum_(j:h_j=h) e_j f_j>0,
    c_full in Hsat_0.                                         (6.2)

If any missing component exists, its class and the class of c_full are
nonzero. No choice of an M1 witness or nonzero coordinate-trace coefficient
is required. M1 may still identify a component; this construction uses its
actual prime rather than a formal substitute.

The recipe is finite: construct the rank-one reflexive ideal for each prime,
regard it as a finite A-module, choose an A-basis and invert its trace Gram
matrix over K. The proof ensures the resulting dual sections descend to B.
For given bases the polynomial degree of c_D is at most
max_i(deg g_i^D+deg h_i^D-2), omitting zero derivative terms. No universal
numerical bound for finding the bases or for their degrees is claimed.

## 7. Exact controls and rejected shortcuts

* Tame module t^-n S: the sum of exponents before division by e is
  e(e-1)/2-en. The dt/t coefficient is (e-1)/2-n, and the dh/h
  coefficient is ((e-1)/2-n)/e. The latter is -1 at (e,n)=(1,1),
  zero at (3,1), and -1/3 at (3,2); the dt/t coefficient at (3,2)
  is -1. Test signs before and after h=t^e. This corrects the contradictory
  wording of this control in the initial version; formula (4.2) is unchanged.
* Polynomial F_m=(x,xy^m+y) is not Keller. The finite divisorial modules
  exist, but their trace duals can have poles along retained ramification.
  At m=2 the explicit dual denominator 1+2xy already violates DF1. One
  must not apply the polynomial curvature injection to that map.
* In the localized Jacobian-one family of A0-09 additionally remove x=1.
  With t=1/x its source is C[t,t^-1,(t-1)^-1,(2t-1)^-1,V], U=t^2-t.
  Both primes t=0 and t=1 over U=0 are missing. The two principal divisorial
  modules give beta_0=-dt/t and beta_1=-dt/(t-1). Each has scalar trace
  -dU/U. Their difference has zero scalar trace but distinct nonzero
  branch residues (-1,+1). It is closed and nonexact on that localized
  source. Its curvature is zero, so the second injection fails exactly
  because the whole-source H^1 is not zero. This is NOT a plane Keller
  counterexample, and the additional inverse generators are explicit.
* P=x+x^2y alone has no supplied Keller mate and cannot enter this finite
  two-coordinate trace-dual construction. Its relative de Rham torsion is
  a different object. Automorphisms have s=0 and no missing classes.
* Global A-freeness does not mean Cbar-principality. Singular non-Cartier
  endpoints, negative coefficients n_j, repeated target images, residue
  degrees f_j>1, and both-polar source valuations are all permitted.
* The tensor sum of a lattice basis and its trace dual is the SAME generic
  separability idempotent for every D. It remains the same in B tensor_A B
  by source flatness. Yet (BC1) changes with D. Therefore differentiating a
  polynomial lift in just one factor cannot define a lift-independent
  annihilator on that balanced tensor. A0-09 identifies the exact defect.

## 8. Finite Luna obligations and first open implication

DF-L1 independently prove coherence and A-reflexivity of I_D; do not replace
it by a principal ideal or assume freeness over Cbar.
DF-L2 verify both polynomial source descents and the product inclusion,
especially for negative D and for retained ramification controls.
BC-L1 check (4.2) for all signed n and e>=1 and prove the basis correction
is codifferent-valued; trace-zero alone is insufficient.
BC-L2 verify the fractional discriminant sign, the f rather than ef weight
in BC3, and the actual rational-function factorization over A.
BC-L3 reconstruct individual-factor independence, including a trace-blind
linear combination and source H^1 in the curvature proof.
BC-L4 check additivity in Hsat_0 and the whole-missing vector D_full.
BC-L5 verify that no A0-07 extension or holonomicity statement is hidden in
the injection; do not promote this to a full-cohomology dimension theorem.

The first remaining A0 implication is an INDEPENDENT restricted-primitive
or source-realization contradiction for one of these explicit c_full or a_j.
Their ordinary polynomial primitives already exist. Finite frames, scalar
trace cancellation, no-point-support statements and H^2(B)=0 do not supply
the needed restriction on primitives. This theorem is a universal producer
and nonvanishing result, not the missing annihilation.

## 9. Primary sources and execution

Primary statements/proofs read in HTML on 20 September 2026:
Stacks 0EBK, rank-one coherent reflexive modules and Weil divisors,
https://stacks.math.columbia.edu/tag/0EBK ;
Stacks 0AVC, finite-module double dual as the height-one intersection,
https://stacks.math.columbia.edu/tag/0AVC ;
Stacks 0AVT, reflexive modules on a regular scheme of dimension <=2 are
finite locally free, https://stacks.math.columbia.edu/tag/0AVT ;
Dicks, arXiv:2112.02272v1, Theorem 6 and proof (Quillen--Suslin),
https://arxiv.org/html/2112.02272v1 .
Trace/codifferent and source-open hypotheses are pinned and proved in A0-09
and its named A0-04/05 inputs. These classical inputs establish the finite
module interfaces, not the new source-class annihilation. Historical novelty
of the finite-frame packaging is unresolved; no original claim is made for
classical divisor theory.

No CAS, repository gate, Lean, or independent review was executed. All
controls above are paper calculations. Only this authorized A0 path is written.
