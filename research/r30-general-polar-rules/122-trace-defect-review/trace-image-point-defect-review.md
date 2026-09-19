# Independent review: trace-image point defect and node moments

19 September 2026. Review of
"frontier-cross-domain-20260919/02-trace-image-point-defect-and-node-moments.md"
at main 18ff90d6. The scope is Claims A--C, trace-module conventions,
height-one saturation, the two-variable node calculation, and the T0 control.
The source-realization questions TR-4--TR-7 are not reviewed or promoted.

## Verdict

**INITIAL VERDICT: REPAIR; POST-REPAIR VERDICT: PASS WITH SCOPE.** The
mechanism in Claims A--C is sound for the stated actual polynomial Keller
pair. The author packet has now replaced the support sentence with the exact
composition-factor argument identified below. No further load-bearing repair
is needed in the reviewed chain.

The first route-level open implication after this chain is not a defect in
Claims A--C. It is the missing TR-4/TR-5 source-realization step that would
force a nonzero mixed moment from actual source products. The packet correctly
leaves that step open.

## Post-repair confirmation

The current author packet changes only section 2, replacing “finite length,
hence closed support” by: localize the finite composition series of C_F at K
and every height-one A_(h); two-dimensional factors survive at K and
one-dimensional factors on V(h) survive at the generic point A_(h). Since all
these localizations vanish, every factor is point-supported, and finitely many
factors give a finite point set. This is the exact repair requested in this
review. Re-reading sections 1--5 after that change finds no second
unsupported bridge in Claims A--C, the DVR saturation, the node finite-jet
argument, or the T0 control.

The only remaining qualification is scope: `length_D` should continue to be
read as Weyl-module length ell_(mathcal D_A), and the source-realization and
all-singularity coverage questions remain open as stated.

## Reviewed statement and conventions

Let

~~~
A = C[U,V], B = C[x,y], K = Frac(A), L = Frac(B), N = [L:K],
~~~

for an actual pair F=(P,Q) with J(P,Q)=1. Let D=V(d) be the reduced
nonfinite-value divisor, R_D=A[1/d], and

~~~
T_F = Tr_(L/K)(B) subset R_D,       C_F = R_D/T_F.
~~~

Module statements use the left target Weyl algebra
"mathcal D_A = A<partial_U, partial_V>". The de Rham complex is unshifted,
in degrees 0, 1, 2; its top cohomology is
"H^2_dR(M) = M/(partial_U M + partial_V M)".
The packet's length_D means length over the Weyl algebra, denoted
"ell_(mathcal D_A)" below, not length over the divisor D.

## Claim A: trace module and DVR saturation

### Trace module, not a ring

The lifted derivations are

~~~
D_U = Q_y partial_x - Q_x partial_y,
D_V = -P_y partial_x + P_x partial_y.
~~~

They satisfy D_U(P)=1, D_U(Q)=0, D_V(P)=0, D_V(Q)=1; preserve B; commute;
and are the unique extensions of the target derivations to L/K. Trace for a
finite separable field extension commutes with an extended derivation.
Therefore T_F is an A-submodule stable under both target derivatives and is a
left mathcal D_A-submodule of R_D.

This gives no multiplication closure. For f,g in B, all of Tr(f), Tr(g), and
Tr(fg) are in T_F, but generally Tr(f) Tr(g) is not Tr(fg). The packet never
uses scalar-trace multiplication. Also A is contained in T_F because
Tr(a)=N a and N is a nonzero complex scalar.

Localization of the holonomic module A at d makes R_D holonomic. The Weyl
algebra is Noetherian, so T_F and C_F are holonomic submodule/quotient. No
finite generation of B over A is used. The cited Oaku localization result
supports this holonomicity input, and Milicic's Kashiwara theorem supports the
point-support equivalence used below.

### Fullness at height one

At a height-one prime h not dividing d, R_D localized at h is A localized at
h, and A subset T_F subset R_D gives equality.

