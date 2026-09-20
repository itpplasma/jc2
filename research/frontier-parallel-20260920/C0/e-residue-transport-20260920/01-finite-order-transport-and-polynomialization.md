# E continuation: finite-order bounded transport and polynomialization

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Initial live main: `b88f912899d862616bd492dee3956b947859a9d1`.
Dependency and pre-write main: `b7fa714bcdd382c4bdcf29d478c34945f61e54f5`,
resolved twice. The comparison added E-GENERIC/07--08 and their scoped
review, A0/D0 material, and dashboard changes, not changes to the full
curve or residue-space inputs below. The projective-motion consumer is
not assumed as a source producer.

The user continued lane E. This file remains in the original C0 write
scope. It consolidates the bounded-reduction calculation previously
supplied only as attachments and proves two additional statements: an
exact finite stopping criterion and a source-polynomial adapter for
EVERY FINITE correction chain. Neither is a universal existence theorem
for the chain. No CAS, gate, Lean, or independent-review run is claimed.

## 1. Fixed source, complete divisors, and two different traces

Let k=C(t), delta=d/dt, and let C/k be smooth, projective and geometrically
integral. Let q be nonconstant. Fix the COMPLETE reduced boundary Sigma of
an affine open U, containing all q-poles and all zeros of dq. We use the
following local descriptions after finite normal separable splitting, with
the uniquely extended delta and EVERY conjugate point retained:

    q=alpha_b+z_b^e_b * unit       at finite omitted b, e_b>=1;
    q=z_a^(-m_a) * unit           at a pole a, m_a>=1.

Set

    E=sum_a m_a a, Z=sum_b e_b b,
    K_q=div(dq)=Z-E-Sigma,
    F=L(K_q+Z-E)=L(2K_q+Sigma),
    Acal=L(K_q+Z).

Assume Z is nonempty. Before splitting, degrees and residue sums use
[kappa(p):k]. Unramified omitted points e_b=1 are NOT removed.
The exact function bounds are

    f in F:     v_b(f)>=1-2e_b, v_a(f)>=2m_a+1;
    a in Acal:  v_b(a)>=1-2e_b, v_a(a)>=m_a+1;

and regularity at every other point. Multiplication by dq identifies
Acal with H0(C,omega_C(Z)), and L(K_q) with H0(C,omega_C).
Let D0 extend delta to k(C) with D0(q)=0, and let Dq(q)=1, Dq(k)=0.
Finite separability gives these derivations and [D0,Dq]=0.

In the source application, all this is constructed AFTER the recorded
initial target reduction from one polynomial Keller pair:

    S=C[x,y], t=P, q=Q, J(P,Q)=1,
    B=(C[P] minus {0})^(-1) S=O(U).

The finite surface normalization and its ORIGINAL open source determine
Sigma, including every finite missing point and every q-pole. No new
source localization other than the indicated base localization is made.

Let Delta(t,T) in k[T] be the monic squarefree polynomial of DISTINCT
finite omitted VALUES and let d=deg_T Delta>=2. Define the finite etale
VALUE algebra

    V=k[T]/(Delta),  tau=Tr_(V/k),
    c=-Delta_t/Delta_T mod Delta,
    nabla(v)=delta_t(v)+c partial_T(v) mod Delta.       (1.1)

Delta_T is invertible in V. Nabla is the unique derivation extending
delta, so tau(nabla v)=delta(tau(v)). This value algebra is NOT the finite
surface normalizer, NOT the source field extension, and NOT a replacement
for the individual omitted points.

For f in F aggregate its individual residues ONLY as follows:

    rho(f)(alpha)=sum_(b:q(b)=alpha) Res_b(f dq).       (1.2)

This Galois-equivariant tuple defines rho(f) in V. Before splitting the
summands are relative residue-field traces, followed by the trace to k
when forming tau. The q-ramification factors are already in Res(f dq);
no extra e_b is inserted. Residues among points sharing a value can cancel.
We make no claim to distinguish that kernel by this value observable.

