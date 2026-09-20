# A0-15 — Canonical radial residues and integral-bracket annihilation

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**
Novelty: **NOVELTY-UNRESOLVED**. No CAS, gate, Lean or review run is claimed.

Initial live main: `0b29f37d47a931aa0812acb6a8a42151d15ba253`.
Pre-write main: `ae47b92d20fa5045735058d0c11aef3262f94418`.
A0-13 is frozen at `a26eccb49d669a4545709d511f5f2ea00171ca1e`, blob
`300c97ff2ec8459fbb71fc1a7abee8366c9ba960`; A0-14 is at
`5155446c36db146749d78f0799d5e78ea391e542`, blob
`c5c49009a513b04b00d4db9957ccc55a579897d0`. Both are author proofs, not
independently reviewed inputs. The revised AGENTS and PLAN were read at
e404c29b; the final comparison adds only a C0 integration note.

## 0. Exact purpose

The radial-contraction preservation attempted in A0-14 would already imply
an inverse. Here we do NOT assume preservation. We trace the actual canonical
polynomial primitive and compute the defect it leaves. This gives an explicit
source-polynomial residue functional and a complete algebraic lift when that
functional vanishes. We also prove an INDEPENDENT vanishing statement for
trace-centered brackets of two integral normalization elements, with a
primitive in the stronger Hsat_0 space. The finite-frame c_full is NOT proved
to lie in that vanishing subspace; the precise failed extension is in Section 6.

This supplies an explicit obstruction evaluator and a scoped annihilation
subspace, not a renamed claim that trace regularity proves JC2. It does not
assert the new evaluator vanishes on the already nonzero boundary classes.

## 1. One source and one canonical primitive

Fix ANY P,Q in B=C[x,y] with J(P,Q)=1. Put

    A=C[P,Q]=C[U,V], K=Frac(A), L=Frac(B), mu=[L:K],
    S=integral closure of A in L,
    D_U=Q_y partial_x-Q_x partial_y,
    D_V=-P_y partial_x+P_x partial_y,
    T=Tr_(L/K)(B), K0=ker(Tr:B->T),
    H=D_A S, Hsat=height-one saturation of H INSIDE B,
    Hsat_0=Hsat intersect K0.

Let h_1,...,h_r be distinct equations of the actual missing target images,
and d=product h_i, or d=1 if there are none. Retain the actual finite
normalizer and the original open source, as in A0-13. All forms below are
written in the SAME function field and the SAME polynomial source.

Let E=x partial_x+y partial_y be the source Euler field. For c in B write
its finite ordinary homogeneous decomposition c=sum_(n>=0)c_n and set

    Hc=sum_n c_n/(n+2),
    eta_c=Hc (x dy-y dx)
         =-Hc E(Q) dP+Hc E(P) dQ.                            (1.1)

There is no zero denominator, no convergence issue and no operation on a
completed or localized polynomial series. This is an actual polynomial form.
Its coefficients have source degree at most deg(c)+1 in dx,dy. Directly,

    d eta_c=((E+2)Hc) dx wedge dy=c dx wedge dy.               (1.2)

The equality in the Keller coframe follows from
x dy-y dx=-E(Q)dP+E(P)dQ. Notice that Hc need NOT have trace zero even when c
does. Taking homogeneous pieces is not being assumed to preserve K0.

For c in K0 define the rational target one-form

    Omega_c=Tr(eta_c)
       =-Tr(Hc E(Q))dU+Tr(Hc E(P))dV,                        (1.3)

where trace on forms uses dx wedge dy=dP wedge dQ and the separable field
extension. Both coefficients lie in T subset A[1/d]. By (1.2),

    d Omega_c=Tr(c)dU wedge dV=0.                            (1.4)

Thus Omega_c is closed without assuming that the canonical source primitive
is K0-valued.

## 2. Explicit residue functional and complete primitive criterion

