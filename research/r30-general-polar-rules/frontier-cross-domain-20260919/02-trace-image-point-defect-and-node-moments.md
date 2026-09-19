# Actual-source trace image: a point defect and a mixed-pole obstruction

19 September 2026. **AUTHOR-PROOF; independent review pending.**
Initial main read: 23ee7f08; preceding checkpoint: 15f728bad0c035b04ddbf1a18c18006352100faf.
This packet complements Luna lanes B/C/F; it does not restart their trace
cutoff, surface, or reconstruction work. All computer algebra, implementation,
replay, and repository gates are assigned to Luna. None was run here.
No historical novelty is claimed. The final source-realization implication is
explicitly OPEN.

## 1. Work with all traces, not just a shorter cutoff

Let F=(P,Q):X=A2->A2 be an actual polynomial map with J(P,Q)=1. Put
A=C[U,V], B=C[x,y], K=Frac(A), L=Frac(B), N=[L:K]. Let D be the exact
nonfinite locus, with reduced defining polynomial d; D=empty is already the
finite-etale case. The standard nonproper-locus theorem supplies a divisor
when nonempty. Outside D the map is finite etale. Set

    R_D=A[1/d],
    T_F=Tr_(L/K)(B) subset R_D.

T_F is an A-SUBMODULE, not asserted to be a ring. It contains A, since
Tr(a)=N*a. This distinction is essential: Tr(f)Tr(g) need not be Tr(fg).
All statements below refer to the field trace of the actual extension, not a
chosen list of formal conjugates.

CLAIM A: T_F is a holonomic module over the two-variable Weyl algebra, agrees
with R_D at every codimension-one point, and has H^2_dR(T_F)=0.
CLAIM B: C_F=R_D/T_F is supported at finitely many closed points and

    length_D(C_F)=dim_C H^2_dR(A2 minus D).             (1)

CLAIM C: at an ordinary node of D, every Tr(f), f in B, has zero mixed-negative
Laurent coefficients in coordinates for the two local branches.

The D-module inputs in claims A/B are classical localization holonomicity and
Kashiwara equivalence. Claim C has a separate elementary proof and does not
need those inputs. These are necessary source constraints, not D=empty.

## 2. Polynomial lifted derivatives and codimension-one fullness

The lifts of partial_U and partial_V are

    D_U=Q_y partial_x-Q_x partial_y,
    D_V=-P_y partial_x+P_x partial_y.

They preserve B and commute. Every derivation of K has a unique extension to
the finite separable L, and field trace commutes with these derivatives.
Thus partial_U T_F and partial_V T_F are contained in T_F. Since R_D is
holonomic and the Weyl algebra is Noetherian, T_F and C_F are holonomic.
No finite generation of B as an A-module, or of a Brieskorn module as C[P]-
module, has been assumed.

At a divisor h not contained in D, T_F localized at (h) is A_(h): traces are
regular and A is contained in T_F. At a component h of D, at least one of x,y
is not integral over the DVR A_(h). Otherwise A_(h)[x,y] would be finite,
and clearing finitely many coefficients would make F finite on a neighborhood
of the generic point of h, contrary to the definition of D.

Newton identities imply that some Tr(x^j) or Tr(y^j), 1<=j<=N, has a pole at
h: regularity of all the first N power sums makes the characteristic
polynomial monic with DVR coefficients. Use N here; the existing sharper
N-1 result is not needed as a dependency.

A pole in T_(h) generates every higher pole under a transverse derivative.
To spell out the DVR step, choose partial with partial(h) a unit and rescale
to partial(h)=1. For tau=h^-k a with a a unit, partial(tau) has exact pole
order k+1, since -k a+h partial(a) is a unit. Multiplication by a DVR unit
normalizes this to h^-(k+1). Multiplication by h and iteration therefore give

    (T_F)_(h)=K=(R_D)_(h), h contained in D.          (2)

