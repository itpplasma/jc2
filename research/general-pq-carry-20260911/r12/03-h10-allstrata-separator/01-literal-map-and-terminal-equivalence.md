# R12-03: the literal marked map and the exact all-strata terminal statement

2026-09-16. GPT-6 Astra Pro. **AUTHOR PROOF of the algebraic equivalences below;
independent review pending. H10_ALL_STRATA is NOT proved.**

Frozen source: `itpplasma/jc2@4e547206fa4cb54efb3dbe521851959da1bd8575`.
Worker branch: `worker/r12-03-h10-allstrata-separator-20260916`.
All paths in the provenance section are at this frozen commit.

## 1. Scope: distinguish a coefficient base from a nonlinear incidence

Fix an actual prepared H6 corner, coprime `1<m<n`, `U,V>0`, and
`rho>h>=1`, `gcd(rho,h)=1`. Retain its complete face, strict-successor,
root, source and endpoint data. A coefficient presentation means a finite
polynomial presentation over C with only its explicitly named units inverted.
Denote its ring by A. It is not assumed reduced, a domain, or generically smooth.
The source scalar is `kappa`; localizing at kappa means the requested
nonzero-source locus, not passing to a coefficient fraction field.

A contains the F coefficients and face/mark parameters, modulo their actual
F-only equations. Any assumed H9 relation genuinely involving the unknown G
must remain `H_j(g,eta)=0` in `A[g,eta]`, with the SAME g and all continuation
auxiliaries eta. It must not be replaced by an F-only projected closure.

There are two different precise statements:

* **Linear H10:** on a specified H9 coefficient base, the complete `Tg=b` has
  no solution after any nonzero base change with kappa invertible.
* **Complete-incidence H10:** `Tg=b` and the additionally retained
  `H_j(g,eta)=0` have no such simultaneous solution.

They coincide when the H9 restrictions are entirely in A, or when all the
remaining H9 restrictions are already genuine rows of T. Otherwise the second
can hold without the first. For example `T=[1], b=1, H(g)=g^2` is linearly
soluble but its complete incidence is empty. This example is a method control,
not an H9 fibre. A certificate using H cannot be advertised as a covector of
T alone. The user permits a nonlinear marked-source obstruction, so both
interfaces are recorded rather than conflated.

No universal H9 producer, new collapse theorem, or polynomial descent of a
rationally normalized s-coordinate is assumed in this note.

## 2. The complete literal raw map

For r=m,n define the finite set

    S_r={(q,j): 0<=q<=rU,
                 rho*q-h*rV<=j<=rho*q,
                 j == rho*q (mod h)}.

In the translated chart

    F(u,t)=P(1+u*t^rho,t^-h),
    G(u,t)=sum_(q,j in S_n) g_(q,j)*u^q*t^j,

the free domain is `E=A^(S_n)`, of rank `(nU+1)(nV+1)`.
The inverse original-source coefficient row is, for every allowed (a,b),

    c_(a,b)(G)=sum_(q=a)^(nU)
        (-1)^(q-a)*binom(q,a)*g_(q,rho*q-h*b).          (1)

This is a unit-triangular binomial dictionary, not an unshifted support cone.
For a prescribed coefficient `c_(a,b)=d_(a,b)`, its row B has the explicit
entry

    B[(a,b),(q,j)] = (-1)^(q-a)*binom(q,a)
                    if q>=a and j=rho*q-h*b,
                    0 otherwise.                     (2)

Every actual source zero, rectangle/strip restriction not already in S_n,
starting-face coefficient and full highest-y mark is inserted using (1).
Linear combinations of coefficient marks use the corresponding combinations
of (2), with their actual affine right sides. The complete prescribed face
`a_n*M^n`, the original highest-y row, both extreme coefficients and any
additional affine continuation mark are retained, not re-gauged independently.
Let `Bg=d_marks` denote this entire given list. The list is part of the actual
corner presentation; an unspecified subset of it is not a valid input.

A uniform complete Jacobian target is

    R={(i, rho*(i+1)-h*(b+1)-1):
          0<=i<(m+n)U, 0<=b<(m+n)V}.                 (3)

