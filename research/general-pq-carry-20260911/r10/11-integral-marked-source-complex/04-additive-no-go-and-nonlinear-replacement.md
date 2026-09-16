# Additive no-go theorems and the nonlinear marked replacement

2026-09-15. Decision: PIVOT where a purely additive quotient loses descent.
Status: AUTHOR PROOF of the specific no-go statements and constructions.
No theorem that ALL possible universal classes are impossible is claimed.
Universal H9/H10 nonvanishing remains an additional obligation.

## 1. Affine source factorization has an exact obstruction

By 01, [beta_kappa] is divisible by kappa precisely when the fixed affine
marks admit a zero-source marked lift. This premise can fail in a literal
plane problem, not just in an abstract matrix.

Take P=x, M=span_C{1,y}, and fix the mark [y]Q=1. In constant/Jacobian and
mark coordinates the only nonzero column is (1,1), while beta=(kappa,1).
The quotient functional is (r,s)->r-s, so the source class is kappa-1.
It is NOT divisible by kappa, and the permitted polynomial Q=y is a
Keller mate at kappa=1. This refutes the unrestricted rule that a marked
source class is automatically kappa times a canonical constant class.
These are not nontrivial H6 corner data; that scope restriction is explicit.

## 2. A finite family of linear square tests cannot work

Let V_d=C[y]_(degree<=2d). The C-linear span of the squares q(y)^2 with
deg q<=d is all of V_d.

Proof. For every 0<=k<=2d choose 0<=a,b<=d with a+b=k. Polarization gives

    y^k=((y^a+y^b)^2-(y^a-y^b)^2)/4.                       (1)

Thus every monomial belongs to the span. QED.

Consequently, if a C-linear map L:V_d->W vanishes on every allowed square,
it vanishes everywhere. The same holds for any finite or infinite family
of such linear tests. It cannot reject the nonsquare 1+4y while accepting
all squares. Degree/leading-coefficient refinements must be kept as actual
extra data rather than supposed to follow from an additive quotient.

This is a PRECISE restriction, not a blanket impossibility assertion: a
matrix or class whose coefficients depend NONLINEARLY on the candidate,
or a nonlinear incidence complex retaining q itself, is not covered by
this no-go theorem. The raw plane Jacobian map with fixed P is linear in Q;
a later B16 reduction replacing q by q^2 cannot erase that quadratic graph
and still be a faithful additive coefficient obstruction.

## 3. The B16 deck-square control makes the lost information concrete

On the actual quadratic cover y=(z^2-1)/4, the polynomial 1+4y becomes z^2.
It is not a square in C(y), since its simple root has odd valuation. Its
upstairs square root z is ODD. The B16 reconstruction requires an EVEN
root C(y(z)), not merely an upstairs square.

For f in C(y)^*, if f=a(z)^2, then a(-z)=+a(z) or -a(z), because
(a(-z)-a(z))(a(-z)+a(z))=0 in a field. In the even case a belongs to C(y).
In the odd case a=z*b(y), and f=(1+4y)b(y)^2. This proves exactly the
character ambiguity. It is not an ordinary additive de Rham obstruction.

A faithful polynomial replacement is explicit. Write

    S(y)=sum_(k=0)^(2d) s_k y^k,
    C(y)=sum_(i=0)^d c_i y^i,
    s_k-sum_(i+j=k)c_i*c_j=0  for EVERY k.                 (2)

Keep all zero-leading strata unless the actual source degree forbids them.
On the cover transport C by y=(z^2-1)/4, which automatically enforces the
even character. Adjoining an arbitrary root a(z) and omitting its odd
coefficients is not equivalent to (2).

## 4. Ordinary global duals can miss genuine module obstructions

Over A=C[a], let T=[a] and beta=1. Then E=coker T=A/(a), and beta is
nonzero, but Hom_A(E,A)=0: an A-linear value annihilated by a must be zero.
The short free resolution instead gives

    Ext^1_A(A/(a),A)=A/(a).                               (3)

This is computed by applying Hom(-,A) to A --a--> A. Thus the two-term
PERFECT complex remembers information that its ordinary degree-zero dual
annihilator misses. Equation (3) is a control, not an assertion of a
canonical unit-valued Ext pairing for every source class.