Now let h divide d. If both x and y were integral over the DVR A_(h), then
A_(h)[x,y] would be finite over A_(h). Since B is finitely generated as an
A-algebra, clearing finitely many denominators would make F finite near the
generic point of V(h), contradicting that h is a component of the exact
nonfinite-value locus.

If x is not integral, its first N power sums cannot all be regular in the
DVR. Otherwise Newton identities put all coefficients of the degree-N
characteristic polynomial of x in A_(h), making x integral. The same applies
to y. Thus some Tr(x^j) or Tr(y^j), 1 <= j <= N, has a pole at h.

Because h is generically smooth in characteristic zero, one of
partial_U(h), partial_V(h) is a unit in A_(h). Rescale that derivation by the
inverse unit, writing it as partial with partial(h)=1. If
tau = h^(-k) a with a a DVR unit, then

~~~
partial(tau) = h^(-k-1) (-k a + h partial(a)).
~~~

The parenthesized coefficient is a unit. Stability under partial and under
A_(h)-scalars therefore creates h^(-k-1); multiplication by powers of h
creates lower poles. Hence

~~~
(T_F)_(h) = K = (R_D)_(h).
~~~

This is a valid localized saturation argument and does not use a ring
structure on T_F.

### First presentation gap and exact support repair

The packet's sentence that finite length “hence” gives finite closed support
should be expanded. R_D/T_F need not be finite over A, so ordinary coherent
A-module support should not be invoked without qualification.

Take a finite composition series of the holonomic mathcal D_A-module C_F.
Its localization at K and at every height-one A_(h) is zero by the preceding
paragraph. A simple holonomic factor with two-dimensional support is nonzero
at K. A simple factor with one-dimensional support on V(h) is nonzero at the
generic point A_(h). Consequently every simple factor has zero-dimensional
support. There are finitely many factors, so the support is a finite set of
closed points. This is the exact replacement for the packet's section 2,
lines 73--76.

## Claim B: point length and complement cohomology

For a finite set of points, Kashiwara equivalence identifies the relevant
holonomic category with finite-dimensional vector spaces on those points.
Thus, after the support repair,

~~~
C_F = direct_sum_p delta_p^(m_p),
delta_p = mathcal D_A / mathcal D_A (U-u_p, V-v_p),
~~~

and unshifted H^2_dR(delta_p)=C while H^0 and H^1 vanish. Therefore

~~~
dim_C H^2_dR(C_F) = sum_p m_p = ell_(mathcal D_A)(C_F).
~~~

For b in B, choose a polynomial one-form beta with d beta = b dx wedge dy.
Since J(P,Q)=1, dP and dQ form a polynomial B-basis of Omega^1_B, so
beta = a dP + c dQ for a,c in B. Taking field trace in target coordinates
gives

~~~
Tr(b) dU wedge dV
  = d( Tr(a) dU + Tr(c) dV ).
~~~

Both primitive coefficients are in T_F. Every top-degree trace class is
therefore exact and H^2_dR(T_F)=0. The long exact de Rham sequence for
0 -> T_F -> R_D -> C_F -> 0 then gives

~~~
H^2_dR(R_D) = H^2_dR(C_F).
~~~

Algebraic de Rham comparison on the affine open identifies the left side with
H^2_dR(A2 minus D), proving the packet's length formula. The warning against
substituting H^1(D) is correct; the needed duality has compact-support or
Borel--Moore and infinity terms.

The further universal point-supported quotient statement also passes. Top
de Rham cohomology is a right-exact cokernel. Every nonzero holonomic module
supported at points has nonzero top cohomology by Kashiwara, so a
mathcal D_A-map from R_D to a point-supported module kills T_F. This remains
a statement about module maps. Length zero gives T_F=R_D, not T_F=A.

## Claim C: node mixed-pole theorem

Let p be an ordinary node with no third branch through it. Formal target
coordinates u,v can be chosen with d equal to a unit times uv. Completion of
R_D is contained in C[[u,v]][1/(uv)].

