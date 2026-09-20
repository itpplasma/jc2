# E1: a finite boundary-jet obstruction to a logarithmic horizontal lift

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE; reviewed in `04-luna-review.md`.**
Novelty: **NOVELTY-UNRESOLVED**. This is an explicit Riemann--Roch / pointed-curve deformation formulation, not a claim to have invented that theory.
Initial repository read: `20b58140699da4dba686bccd2ebb5761b392cfce`.
Concurrent main reread before integration: `70e6951fbf925557387ba727e7c1948dc3dbbb77`.
Author: ChatGPT frontier session, at the user's request to develop path D.
No independent review or full repository gate is claimed.

`E` denotes the high-genus/infinity research path. It does not rename or delete the existing D counterexample lane. PLAN.md alone schedules work.

## 1. Exact input and distinctions

Let k=C(r), with derivation delta=d/dr. Let C/k be a smooth projective geometrically integral curve. Let q in k(C) be nonconstant, of degree mu. Let S be a finite reduced divisor containing every pole of q and every zero of dq. Put U=C minus S; thus dq is nowhere zero on U. In the Keller application C is the actual compactified generic P-fiber and q=Q, after the explicit irreducible-fiber target change. Do not combine that target change with unchanged RNS degree data.

After a finite separable extension K/k splitting the support of S, retain the unique extension of delta. Work over K below. Nothing assumes that K is a constant field. All degrees and dimensions below refer to this split curve; before splitting, use residue-degree weighted sums.

Write S=S_fin disjoint_union S_inf. For b in S_fin and a in S_inf, in local uniformizers z_b,z_a,

    q = alpha_b + u_b z_b^(e_b),   u_b a unit, e_b >= 1,
    q = v_a z_a^(-m_a),           v_a a unit, m_a >= 1.

The finite values alpha_b lie in K and may move with r. Unramified omitted points (e_b=1) MUST be included. Different omitted points with the same alpha are still different jet factors.

Define effective divisors

    E = sum_(a in S_inf) m_a a,
    Z = sum_(b in S_fin) e_b b,
    s = #S,     deg E = mu.

Let D0 be the unique extension of delta to K(C) with D0(q)=0. Let Dq be the K-derivation with Dq(q)=1. Both exist because K(C)/K(q) is finite separable. In an actual normalized Keller pair with J(P,Q)=1,

    D0 = Q_y partial_x - Q_x partial_y,
    Dq = -P_y partial_x + P_x partial_y.

Their polynomial regularity on the ORIGINAL plane says nothing automatic about regularity at S.

A logarithmic lift means a derivation V extending delta, regular everywhere on C and preserving the ideal of each marked point after splitting. It is an absolute/semilinear derivation, not a K-linear global vector field. Only differences of two such lifts are sections of T_C(-S).

## 2. The jet datum

Define

    j = (delta(alpha_b) mod z_b^(e_b))_b
      in J_Z := direct_sum_b O_(C,b)/(z_b^(e_b)).

The constants here use the K-algebra structure. The datum is independent of the chosen uniformizer. If z is replaced by w=z times a formal unit, the coefficientwise lifts of delta differ by a derivation sending z into (z). Applied to q-alpha=z^e u, this changes its derivative only by an element of (z^e).

Let

    ev: L(E)=H^0(C,O_C(E)) --> J_Z,
        h |--> (h mod z_b^(e_b))_b.

There is no pole of h at any finite point. The obstruction considered here is the finite-dimensional class

    o_log(C,q,S,delta) := [j] in coker(ev).                 (D1)

This is a concrete pointed-family deformation obstruction. It is NOT a claim that the class vanishes for a Keller source.

## 3. The logarithmic-lift theorem

**Theorem.** A logarithmic lift V exists if and only if o_log=0. More precisely, the solution h of ev(h)=j corresponds to

    V = D0 + h Dq.                                        (D2)

**Proof.** Any derivation V extending delta has V-D0=hDq with h=V(q).

At a finite marked point use the coefficientwise derivation delta_0 fixing z. Then

    V(z) = (h-delta_0 q)/q_z.

Since ord(q_z)=e-1 in characteristic zero, V is regular and tangent to z=0 precisely when h-delta_0 q is divisible by z^e. The expansion of q gives delta_0 q=delta(alpha) mod z^e. Thus the condition is exactly the indicated jet equation, also for e=1.