The residue of a closed rational one-form at a target divisor h_i is a
constant in C: in normal coordinates its h_i^-1 dh_i coefficient has zero
tangential derivative. Equivalently use the rational partial-fraction proof
in A0-13 Section 6. Define

    R_i(c)=Res_(h_i=0) Omega_c,
    R(c)=(R_1(c),...,R_r(c)), c in K0.                       (2.1)

**Theorem RP.** For every such original polynomial Keller source:

(a) R is C-linear and onto C^r.

(b) The following are equivalent for a specified c in K0:

    R(c)=0;
    c=D_U b-D_V a for some a,b in K0;
    c dx wedge dy has a polynomial primitive whose coefficients
      in the Keller coframe have zero field trace.             (2.2)

(c) Consequently R induces the isomorphism

    K0/(D_U K0+D_V K0) -> C^r.                              (2.3)

This is an explicit formula for the quotient of A0-13, not merely its
abstract dimension. Its sufficiency includes the nontrivial fact that a
rational target primitive lifts through the ACTUAL trace image T.

### Necessity

If c=d beta/(dP wedge dQ) for a K0-valued polynomial beta, then
eta_c-beta is a closed polynomial form on the original plane. It is df for
some f in B by polynomial Poincare integration. Hence Omega_c=d Tr(f), whose
normal residues are all zero. This proves R(c)=0. Signs in (2.2) are the
usual d(a dP+b dQ)=(D_U b-D_V a)dP wedge dQ.

### Sufficiency, including the rational-to-polynomial-source adapter

Suppose R(c)=0. The rational closed-form theorem in A0-13 gives f in A[1/d]
with Omega_c=df. We must not assert that any element of A[1/d] is a trace.
Instead pass to the actual quotient Q=A[1/d]/T. Its support is finite by
A0-13's smooth-divisor calculation. Both partial derivatives of the class
[f] are zero because the coefficients of df are in T. The elementary
point-module lemma gives H^0_dR(Q)=0. Therefore [f]=0 and f belongs to T.
By definition of the ONE actual T there is g in B with Tr(g)=f.
Then

    beta=eta_c-dg

is an actual polynomial form with Tr(beta)=0 and d beta=c dx wedge dy.
This proves all implications in (2.2), with no analytic primitive, arbitrary
local branch selection or assumption of multiplicative closure of T.

### Surjectivity and comparison with finite frames

A0-13 constructs polynomials a_i,b_i with traces h_(i,U)/h_i,h_(i,V)/h_i.
Put beta_i=a_i dP+b_i dQ and c_i=D_U b_i-D_V a_i. The difference
eta_(c_i)-beta_i is closed polynomial, hence exact polynomial. Tr(beta_i)
is d log h_i. Thus R_j(c_i)=delta_ij. This proves surjectivity and (2.3).
It uses a finite polynomial frame as the witness, not a hypothetical
arbitrary rational source element.

The same comparison works for every finite source-kernel form beta_a of
A0-11: if Tr(beta_a)=d log b_a and d beta_a=c_a dx wedge dy, then

    R_i(c_a)=ord_(h_i)(b_a)=m_(h_i) ord_(h_i)(a).             (2.4)

Thus the canonical evaluator recovers the actual ramification-weighted
missing-sheet numbers in the finite determinant. It does NOT set them to
zero. In particular, a chosen all-missing source-kernel class has a strictly
positive entry at each actual missing target component.

## 3. Precise distinction between the two primitive spaces

For c in Hsat_0, R(c)=0 is necessary for an Hsat_0 primitive but is not
sufficient. It proves only a K0 primitive. A0-10/11 supplies exact
same-image combinations with

    sum_(j:h_j=h_i) f_j lambda_j=0

whose scalar residues vanish and whose curvature is exact in K0, while their
individual missing-component classes remain nonzero in H^2(Hsat_0).
Those scalar-blind classes must not be dropped when using (2.2).

No A0-07 global curve-extension theorem or a dimension formula for all of
H^2(Hsat_0) is needed for RP. The inputs are precisely A0-13's algebraic
trace equality, point lemma, finite-frame preimages and rational H1 proof.

