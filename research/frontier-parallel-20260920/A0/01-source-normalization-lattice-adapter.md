# A0-01 — Source normalization, finite-order stabilization and conductor

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**

Initial live main: `f18ef30dd71a1b213d1c99669025e546682a2992`.
Pre-write synchronization: `42f6235bce4fc6b8fb67df10d618f833f824d8d1`.
The intervening comparisons did not modify the M1, smooth-divisor,
trace-lattice or dilation inputs used here. This file changes no dashboard.

## 1. Quantified result and scope

Let P,Q in B=C[x,y] be algebraically independent. Put A=C[P,Q],
K=Frac(A), L=C(x,y), mu=[L:K], and let C be the integral closure of A in L.
Here the letter C without boldface denotes the normalization ring, whereas
C in C[x,y] denotes the complex field. No Keller hypothesis is needed for
Theorem 1. The source is the original polynomial plane throughout.

Choose finite A-module generators g_1,...,g_s of C, including 1, and set

    c = max_j deg_(x,y)(g_j).

The existence of these polynomial generators is proved below, rather than
assumed. This one integer c works for all target height-one primes.

Fix an irreducible h in A. Write

    R = A_(h),  S = C tensor_A R,  T = B tensor_A R = R[x,y],
    F_d = sum_(i+j<=d) R x^i y^j,  I = S + Sx + Sy.

The filtration is the R-span of source monomials: target coefficients have
filtration degree zero. It is not a bound on the ordinary degree of the
expanded expression after its target coefficients are substituted.

Let q_i be all maximal primes of S, let v_i be the integer-normalized DVR
valuations, and write

    e_i = v_i(h),  f_i = [kappa(q_i):kappa(h)],
    a_i = max(0,-v_i(x),-v_i(y)),  charge_h = sum_i f_i a_i.

**Theorem 1.** The following assertions hold for every such pair and every h.

1. C is finite over A and C is contained in B. S is a finite free R-module of
   rank mu, and a semilocal Dedekind domain. For d>=c,

       S subset I^(d-c) subset F_d subset I^d,
       S F_d = I^d,
       (d-c) charge_h <= length_R(F_d/S) <= d charge_h.

2. An affine linear polynomial ell=gamma+alpha*x+beta*y can be chosen so
   that v_i(ell)=-a_i simultaneously for every i. Set a=1/ell. Then

       O_h = R[a,ax,ay] subset S

   is a finite R-order with fraction field L and normalization S. There is
   an integer d_0 <= c+c*charge_h such that

       a^d F_d = O_h,  F_d = ell^d O_h             for every d>=d_0.

3. Define epsilon_h=length_R(S/O_h). It is finite and

       0 <= epsilon_h <= c*charge_h,
       a^c S subset (O_h:S),
       length_R(F_d/S) = d*charge_h-epsilon_h      for every d>=max(c,d_0).

   Here (O_h:S)={s in S: sS subset O_h} is the normalization conductor.
   The integer epsilon_h is a normalization-defect length, not a conductor
   exponent. It is independent of the admissible choice of ell.

4. Only finitely many target primes have charge_h>0. Consequently the eventual
   length identity holds simultaneously at all target height-one primes once
   d>=c+c*max_h(charge_h), with the maximum of the empty set taken as zero.

For a dominant quasi-finite map, in particular a Keller map, the actual open
embedding into Spec(C) identifies a_i>0 precisely with a missing prime over h.
This is an application of the actual source ring T=R[x,y], not a relabelling of
an arbitrary boundary record. The theorem does not assert charge_h=0.

## 2. Normalization really is contained in the polynomial source

A is a normal Noetherian domain and L/K is finite separable. Its integral
closure C is finite over A. This standard finiteness result has exactly the
hypotheses of Stacks, Lemma 10.161.8, tag 032L.

For any g in C, a monic polynomial over A annihilates g. Since A subset B,
the same equation makes g integral over B. Moreover g lies in L=Frac(B), and
B is integrally closed. Therefore g lies in B.

Thus finite A-module generators of C are actual source polynomials, and their
maximum degree c is finite. This implication does NOT say B subset C or that
B is finite over A. It also says nothing about derivations preserving C.

This corrects one objection in both