Its size is `(m+n)^2*U*V`. Rows identically zero are retained. The source
slot `(0,rho-h-1)` is present even if its coefficient row is identically zero.
If `F=sum f_(p,l)*u^p*t^l`, the matrix entry is defined by accumulation:

    L_F[(p+q-1,l+j-1),(q,j)] += (p*j-l*q)*f_(p,l).    (4)

Nonzero terms of (4) always lie in (3). To verify this directly, write
`l=rho*p-h*b1`, `j=rho*q-h*b2`. The coefficient is
`h*(q*b1-p*b2)`, and the target indices are `i=p+q-1`, `b=b1+b2-1`.
If either target index is negative, that coefficient is zero; otherwise the
stated rectangle bounds follow. This also checks both endpoint envelopes.

The requested map and its COMPLETE affine source are

    T=(B,L_F): E -> A^(#marks+|R|),
    b_source=(d_marks,-h*kappa*e_(0,rho-h-1)).           (5)

In particular b_source is not just the bare Jacobian source slot.

**Literal equivalence lemma.** For every A-algebra B0, vectors g over B0
satisfying (5) are exactly the fully marked finite translated polynomials G
with

    J_(u,t)(F,G)=-h*kappa*t^(rho-h-1).

Proof: (1) is the inverse source dictionary over B0, and (4) is direct
coefficientwise differentiation. No field, root, rank or reducedness
hypothesis occurs. All endpoint and middle coefficient equations are used.
The full U1 residual/moment equations are consequences of this full equality
through the exact U1 coordinate changes; no leading-window replacement is
made. Appending any exactly transported moment consequences does not alter
the solution functor, but also does not create independent information. QED.

## 3. A single global algebra, rather than a kernel that can jump

Let X=(g,eta) collect the actual unknowns. Let I be the ideal generated by
all entries of `Tg-b_source` and all genuinely additional H_j(X). Introduce
one NEW variable `h0`, unrelated to the deck integer h or the Rees variables.
Homogenize each chosen generator in X, retaining its recorded total degree:

    L_i^h=sum_j T_ij*g_j-b_i*h0,
    H_j^h=h0^e_j*H_j(X/h0), e_j=deg_X H_j.             (6)

Degree-zero generators and zero generators are handled as such. Define

    S_h=A[X,h0]/J_h,
    J_h=(L_i^h,H_j^h).                                 (7)

Do NOT assume J_h equals the homogenization of every element of I. It is the
ideal generated by the displayed finite homogeneous equations. Its affine
chart is nevertheless exact. No elimination of H9 variables occurs.

**Theorem R12-SYM (all-ring forcing criterion).** The following conditions
are equivalent for this presentation:

1. There is no solution of the complete incidence in any nonzero A-algebra
   with kappa invertible.
2. `(A[X]/I)[kappa^-1]` is the zero ring.
3. The class of h0 is nilpotent in `S_h[kappa^-1]`.
4. There are integers `D>=1`, `a>=0` and homogeneous polynomials q_i,r_j,
   with coefficients in the literal A, such that

       kappa^a*h0^D = sum_i q_i*L_i^h + sum_j r_j*H_j^h. (8)

When A is a finite-type C-algebra with its named localizations, these are also
equivalent to absence of complex points with kappa!=0.

Proof. The quotient in (2) represents exactly the indicated solution
functor, so (1) and (2) are equivalent, including for nonreduced test rings.
Substituting `X=h0*X_aff` gives the explicit isomorphism

    S_h[h0^-1] = (A[X_aff]/I)[h0,h0^-1].               (9)

After localizing at kappa this ring is zero precisely when some power of h0
is zero: this is the definition of equality to zero in a localization.
Clearing a finite power of kappa and taking homogeneous components gives
(8); conversely (8) makes h0 nilpotent after kappa is inverted. Finally a
nonzero finite-type C-algebra has a complex maximal point, including after
the named inverse variables are adjoined. This proves the last assertion.
No rank-stratum factorization of a nilpotent point is used. QED.

For the PURE linear problem, put

    C_aug=coker( [T|-b_source]^transpose : A^M -> A^(N+1)).

Then `S_h=Sym_A(C_aug)` with the distinguished class h0. This follows directly
from presenting the symmetric algebra of a quotient by the corresponding
linear forms. With nonlinear H9 relations, (7) is the additionally marked
quotient, not a symmetric algebra of the unaltered T.

## 4. Complete finite matrices at each symmetric degree

Write V_d for the finite free module on total-degree-d monomials in X,h0,
and V_d=0 for d<0. For every D define the explicit matrix

    M_D: (direct sum_i V_(D-1))
           plus (direct sum_j V_(D-e_j)) -> V_D,
    M_D(q,r)=sum_i q_i L_i^h+sum_j r_j H_j^h.           (10)

A column is simply the complete coefficient vector of one generator times
one monomial of the required degree. This is a finite symbolic object over
A for every D; its construction commutes with every base change. The data
`(coker M_D, [h0^D])` form a marked certificate tower. Actual kernel modules
of M_D need not commute with arbitrary base change, and that is not assumed.

Equation (8) is EXACT membership of `kappa^a*h0^D` in this finite image,
not membership after generic Gaussian elimination. A displayed solution of
(10) is a polynomial identity certificate and can be checked coefficientwise.
Fitting ideals can organize presentations and local rank tests, but a rank
calculation alone does not establish (8).

For D=1 in the pure linear case, (8) is precisely a global adjoint:

    lambda*T=0, lambda*b_source=-kappa^a.

The higher degrees allow polynomial multipliers in the SAME unknowns. They
are nonlinear incidence certificates, not falsely labelled linear covectors.
This replaces the failure of a single global adjoint by a concrete graded
algebra whose formation, unlike a dual kernel, is compatible with base change.

## 5. The terminal proposition equivalent to H10

**H10-SOURCE-NILPOTENCE (OPEN).** For every ACTUAL admissible post-H9 corner
presentation at the scope of sections 1-2, there exist D,a and the literal
coefficient identity (8), with every actual mark and nonlinear H9 equation
retained. In a truly F-only H9 base this asserts (8) with no H_j and is exactly
all-strata linear source nonmembership for (5). In a genuinely nonlinear
H9 presentation it is exactly complete marked-incidence exclusion.

Theorem R12-SYM proves the equivalence to the correctly typed H10 statement;
it does NOT prove H10-SOURCE-NILPOTENCE. In particular constructing M_D for
arbitrary D is not a proof that one of its source columns is in its image.
Neither the Euler/residue identity nor its derivative establishes (8).

H9 is required exactly to identify/restrict the actual family on which the
source-nilpotence claim must be proved. The forcing criterion, certificate
transport, and nilpotent lifting themselves require no H9, coprimality,
root separation or Jacobian-conjecture assumption.

## 6. Provenance and relation to existing work

All following internal references are relative to
`research/general-pq-carry-20260911/`, at the frozen main above:

- `r9/05-h10-universal/02-complete-coefficient-ring-presentation-gpt-5-6-sol-20260915.md`:
  full raw coefficient presentation and all-rank criterion.
- `r10/04-h10-universal-rees/01-exact-raw-module-and-orbit-filtrations.md`:
  the literal domain, binomial dictionary and retained affine marks.
- `r10/04-h10-universal-rees/02-saturated-rees-and-all-strata-incidence.md`:
  saturation failures and the existing affine unit-ideal criterion.
- `r10/09-h10-universal-adjoint/01-complete-adjoint-and-bottom-transgression.md`:
  the uniform target envelope, exact transpose and source/mark evaluation.
- `r10/09-h10-universal-adjoint/02-finite-cofactor-adjoint-atlas.md`:
  the already-existing all-rank cofactor atlas and its nonvanishing gap.
- `r11/gordian-knot-universal-core/06a-euler-moment-bridge-no-go.md`:
  differentiating the Euler bridge reproduces the old moment equation.

The affine unit-ideal equivalence and cofactor atlas are NOT claimed as new.
The additions here are the distinguished homogeneous source element, the
complete degree-by-degree finite matrices, and the explicit all-strata lifting
and sharp certificate-degree controls in note 02. They provide a constructive
interface for a genuine H9-specific identity, not that missing identity.

Primary external algebra cross-checks, consulted as HTML on 2026-09-16:
Stacks Project, Section 10.13, Tag 00DM, especially Lemma 10.13.2 (presentations
of symmetric powers); Section 15.8, Tag 07Z6, Lemma 15.8.4(3) (Fitting base
change). The identities used above are proved in the text; no source asserts
H10 or substitutes generic rank for source nonmembership.