Write Tr_src for the DIFFERENT field trace k(C)/k(q). Local tame trace
shows that Tr_src(f) has at most simple poles at the alpha and vanishes
to order at least three at q=infinity. Indeed finite exponents >=1-2e
have first possibly surviving multiple of e equal to -e; infinite
exponents >=2m+1 have first possibly surviving multiple of m at least 3m.
Retained points contribute no poles. Thus

    Tr_src(f)=sum_alpha rho(f)(alpha)/(q-alpha),
    tau(rho(f))=tau(T rho(f))=0.                      (1.3)

In particular Tr_src(f)=0 iff rho(f)=0. The two equalities also follow
from the global residue theorem for f dq and q f dq; both have no pole
at any q-pole under the stated bounds.

## 2. One bounded step: complete proof of the scalar criterion

For f in F define

    Lambda(f)=tau(c rho(f))
             =sum_b Tr_(kappa(b)/k)(delta(alpha_b) Res_b(f dq)).

A STRICT bounded step is

    D0 f=g+Dq a,       g in F, a in Acal.              (2.1)

**Lemma BH.** Such a step exists iff Lambda(f)=0. Its possible a form a
torsor under L(K_q). In every such step rho(g)=nabla(rho(f)).

Proof. At a split point use coefficientwise delta_z fixing z. Then

    D0(z)=-(delta_z q)/q_z,
    (D0 f)dq=delta_z(f dq)-d_C(f delta_z q).           (2.2)

At finite b, delta_z q=delta(alpha_b)+O(z^e). The required bound on g is
equivalent to

    a+delta(alpha_b) f=O(z^(1-e)),

or, intrinsically, to the COMPLETE differential principal-part equation

    pp_b(a dq)=-delta(alpha_b) pp_b(f dq).             (2.3)

For necessity, differentiating any negative term below degree 1-e gives
a nonzero term of degree below -e. The O(z^e) correction in delta_z q
cannot remove such a term. This also proves sufficiency and includes e=1.

The principal parts of a differential with poles bounded by nonzero Z
are realizable exactly when their total residue is zero. To verify this
interface: their full space has dimension deg Z, while Riemann--Roch gives
h0(omega_C(Z))-h0(omega_C)=deg Z-1. The image has zero total residue and
the residue functional is nonzero. Hence that image is its entire kernel.
The sum prescribed by (2.3) is -Lambda(f). Differences of solutions are
holomorphic differentials, proving the torsor statement.

At a q-pole of order m, D0(z) has order >=1. Thus D0 preserves the bound
v(f)>=2m+1; v(a)>=m+1 implies v(Dq a)>=2m+1. At other points dq is a unit.
There is consequently no omitted infinity or interior condition in (2.1).
Finally residues in (2.2) differentiate coefficientwise, while d_C a has
zero residues. This gives rho(g)=nabla rho(f). The equations descend by
finite-dimensional linear algebra, retaining every conjugate. QED.

This proof uses only classical complete-curve residue/Riemann--Roch
identities. It does not use the conditional C0 intersection-homology
trace-image theorem.

## 3. Finite stopping theorem, rather than an infinite hierarchy

A strict chain of length N starting at f means

    f_0=f, f_1,...,f_N in F, a_0,...,a_(N-1) in Acal,
    D0 f_i=f_(i+1)+Dq a_i for 0<=i<N.                 (3.1)

Length zero imposes no step. For n>=0 set

    H_n=span_k{1,T,nabla T,...,nabla^n T} subset V.

Thus H_0=span{1,T}. Define

    K_flat=H_(d-2)^perp
      ={r in V: tau(v r)=0 for every v in H_(d-2)}.   (3.2)

Perpendicularity uses the nondegenerate etale-algebra trace pairing,
not a Hermitian inner product.

**Theorem FT.** For f in F with r=rho(f):