At a pole of q of order m, ord(q_z)=-m-1 and ord(delta_0 q)>=-m. Therefore V(z) belongs to z K[[z]] exactly when ord(h)>=-m. At any other point q_z is a unit, so regularity is exactly regularity of h there. Combining these local conditions gives h in L(E) and ev(h)=j. Conversely those conditions make V regular and tangent everywhere. QED.

The argument is intrinsic: it uses all marked points, not only branch values, and local formal coefficient fields only to compute the invariant jet conditions. An exact implementation may split the points, but must record the extension and every conjugate.

## 4. Uniqueness and the dimension of the missing condition

The complete differential divisor is

    div(dq) = sum_b (e_b-1)b - sum_a (m_a+1)a.

There are no other zeros or poles. Taking degrees gives

    deg Z = mu + 2g - 2 + s.                              (D3)

Consequently

    deg(E-Z) = 2-2g-s.

If 2g-2+s>0 (in particular if g>=2), H^0(C,O(E-Z))=0, so ev is injective. Thus a logarithmic lift, if it exists, is UNIQUE. This is consistent with H^0(C,T_C(-S))=0; it does not prove existence.

Riemann--Roch further gives

    dim coker(ev) = mu+2g-2+s - l(E)
                  = 3g-3+s - h^1(C,O(E)).                (D4)

The exact sequence of O(E-Z) -> O(E) -> O_Z(E) identifies this cokernel with the kernel of

    H^1(C,O(E-Z)) --> H^1(C,O(E)).

Using Dq to identify O(E-Z) with T_C(-S) gives the standard pointed-curve deformation interpretation. A large obstruction space does NOT imply that the distinguished datum j is nonzero. Conversely a small space does not imply solvability.

Finite scalar extension does not change solvability of the original finite linear system when the datum is descended correctly. In the hyperbolic case uniqueness also makes the solution Galois-invariant. Do not average unrelated local lifts or omit conjugate marked points.

## 5. Exact finite certificate contract

Supply a certified basis h_1,...,h_l of L(E), and certified local expansions at EVERY b through order e_b-1. In the split jet bases, let M be their evaluation matrix and v the vector j. Then:

    solvable:   M a = v;
    obstruction: lambda M = 0, lambda v != 0.             (D5)

These are finite exact certificates over K. Basis completeness, full boundary coverage, coefficient-field descent and the identification with the original polynomial source are load-bearing inputs. A rank computation on guessed basis functions or a subset of boundary points is not the theorem.

This differs from constructing a Jacobian mate: q is already supplied, and the unknown h corrects its horizontal lift at compactification boundary points. It does not replace the existing fixed-source mate pencil or duplicate the R28 rational-time criterion.

## 6. What this does and does not accomplish

This supplies an explicit object beyond the slogan 'high genus has finite automorphism group'. It replaces the invalid inference from commuting affine vector fields to a regular compactified connection by a test of the exact missing extension condition.

A solution over K=C(r) controls only the generic marked curve. Its coefficients may have poles at exceptional finite r. Generic logarithmic lifting does NOT imply constant genus of all affine P-fibers; a second, separate extension-across-special-values theorem is required.

The two missing implications for this sufficient route are:

    actual polynomial Keller source => o_log=0;           OPEN
    generic solution => regular lifts across all
      finite exceptional values on one source model.     OPEN

Neither follows from dq being an affine coframe, commuting Keller derivations, finite automorphism groups, Riemann--Roch dimensions, or monodromy bookkeeping alone.

## 7. Sources and verification boundary

Background: The Stacks Project, Algebraic Curves, Riemann--Roch, Section 53.5, Lemma 53.5.2, tag 0B5B:
https://stacks.math.columbia.edu/tag/0B5B
Statement and displayed degree/duality formulas inspected 20 September 2026. The local proof and certificate formulation above are independently written.

Existing source/coordinate hypotheses: docs/irreducible-fiber-genus.md; docs/generic-fiber-mordell-weil.md; reviewed packets 186--188. None of their proof statuses is altered here.

This theorem is an AUTHOR-PROOF until fresh Luna reviews the semilinear local calculation, e=1 boundary cases, weighted degrees, descent and the source application. An author check or a numerical example cannot provide that review. Full repository gate and independent replay are not claimed by this note.