The quotient vanishes generically and at every height-one point. To pass from
this codimension-one statement to point support, take a finite composition
series of the holonomic Weyl module C_F. A simple factor with two-dimensional
support would remain nonzero at K, while a simple factor with one-dimensional
support on V(h) would remain nonzero at the generic point of A_(h). Since both
localizations vanish, every simple factor has zero-dimensional support. There
are finitely many factors, so the support is a finite set of closed points.
This is the precise sense of 'point defect'; C_F is usually NOT finite
dimensional over C.

## 3. Why its multiplicity is fixed by complement cohomology

Use the unshifted de Rham convention, degrees 0,1,2. A point module delta_p
has H^2_dR(delta_p)=C and all other cohomology zero. For example delta_0 is
C[partial_U,partial_V] with U,V acting by negative differentiation, and its
de Rham complex is the Koszul complex of multiplication by the two partials.
Kashiwara equivalence at a finite set of points gives

    C_F ~= direct_sum_p delta_p^(m_p),
    dim H^2_dR(C_F)=sum_p m_p=length_D(C_F).         (3)

For any b in B, the polynomial two-form b dx wedge dy has a polynomial
primitive beta. Since dP,dQ are a polynomial basis of Omega^1_B, write
beta=a dP+c dQ with a,c in B. Using dx wedge dy=dP wedge dQ and taking trace:

    Tr(b) dU wedge dV
       = d(Tr(a) dU+Tr(c) dV).                     (4)

Thus H^2_dR(T_F)=0. The exact sequence of the three de Rham complexes for
0->T_F->R_D->C_F->0 yields an isomorphism
H^2_dR(R_D)->H^2_dR(C_F), proving (1) by algebraic de Rham comparison.

In fact T_F has NO nonzero D-module quotient supported at finitely many
points: H^2_dR is right exact on two-variable modules, whereas such a quotient
has nonzero H^2 by (3). Consequently every map R_D to a module supported at
finitely many points kills T_F. C_F is the universal such quotient of R_D.
This is a precise restriction on the trace image. It does not make it a ring,
and does not imply that D is empty.

In particular do NOT infer T_F=A from length_D(C_F)=0. That equality gives
T_F=R_D, which allows poles when D is nonempty. Nor should ordinary H^1(D)
be substituted for complement H^2: Alexander duality here involves the
appropriate Borel-Moore/compact-support groups and the behavior at infinity.

## 4. Elementary node theorem: all mixed pole moments vanish

Let p be an ordinary node of the actual D, with exactly two smooth transverse
local branches. In the completed target local ring choose coordinates u,v
such that D is uv=0. For every b in B, put tau=Tr(b). Then

    tau in C[[u,v]][1/u] + C[[u,v]][1/v].            (5)

Equivalently, the coefficient of u^-a v^-b is zero for every a,b>=1. The
statement concerns a local node even when the two branches belong to the
same globally irreducible component.

### Proof retaining target coordinates and finite precision

Write dU wedge dV=J(u,v) du wedge dv, where J is a formal unit. For every
polynomial h(U,V), apply (4) to h(P,Q)b. Its traced primitive has coefficients
in R_D. After completion these have only u and v poles. An exact Laurent
two-form in C[[u,v]][1/(uv)] has zero coefficient of u^-1 v^-1 du wedge dv:
no u- or v-derivative can produce that coefficient. Hence

    Res_(u=v=0)(h * tau * J du wedge dv)=0           (6)

for every polynomial h.

Choose M,N>=0 with tau in u^-M v^-N C[[u,v]]. To test coefficient (-a,-b),
where 1<=a<=M and 1<=b<=N, approximate the formal series
u^(a-1) v^(b-1)/J by a polynomial h in the original U,V coordinates modulo
m_p^K, with K>M+N. Such an approximation exists since the polynomial local
ring surjects onto every finite jet quotient of its completion. The error,
multiplied by tau J, cannot contribute to the (-1,-1) coefficient: its total
order before division by u^M v^N is greater than M+N-2. Therefore (6) is
exactly the desired coefficient of tau. It vanishes. This proves (5).

This is not the invalid statement that a single total residue controls all
punctures. It uses all polynomial target multipliers and the TWO-variable
residue at a fixed target node, with a proved finite jet precision for each
bounded pole record.