(a) A strict chain of length N exists iff

    tau((nabla^j T) r)=0 for j=0,...,N.               (3.3)

The additional equation tau(r)=0 is automatic from (1.3).

(b) H_(d-2) is nabla-stable. K_flat is the largest nabla-stable k-subspace
of W={r:tau(r)=tau(T r)=0}.

(c) The following are equivalent: a chain of length d-2 exists; r belongs
to K_flat; chains of every finite length exist. Hence any failure is
witnessed within at most d-2 strict steps. This is an exact cutoff, not a
search cap.

Proof of (a). A successful chain has residues r_i=nabla^i r by BH. The
next step is possible precisely when tau(c r_i)=0, equivalently when
nabla^(i+1) r remains in W, because

    delta tau(T r_i)=tau(c r_i)+tau(T nabla r_i).

It follows inductively that (3.1) is equivalent to nabla^i r in W for
0<=i<=N. Repeated use of

    delta tau(uv)=tau((nabla u)v)+tau(u nabla v)

shows this is equivalent to (3.3). Explicitly the triangular collection
of equations tau((nabla^j T)(nabla^l r))=0 for j+l<=N follows from
 either boundary row of that triangle by differentiating and subtracting
the neighboring already known entry. This supplies both directions,
without treating delta as a k-linear map.

For (b), if H_n=H_(n+1), differentiation of its displayed generators and
of arbitrary k-coefficients shows H_n is already stable; all later H_m
are equal. Otherwise its dimension increases by one at every step.
Starting with dimension two in the d-dimensional algebra, it is stable
by n=d-2 at latest. Trace compatibility then makes its perpendicular
stable. Every stable subspace contained in W is perpendicular to all
nabla^j T, by differentiating its pairings, hence contained in K_flat.
For (c), (a) and (b) give all scalar conditions, and BH constructs each
next correction. Only the residues enter its obstruction, so choices of
holomorphic corrections cannot change the answer. QED.

The finite certificate is particularly simple: compute c in V, then
h_0=T, h_(j+1)=delta_t h_j+c partial_T h_j mod Delta. The rows
1,h_0,...,h_(d-2), paired by tau with r, decide (3.2). This is NOT the
unproved full Riemann--Roch basis assertion from the original E subtest:
BH was proved on the full spaces first, and V is the exact residue
quotient on which its obstruction factors.

## 4. Source polynomialization of every finite chain

**Theorem FP.** In the actual polynomial Keller setting of Section 1,
EVERY supplied finite chain (3.1) can be converted into a chain all of
whose f_i and a_i are original polynomials, after multiplying its initial
f by one nonzero polynomial s(P). The generic pole bounds and the exact
number of achievable strict steps are preserved.

Here is the explicit adapter; merely clearing each denominator separately
would give a false differential equation. Define

    F_j=sum_(l=0)^j binom(j,l) s^(j-l)(P) f_l,
    A_j=sum_(l=0)^j binom(j,l) s^(j-l)(P) a_l,          (4.1)

where s^(m) denotes the m-th ORDINARY DERIVATIVE of s, not its power.
There is an s for which F_0,...,F_N,A_0,...,A_(N-1) all belong to S, and

    D0 F_j=F_(j+1)+Dq A_j, 0<=j<N,   F_0=s(P)f.     (4.2)

Proof. The divisor bounds make every f_l,a_l regular on U, hence they
lie in B=(C[P] minus {0})^(-1)S. Only finitely many denominators occur.
For each root c of those denominators choose the zero multiplicity of
s at c at least N plus the largest denominator multiplicity. Derivatives
s^(m), m<=N, still clear all those denominators. This proves polynomiality
in (4.1). The spaces F,Acal are k-vector spaces, so their generic bounds
are preserved under these linear combinations.

Apply D0 to (4.1), use D0(P)=1, Dq(s(P))=0, insert (3.1), and use Pascal's
binomial identity. The terms containing the f_l are exactly F_(j+1),
while the remaining terms are Dq A_j. This proves (4.2) on the original
polynomial ring, not only at a formal branch.