- ../.. /r30-general-polar-rules/frontier-trace-lattice-20260920/01-filtered-codifferent-author.md;
- ../.. /r30-general-polar-rules/frontier-trace-lattice-20260920/review-20260920-luna-filtered-codifferent.md.

The paths in the preceding display are descriptive; the canonical paths start
with research/r30-general-polar-rules/. Their objection to C subset B is
incorrect. Their rejection of the proposed differential contraction remains
valid. M1 note 151 and its independent review 153 already use the corresponding
correct localized inclusion.

Localization of integral closure gives S. It is finite, normal and
one-dimensional over the DVR R, hence semilocal Dedekind. Its torsion-free
finite R-module has rank mu and is free. In contrast, no finiteness assertion
is made for T.

## 3. Uniform source-degree comparison

Expansion of (S+Sx+Sy)^d gives

    I^d = sum_(i+j<=d) S x^i y^j = S F_d.

Every generator g_j has source degree at most c. As a result S subset F_c and
multiplication gives

    S F_n subset F_(n+c).

Taking n=d-c proves I^(d-c) subset F_d for d>=c. The upper inclusion F_d
subset I^d follows from R subset S. Each F_d is finite over R by its displayed
finite spanning set. For d>=c it contains S and therefore has full rank mu.

The fractional ideal I has valuation -a_i at q_i. Every fractional ideal of a
Dedekind domain is invertible and is determined by these valuations. Thus the
local length of I^d/S at q_i is d*a_i, and conversion to R-length multiplies
by f_i. Hence

    length_R(I^d/S) = d sum_i f_i a_i = d*charge_h.

The residue degree f_i, not e_i*f_i, is the length multiplier. The two bounds
follow from the inclusions. No selected branch, coordinate sign or initial
weighted term has been discarded.

## 4. One simultaneous linear generator of the fractional ideal

For a fixed i, the minimum of the valuations of 1,x,y is -a_i. The triples
(gamma,alpha,beta) for which the terms at that minimum cancel form a proper
complex-linear subspace of C^3: at least one of their initial forms is nonzero.
There are finitely many i. A finite union of proper linear subspaces cannot
cover C^3. Choose a triple outside their union, also with (alpha,beta)!=(0,0)
when an affine coordinate is wanted.

For this choice v_i(ell)=-a_i for all i, so I=ell*S. Consequently a,ax,ay
have nonnegative valuation everywhere on S and belong to S. In particular
O_h=R[a,ax,ay] is an R-submodule of the finite R-module S, hence finite over R.
This is a proof of the finiteness actually used, not an assumption that T is
finite. Since x=(ax)/a and y=(ay)/a, Frac(O_h)=L. Also S is its normalization:
S is integral over R subset O_h; conversely an element integral over O_h is
integral over R and hence belongs to S.

This choice is local to h. No common ell with 1/ell regular on the entire
global normalization is asserted.

## 5. Stabilization, its bound, and the conductor

Put H_d=a^d F_d. It is the R-span of homogeneous monomials of degree exactly d
in a,ax,ay. Since

    1 = gamma*a + alpha*(ax) + beta*(ay),

we have H_d subset H_(d+1), their union is O_h, and

    H_(d+1) = a H_d + (ax) H_d + (ay) H_d.          (5.1)

Multiplying the comparison I^(d-c) subset F_d subset I^d by a^d gives, for
d>=c,

    a^c S subset H_d subset S.                    (5.2)

Every module S/H_d therefore has finite length, bounded at d=c by

    length_R(S/a^c S) = c*charge_h.

If H_d=H_(d+1) once, (5.1) makes every subsequent term equal. Otherwise each
strict inclusion reduces length_R(S/H_d) by at least one. Starting at c,
stabilization must occur no later than c+c*charge_h. The stabilized value is
the union O_h. This proves the asserted exact presentation F_d=ell^d O_h.

Let epsilon_h=length_R(S/O_h). Equation (5.2) gives its bound and implies
that a^c S is an S-ideal contained in O_h. Thus a^c S is contained in the
conductor (O_h:S). For d>=max(c,d_0), multiplication by a^d identifies
F_d/S with O_h/a^d S. The exact sequence

    0 -> O_h/a^d S -> S/a^d S -> S/O_h -> 0