## 4. A genuine annihilation theorem for integral source brackets

The next statement is proved independently of R(c)=0; it supplies an explicit
primitive in the STRONGER restricted module.

**Theorem IB.** For every pair s,t in the ACTUAL integral normalization S,

    q_st=Tr(J(s,t)) belongs to A,
    c_st=J(s,t)-q_st/mu belongs to Hsat_0,
    [c_st]=0 in H^2_dR(Hsat_0).                              (4.1)

Here s,t and all displayed coefficients are original polynomials. The proof
gives the polynomial Hsat_0-valued primitive, not just scalar residue
vanishing. Finite C-linear sums of these centered brackets are also killed.

First, for each target derivative D, the standard tame calculation gives

    D(S) subset S^vee,
    S D(S) subset S^vee, Tr(S D(S)) subset A.                 (4.2)

To check it, complete a target DVR and split the residue extensions; on a
factor h=z^e, a regular element is sum_(r=0)^(e-1) z^r f_r(h), f_r regular.
A normal derivative has z-order at least 1-e; tangential differentiation is
integral in the chosen tame coordinates. The trace-dual lattice is exactly
z^(1-e)C'[[z]]. The original target derivatives are regular-coefficient
combinations of those two directions at the target DVR. Intersect over all
target divisors, using normality of A for the finite trace dual. This proves
(4.2); it does not claim a SECOND derivative lies in that lattice.

Let lambda=Tr(s dt), a polynomial target one-form by (4.2). Differentiate:

    d lambda=Tr(J(s,t)) dU wedge dV.

The coefficient q_st therefore is in A. Define

    rho_st=s dt-(1/mu) F^*lambda.                            (4.3)

In the Keller coframe, the coefficients of s dt lie in S^vee, hence in
Hsat by A0-05's local fractional-sector inclusion. Those of F^*lambda lie
in A subset Hsat. The trace of rho_st is lambda-lambda=0, so every
coefficient lies in Hsat_0. Its derivative is c_st dx wedge dy. This proves
(4.1) with a literal polynomial primitive (4.3).

The same proof works for arbitrary finite sums of one-forms s dt with both
s,t in S. It applies to target-polynomial multiples of such primitives
because a(P,Q)s is again in S. It does not assert that the quotient
cohomology is an A-module or that target multiplication preserves the image
of its differential.

## 5. The source-Euler anomaly cannot be dropped

For a polynomial c in K0, source differentiation generally leaves K0.
The exact identity is

    Tr(E c)=partial_U Tr(c E(P))+partial_V Tr(c E(Q)).         (5.1)

Indeed E=E(P)D_U+E(Q)D_V, and the Keller derivatives are divergence-free
for dx wedge dy. The source divergence of E is 2, so
D_U E(P)+D_V E(Q)=2. Leibniz and trace commutation yield (5.1), since
Tr(c)=0. The right side has not been shown zero.

A0-14 proves that E preserving any of the relevant modules would already
force polynomial invertibility. Therefore projecting c to its homogeneous
pieces and declaring those pieces trace zero is precisely the missing
preservation step, not an available simplification of (1.3).

In (1.1)--(1.4) no such projection-stability was used: homogeneous pieces are
used only to integrate an ordinary source polynomial, and the full trace is
taken AFTER reconstructing the primitive. This retains all cancellations.

## 6. Why IB does not yet annihilate c_full

The finite-frame curvature is a sum J(h_i,g_i) with g_i in a divisorial
lattice and h_i in its trace dual. Both factors lie in B, but they are NOT
both proved integral over A. For the base normalization frame one half is
in S and the other only in S^vee. The product inclusion
I_D I_D^vee subset S^vee does not repair that gap.

Even in a single tame field h=z^e, a=z^-r, b=z^r satisfy ab=1 while

    a db=(r/e) dh/h.