For preservation of stopping order note that rho(F_0)=s r, so

    tau((nabla^j T) rho(F_0))=s tau((nabla^j T)r).

A nonzero s in k cannot change which of these rational functions vanish.
Theorem FT proves the assertion. QED.

FP clears only a FINITE chain. It does not produce one scalar clearing
an infinite chain, extend a vector field across every finite value, or
multiply D0 itself by s. Every zero of s remains in the specialization
record. No assertion that a witness was polynomial BEFORE this operation
is permitted.

## 5. Exact controls and distinctions

**Nodal value-curve control.** Take

    Delta=T^3-2T^2+T-t^2.

Its normalization is t=w(w^2-1), T=w^2. In V,

    c=[4T^2-(4+18t^2)T+12t^2]/[t(4-27t^2)],
    (3T^2-4T+1)c=2t mod Delta.

The coefficient of T^2 is nonzero, so 1,T,c form a basis and K_flat=0.
Every F-section with nonzero Tr_src fails its first strict step. This is
an exact value-algebra calculation, NOT a Keller realization of the node.
Both t=0 and 4-27t^2=0 remain in its denominator record.

**Isotrivial control.** For Delta=T^n+t, c=T/(nt), so H_0 is already
stable and K_flat=W. Every F-section admits strict chains of every finite
length in the localized hyperelliptic realization. The poles at t=0 and
the nonplane source are not erased. Thus a nonzero trace alone does NOT
force finite-step failure without the actual row-rank computation.

**Zero aggregate.** Different omitted points with the same value can have
opposite residues. If rho(f)=0 then FT allows chains of every finite
length, regardless of those individual residues. The theorem does not
kill the source-residue kernel by deduplicating points.

**False scalar clearing.** Replacing f_i,a_i by s f_i,s a_i directly leaves
an unwanted term s' f_i. Formula (4.1) supplies exactly the missing terms.

## 6. Dependencies, literature, and first remaining gap

The full curve setup is the reviewed E logarithmic-lift packet and its
review under `research/r30-general-polar-rules/path-e-high-genus-20260920/`.
E-GENERIC/03 supplies the preceding complete residue-duality context; BH
and FT above are independently written full proofs of the facts used here.
The current quartic pole-tradeoff control and its Luna review were read:
FP does not refute it, since FP permits a parameter multiplier and never
claims to improve a prescribed boundary pole bound without one.

Classical primary background: Stacks, Algebraic Curves, tag 0B5B
(Riemann--Roch and curve duality), and tag 0C1B (characteristic-zero
ramification/differential orders). They are used only on the stated smooth
projective curve, with residue degrees retained. No historical novelty is
claimed for differential cyclic-span arguments or Leibniz's rule.
https://stacks.math.columbia.edu/tag/0B5B
https://stacks.math.columbia.edu/tag/0C1B

The removed interface ambiguity is FINITE-CHAIN polynomial descent: its
exact adapter is (4.1), rather than an assertion that generic solutions
are already polynomial. The stopping problem is now finite and exact.
The red parent R30_E_GENERIC_KELLER_COMPATIBILITY remains OPEN. Nothing
above proves that a nonzero trace residue belongs to K_flat for the
actual Keller source, or constructs the generic logarithmic lift. The
next packet determines K_flat using the actual projected boundary curve,
not the sheet group of F or an anonymous cover.

Finite Luna obligations: rederive (2.2)--(2.3), especially e=1 and all
infinity bounds; check the two trace conventions; reconstruct the triangular
pairing argument and cutoff d-2; verify (4.1)--(4.2) including derivative
orders and original-source denominators; replay both value-algebra controls;
and confirm that finite polynomialization is not infinite extension.
All results remain AUTHOR-PROOF until that review. Shared dashboards and
literature ledgers are untouched; integration proposals will be separate.