gives length_R(F_d/S)=d*charge_h-epsilon_h. The left side and charge_h are
independent of ell, so the eventual constant epsilon_h is independent too.

## 6. Global codimension-one consequence

A rational function on Spec(C) has nonzero valuation at only finitely many
height-one primes. Apply this to x and y. The finitely many primes at which
one has a pole contract, under the finite normalization map, to finitely many
height-one primes of A. Thus charge_h has finite support. When charge_h=0,
the comparison already gives F_d=S for d>=c and epsilon_h=0.

For the global finite A-modules

    mathcal_F_d = sum_(i+j<=d) A x^i y^j,

C subset mathcal_F_d for d>=c. The codimension-one length cycle of their
quotient is therefore, for all sufficiently large d,

    cycle_1(mathcal_F_d/C)
       = d sum_h charge_h [h] - sum_h epsilon_h [h].

This equality concerns the very same source module at every target divisor.
It is not an assertion that the quotient vanishes, and says nothing by itself
about codimension-two defects, cohomology, compactification, or target infinity.

## 7. Exact original-source control

For (u,v)=(x,xy^2+y), at R=C[u,v]_(u) put w=uy. Then

    S=R[w],  w^2+w-uv=0,

is the actual finite normalization: its discriminant 1+4uv is a unit in R, so
it is normal and finite etale, with fraction field L. The retained prime is
(u,w), and the missing prime is (u,w+1). The latter has e=f=a_i=1; the retained
prime has a_i=0. Hence charge_u=1.

Take ell=y. Since v is a unit in R,

    a=1/y=(w+1)/v,   v*a^2-a-u=0,   O_u=R[a]=S.

As x=u belongs to R, F_d=sum_(j<=d) R y^j, and for d>=1,

    F_d=y^d S,   length_R(F_d/S)=d,   epsilon_u=0.

Thus even zero normalization defect and unit conductor do not bound the
unscaled source lattices. This control is explicitly non-Keller:
J(x,xy^2+y)=1+2xy. These identities are proved here on paper; no new CAS or
independent-review receipt is asserted.

## 8. Removed dependency, retained gap, and review obligations

The universal source-to-normalization/degree-lattice adapter is supplied by
Sections 2–6. In particular, the absence of such an adapter in the earlier
trace-lattice packet is no longer the first mathematical gap, subject to fresh
review of this proof. The finite order and conductor have been constructed
from the actual P,Q,x,y, not an anonymous valuation model.

A0 / R30_POSITIVE_BRANCH_TRACE_KELLER_GAP remains OPEN. A positive charge gives
linear growth compatible with a fixed finite order and conductor. The missing
step is an independent polynomial-Keller reason excluding that growth; no such
reason is assumed in this note. Neither C0 nor E nor a bounded intrinsic
de-Rham module is used. The old closure claim is not restored.

Finite Luna obligations:

1. Check the direction C subset B, the global degree constant, and SF_d=I^d.
2. Check the simultaneous affine-linear valuation choice for all sign and
   cancellation classes, including both-polar branches.
3. Check recurrence (5.1), the lower bound a^c S, the exact stabilization bound,
   the conductor inclusion and the distinction between O_h and infinite T.
4. Reconstruct the quadratic control, including the actual retained/missing
   primes and the R-length multiplier f_i.
5. Check that the global assertion is only a codimension-one cycle identity;
   test the rank-one/non-quasi-finite and polynomial-automorphism edge cases.

## 9. Literature and execution scope

Primary statement checked: Stacks Project, Lemma 10.161.8 (tag 032L),
https://stacks.math.columbia.edu/tag/032L . Its hypotheses are normal Noetherian
A and finite separable L/K; all hold here. It supplies normalization finiteness,
not Keller properness. The remaining source-degree/stabilization steps are
proved above. Their historical novelty has not been established; treat this
as a candidate source-specific formulation of classical algebra.

No CAS, repository gate, Lean, or fresh independent review was run for this
packet. A local Git clone failed because github.com could not be resolved in
the execution environment; the authenticated GitHub connector supplies the
live reads and scoped writes. Do not convert this limitation into a PASS.