This has a nonzero logarithmic residue for r!=0. It is a local algebra
control, not a polynomial source with nonconstant units. In the whole plane
an individual identity ab=1 would force a,b constant, but the finite frame
only supplies a SUM sum_i g_i h_i=1. Cancellations among nonconstant products
are allowed. For example, an arbitrary polynomial row g=(1,x),
h=(1-xr,r) has sum gh=1 and sum h dg=r dx, with arbitrary curvature -r_y.
It is NOT a trace-dual field basis, and cannot be used positively; it tests
exactly why the sum identity and constant units alone are insufficient.

Thus the attempted extension

    both factors polynomial and their products trace-regular
       => integral-bracket primitive (4.3)

is not proved. The precise extra input would be a decomposition of the
SPECIFIC c_full into the centered integral brackets of IB plus already
restricted boundaries, or a different source argument. No such decomposition
is asserted. This is the first remaining gap, not a claim of A0 completion.

## 7. Exact controls and finite Luna tasks

* For a monomial c=x^a y^b, (1.2) reads
  d[c(x dy-y dx)/(a+b+2)]=c dx wedge dy. Recompute for symbolic nonnegative
  a,b; finite a,b<=4 are checks only, not the universal proof.
* The triangular automorphism P=x,Q=y+x^2 gives E(P)=x,E(Q)=y+2x^2 and
  -E(Q)dP+E(P)dQ=x dy-y dx. Its trace kernel is zero, so no boundary class
  is manufactured.
* For the actual non-Keller F_2=(x,y+xy^2), put w=xy and c=1+2w=J(F_2).
  Its quadratic conjugation is w->-1-w, so Tr(c)=0. The source canonical
  primitive still satisfies d eta_c=c dx wedge dy, but this equals
  dP wedge dQ, whose trace is 2 dU wedge dV, NOT zero. Hence (1.4) fails
  exactly without J=1. This catches an erroneous coefficient trace which
  forgets the Jacobian weight on two-forms.
* In the exact-J=1 localized family U=t^2-t,
  B_*=C[t,t^-1,(2t-1)^-1,V], a regular source logarithmic form such as
  -dt/t has nonzero logarithmic trace but zero curvature. The original
  polynomial H^1 argument is unavailable. In fact partial_V integrates
  every polynomial-in-V trace-zero coefficient inside K0, so its H^2(K0)
  vanishes; one must not substitute this localization into the C^r theorem.
* In the nodal module T=A[1/U]+A[1/V], f=1/(UV) is not in T and neither
  of its partial derivatives is in T. It is not a counterexample to the
  primitive-lift argument, which requires BOTH derivatives in T. Test the
  zero-horizontal-vector lemma on the mixed principal-part quotient.
* P=x+x^2y alone has no supplied polynomial mate and no trace/coframe for
  this construction. The reviewed relative torsion is not K0.

RP-L1 check (1.1) in both coframes, including all constants and signs.
RP-L2 verify closedness with the full trace, not termwise homogeneous traces.
RP-L3 rebuild necessity AND sufficiency, especially f in T inferred from
H^0(A[1/d]/T)=0 before choosing an original polynomial g.
RP-L4 compare residues of all finite-frame basis classes and the exact
missing-sheet weights (2.4); preserve same-image scalar-blind classes.
IB-L1 independently prove (4.2) at all ramification/residue degrees and
codimension-two descent; do not assume derivations preserve S.
IB-L2 verify every coefficient of (4.3) is Hsat_0 and differentiate it.
CTRL-L1 replay the non-Keller c=J control and the localized H^1 control.
SCOPE-L1 keep the integral-bracket subspace distinct from all polynomial
brackets or all dual-frame curvatures; do not claim a c_full decomposition.

The only imported classical local trace statement is the tame different
exponent e-1; it is also computed by the trace-dual basis of
1,z,...,z^(e-1). Stacks 0BVH/0BTC provide the trace/codifferent terminology;
A0-13 proves the rational-form and point-module facts used by RP. No new
analytic comparison or C0/E theorem is imported.

No CAS, gate, Lean or fresh independent review was executed. All displayed
controls are paper derivations. A0 remains open at the independent
restricted-primitive/source-realization implication.