Even a nonzero finite-module SECTION need not survive on any field fibre:
for E=C[a]/(a^2), the section [a] is nonzero but maps to zero at a=0 and
all other fibres have E=0. Conversely E=C[a]/(a), section [1], vanishes on
every a!=0 fibre but not at a=0. These distinguish family nonzero,
special-fibre nonzero and everywhere nonzero.

Over A=C[eps]/(eps^2), the system eps*g=kappa has no geometric solution
with kappa!=0, but a global linear dual annihilating eps has coefficient
in (eps), so cannot evaluate to a unit times kappa. The exact nonlinear
certificate is

    kappa^2=-(kappa+eps*g)(eps*g-kappa)+g^2*eps^2.           (4)

This is why a finite-stratum adjoint or a polynomial certificate is needed.
R10-09 is constructing the complete rank-stratum adjoint family; this lane
does not duplicate that construction or assume it proves H10.

## 5. The complete nonlinear integral marked complex

Use the literal coefficient ring and variables of 01. Let R0 be the finite
polynomial coefficient ring containing P,Q, every chart/contact auxiliary,
all required inverse variables and kappa. Let f_1,...,f_s be the COMPLETE
list of equations:

- all source/face/endpoint marks, with their actual affine constants;
- every coefficient of J(P,Q)-kappa, not just selected source rows;
- all exact auxiliary graph definitions (powers, defects, squares, chart
  reconstructions), including (2) where B16 uses it;
- every retained nonlinear H9 incidence relation on these SAME variables;
- all product-one equations for explicitly required nonzero scalars.

Define the finite free differential graded algebra

    K_inc = (exterior_(R0)(e_1,...,e_s), d),
    d e_j=f_j,  d graded-Leibniz.                         (5)

Then

    H_0(K_inc)=R0/(f_1,...,f_s)=R_inc.                   (6)

This is a concrete Koszul complex, not an appeal to unnamed hypercohomology.
The exact affine-linear block of (5) is represented by the matrix T of 01;
its cokernel tests those rows before solving nonlinear marks. Linearizing
the nonlinear rows is NOT substituted for (5).

The replacement invariant is the marked algebra R_inc with its source
scalar kappa, together with K_mark's source section before adjoining a
universal primitive. It retains nilpotents, polynomial descent and all
nonlinear graph data that a purely additive endpoint quotient can lose.

## 6. Exact certificate theorem and contracting homotopy

For a fixed finite corner system, the following are equivalent:

    (i) there is no complex solution with kappa!=0;
    (ii) R_inc[1/kappa]=0;
    (iii) kappa^N belongs to (f_1,...,f_s) for some N>=0.   (7)

The equivalence (ii)<->(iii) is elementary localization. If (ii) fails,
the nonzero finite-type C-algebra with kappa inverted has a maximal ideal,
whose residue field is C by the Nullstellensatz; this gives the solution
in (i). The reverse implication is evaluation of a certificate.

A certificate kappa^N=sum g_j f_j gives an EXPLICIT contraction of the
localized Koszul complex: put v=sum kappa^-N*g_j e_j. Then dv=1 and

    h(omega)=v wedge omega,       dh+hd=id.               (8)

Thus a uniform source certificate is stronger than just an undefined
cohomological vanishing statement: it produces concrete homotopy data.
Neither (7) nor (8) asserts that the universal H9 ideal has such a certificate.

Graph variables can be removed by literal substitution when their equations
are z-F(original)=0, which gives an isomorphism of the degree-zero incidence
algebras. Rees image/ideal homogenizations must be contracted from the
Rees-variable localization, as proved in 01. Root covers must retain their
characters and all root branches. These are precise invariances of (6),
not arbitrary chart relabelings.

## 7. External algebra checks and scope

Primary references checked on 2026-09-15: Stacks Project tags 00CS
(exactness of localization), 07Z6 (finite presentations/Fitting base change),
and 00FV (finite-type Nullstellensatz). The elementary quotient, polarization,
resolution, and homotopy proofs used here are supplied above. No external
paper asserting JC2 or a universal source-survival theorem is imported.

The failed proposals have been replaced, not reused: a finite C[P]-module
with unchanged bounded support is replaced by the literal A-complex; ordinary
de Rham by the exact integral primitive quotient; linear square tests by
the quadratic graph and full Koszul complex; a universal global unit-valued
dual by the full source presentation with fibrewise/derived controls.
The remaining task is to PROVE (7) uniformly on the actual corner family.