For tau=Tr(b), choose M,N with
tau in u^(-M) v^(-N) C[[u,v]]. If

~~~
dU wedge dV = J(u,v) du wedge dv,
~~~

then J is a formal unit, and the residue factor is J, not J^(-1). Applying
the traced primitive identity to h(P,Q)b gives, for every polynomial h(U,V),
an exact Laurent two-form. Its u^(-1)v^(-1) coefficient is zero because an
exact two-form d(A du + B dv) has coefficient
partial_u(B) - partial_v(A), and neither derivative can create exponent
(-1,-1) from a nonzero exponent-zero coefficient.

Thus

~~~
[u^(-1) v^(-1)] (h tau J) = 0
~~~

for every polynomial h.

To isolate [u^(-a)v^(-b)] tau, with 1 <= a <= M and 1 <= b <= N,
approximate

~~~
g_(a,b) = u^(a-1) v^(b-1) / J
~~~

by a polynomial h(U,V) modulo m_p^K, with K > M+N. The polynomial local
ring surjects onto every finite jet quotient of its completion, even though
u,v are only formal coordinates. If e=h-g_(a,b), every term of e has total
order at least K. Since tau J lies in u^(-M)v^(-N) C[[u,v]], every term of
e tau J has total degree at least K-M-N > -2, so it cannot contribute to the
(-1,-1) coefficient. Therefore

~~~
0 = [u^(-1)v^(-1)](h tau J)
  = [u^(-a)v^(-b)] tau.
~~~

All mixed-negative coefficients vanish, equivalently

~~~
tau in C[[u,v]][1/u] + C[[u,v]][1/v].
~~~

The stated K > M+N is stronger than needed; K > M+N-2 already suffices.
The proof uses all polynomial target multipliers at this fixed node, not a
single global or one-variable residue.

The bounded exact checker
"check_node_mixed_block.py" independently verifies the M-by-N projector with
a nontrivial unit J, the total-order error bound, separate-branch poles, the
zero residue of exact Laurent two-forms, and the one-dimensional top class of
the T0 quotient. Run:

~~~
python3 research/r30-general-polar-rules/122-trace-defect-review/check_node_mixed_block.py
~~~

Observed result: PASS: bounded node projector, exact-residue, and T0 checks.
This is only an oracle for the finite Laurent mechanism; it does not certify
an actual source trace or geometric node coverage.

## T0 compatible control

For D=V(UV), let

~~~
T0 = A[1/U] + A[1/V] subset A[1/(UV)].
~~~

It is derivative-stable, contains A, and is full at both height-one divisors.
Every Laurent monomial in T0 has at least one nonnegative exponent; integrating
in a variable with nonnegative exponent (and using the other variable when
the first exponent is -1) proves H^2_dR(T0)=0. The quotient has basis
U^(-a)V^(-b), a,b >= 1, and is H^2_(U,V)(A), one copy of delta_0. Hence its
mathcal D_A-length is one, matching dim H^2_dR((C*)^2)=1.

This is not a polynomial Keller pair and is not claimed to be a trace image.
It is the stated falsifier: module constraints allow separate U- and V-poles
while forbidding 1/(UV). T0 is not a ring because
(1/U)(1/V)=1/(UV) is not in T0.

## Scope and reopening condition

The review certifies only the repaired Claims A--C and the compatible module
control. It does not establish:

* T_F=A, trace regularity, or D empty;
* a source-forced nonzero mixed moment;
* that local polar principal parts are global sections of a finite normalizer;
* coverage of nodes, cusps, tangencies, smooth points, or infinity; or
* any unrestricted JC2 conclusion.

Reopen after incorporating the composition-factor support repair and explicit
Weyl-algebra length convention, and after a separate source-realization
argument supplies a genuine mixed moment or a compatible whole source algebra.
The packet is correct to leave TR-4--TR-7 and final source-realization OPEN.