### A small exact CAS deliverable, not unbounded enumeration

Given an actual trace and proved M,N, its mixed block has exactly M*N slots.
The polynomial multiplier jets above give an explicit dual for each slot.
Luna can implement the block projector, coordinate-unit correction and
precision check independently. No global source/mate degree bound follows
from M,N, and an uncomputed trace cannot be called zero.

## 5. A compulsory compatible module control

Take D={UV=0} and

    T_0=A[1/U]+A[1/V] subset A[1/(UV)].

T_0 is derivative-stable, contains A, and is full at each divisor. Every
monomial in it has at least one nonnegative exponent; integrate in that
variable to see H^2_dR(T_0)=0. Its quotient has basis U^-a V^-b, a,b>=1,
and is the point local-cohomology module H^2_(U,V)(A), one copy of delta_0.
Thus length_D(C)=1=b_2((C*)^2). It satisfies all module constraints above.

This is NOT a polynomial Keller pair. It proves that the module constraints
by themselves are compatible with a nonempty D. The permitted expressions
1/U and 1/V do not permit 1/(UV): T_0 is not a ring. Any new argument that
multiplies traces as though T_F were a ring fails this control.

The historical semilocal cyclic node control in R25 note 13 also survives:
one summand is ramified only over u, the other only over v, and their traces
have separate poles. No new local-fiber-counting contradiction is claimed.

## 6. The smaller source-realization problem now exposed

The red target in this route is no longer just 'make every trace regular'.
At a node, try to prove from the actual finite-normalizer algebra that some
source polynomial b must have a nonzero mixed trace moment, contradicting
(5). Because B is a ring, all products of source polynomials are available,
but their traces are coupled by multiplication matrices, not by multiplication
of scalar traces. That coupling is the missing input absent from T_0.

Split the next research into these exact questions:
TR-1: independently review derivative stability, DVR saturation, point-support
and the degree conventions in (1)--(4).
TR-2: independently prove (5), including the coordinate Jacobian and K bound.
TR-3: implement the M-by-N mixed-block/finite-jet checker; replay T_0 and a
forbidden mixed term. Use original polynomial source traces when available.
TR-4: for a supplied finite-normalizer germ, determine which polar principal
parts are global sections of O_Y(kE), hence actual source polynomials. A local
fraction is not automatically such a section; retain every retained divisor.
TR-5: compute traces of these sections and source PRODUCTS. Seek one forced
mixed coefficient; alternatively return a compatible whole source algebra.
TR-6: extend the obstruction to singularities other than nodes by resolution
or local cohomology, with explicit transformation of the volume form. A node
calculation does not cover cusps, tangencies or infinity.
TR-7: connect any exclusion to a proof that all possible actual nonproper
sets meet the excluded class. Without this coverage theorem it is a sector
result, not unrestricted JC2.

TR-4/5 are discovery, not generic Smith-form computations. Keep R25 note 13
and the actual non-Keller quasi-finite trace controls as falsifiers. The
finite-normalizer condition and its global section algebra must be used before
claiming that a module shadow cannot occur.

## 7. Primary background and evidence boundary

Classical inputs read for this packet:
- T. Oaku, Algorithms for local cohomology groups, b-functions, and D-modules
  associated with a polynomial, arXiv:1609.04676, introduction and localization
  results: localization of a holonomic module is holonomic.
  https://arxiv.org/pdf/1609.04676
- D. Milicic, Lectures on Algebraic Theory of D-Modules, Chapter I section 12,
  Theorem 12.6 (printed p.51), read in the author's notes: Kashiwara equivalence.
  https://www.math.utah.edu/~milicic/Eprints/dmodules.pdf

The de Rham and Laurent arguments are supplied above rather than delegated to
an unspecified theorem. Prior art for the particular trace-image application
must still be checked. These sources do not certify our deductions.
Neither a CAS PASS nor a new independent review is claimed. Source-uniform
trace regularity, forced mixed moments, all-singularity coverage, and full JC2
remain OPEN. Existing 109--115 reviews and frozen evidence are untouched.
