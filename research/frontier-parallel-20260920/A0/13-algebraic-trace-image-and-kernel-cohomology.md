# A0-13 — Algebraic trace-image identity and complete trace-kernel cohomology

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Historical novelty: **NOVELTY-UNRESOLVED**.

Initial live main in this continuation: `0b29f37d47a931aa0812acb6a8a42151d15ba253`.
Original pre-write refresh: `b3543966b38486504e53e605f72135169e770931`.
The comparison adds C0/E material, not changes to A0-04/05/09/10/11.
This integrates the previously delivered but unpushed algebraic trace-image
attachment. It does not claim that the earlier local artifact commits were
remote commits. A0-12's source-kernel review and the live PLAN were read.
Only the authorized A0 directory is written; no dashboard is promoted.

Repair checkpoint: `b8db915e193164d7888dc6a4f56e4307e4105d0e`.
The incoming `14-luna-review-algebraic-trace-image.md` accepts the stated
results with a required finite-flat proof repair. Section 2 now inserts that
Cohen--Macaulay/Auslander--Buchsbaum argument explicitly, rather than relying
on height-one information alone. The same argument was already supplied in
A0-14 Section 9. No theorem or hypothesis is strengthened by this insertion;
no independent review of this edited version is claimed.

## 1. Quantified result and exact dependency change

Let P,Q in B=C[x,y] satisfy J(P,Q)=1. Set

    A=C[P,Q]=C[U,V], K=Frac(A), L=Frac(B), mu=[L:K],
    S=integral closure of A in L,
    D_A=A<partial_U,partial_V>.

Use the ACTUAL open immersion Spec(B)->Spec(S) and the finite normalization
map Spec(S)->Spec(A). Let E_j be all missing height-one components. Let
h_1,...,h_r be distinct irreducible equations of their target images and set

    d=product_i h_i (d=1 when r=0),
    T=Tr_(L/K)(B),
    Tlog=A+D_A*(d_U/d)+D_A*(d_V/d),
    K0=ker(Tr:B->T).

These are additive differential modules, not asserted subrings. The D_A
action on B uses D_U=Q_y partial_x-Q_x partial_y and
D_V=-P_y partial_x+P_x partial_y. They commute and preserve B.

**Theorem T.** For every such source,

    T=Tlog inside A[1/d].                                      (T)

**Theorem K.** With unshifted de Rham complexes in degrees 0,1,2,

    H^1_dR(T)=direct_sum_i C[d log h_i],
    H^2_dR(K0)=K0/(D_U K0+D_V K0) ~= C^r.                     (K)

The finite-frame construction below supplies polynomials a_i,b_i in B with
Tr(a_i)=h_(i,U)/h_i and Tr(b_i)=h_(i,V)/h_i. The classes of

    c_i=D_U b_i-D_V a_i

are a basis of the second group. Changing preimages changes c_i only by a
boundary in K0. No degree bound for constructing unspecified source data is
claimed.

The proof of (T) DOES NOT use the Brylinski--Kashiwara/Torrelli
minimal-intersection-module theorem, analytic-to-algebraic comparison,
holonomicity, or A0-07 exceptional-point extension. It gives an alternative
algebraic proof of the equality in C0/02, not the additional identification
with an intersection-complex module or the point-cokernel multiplicities.
It does not annihilate any nonzero class in (K), prove trace regularity, or
close A0. This is a dependency bypass, not a terminal JC2 theorem.

## 2. Actual finite polynomial logarithmic preimages

Fix an actual missing E over h_i, and put f=[C(E):C(V(h_i))]. Its height-one
prime I=p_E is the rank-one reflexive ideal O_X(-E) in the normal affine S.
It is finite over S and over A. We prove finite local freeness over A with
codimension two INCLUDED. The normal surface S is Cohen--Macaulay. A coherent
reflexive S-module I has depth two at every closed point and is therefore
maximal Cohen--Macaulay there. At a maximal target ideal m, the two regular
parameters of A_m form a system of parameters in every S_q above m: the
finite fiber is zero-dimensional and dim S_q=2. They are consequently
I_q-regular. Regularity can be checked at all these localizations, giving
depth_(A_m) I_m=2. Auslander--Buchsbaum over the regular local ring A_m
makes I_m free. The same reasoning applies to S itself. Thus I and S are
finite locally free A-modules, not merely locally free in codimension one.
Quillen--Suslin makes them free over A, of rank mu. This is the repaired
finite-divisorial adapter of A0-10, at D=-E; no freeness of B over A is
assumed. Height-one lattices are used below to compute determinants, not as
a substitute for this depth argument.

Trace duality identifies I^vee={z in L:Tr(zI) subset A} with Hom_A(I,A),
and likewise for S. BOTH halves of these frames lie in the original B.
Indeed I subset S subset B. At every source divisor, I is the integral
lattice of a retained normalization DVR, and that DVR is unramified because
the actual source map is etale. Its trace dual is integral. An element of
I^vee is therefore regular at EVERY height-one source divisor. Normality
of B gives I^vee subset B. The same proves S^vee subset B. No assertion
that derivations preserve S or its codifferent is made.

Choose A-bases (p_a),(g_a) of I,S and their trace-dual bases (q_a),(k_a).
All entries are original polynomials. Define

    alpha_I=sum_a q_a dp_a, alpha_S=sum_a k_a dg_a,
    beta_E=alpha_I-alpha_S.

If C represents I->S, the trace Gram determinants satisfy
G_I=C^t G_S C. For any basis g and its trace dual k, differentiation of its
Gram matrix gives

    Tr(sum_a k_a dg_a)=(1/2)d log det(G_S).

In detail, for either lifted derivative write Dg=g Gamma over K. Then
D G_S=Gamma^t G_S+G_S Gamma, and the determinant derivative is
2 tr(Gamma)=2 Tr(sum_a k_a Dg_a). Therefore

    Tr(beta_E)=d log det C.                                  (2.1)

At the target DVR h_i, the length of S/I is f: the only nonzero localized
factor is one residue layer at E. At every other target height-one prime
the length is zero. In particular this is f, NOT e*f. Smith determinant
lengths and unique factorization in A give det C=c h_i^f, c in C*.
Hence

    Tr(beta_E/f)=d log h_i.                                  (2.2)

Express beta_E/f=a_i dP+b_i dQ in the polynomial Keller coframe. Both
coefficients lie in B and have the traces stated in Section 1. Summing over
the distinct target images gives polynomial preimages of d_U/d,d_V/d.
Trace commutes with the Keller derivatives by uniqueness of extension of
field derivations through finite separable extensions. Thus Tlog subset T.

This reconstructs the only portion of A0-10 needed here. Missing components
with the same image were not identified; only their scalar logarithmic forms
agree after the indicated f normalization. The sign is opposite to the
O_X(+E) convention used for beta_(E) in A0-10.

## 3. Source trace support and source top-form exactness

A source polynomial trace is regular at every target height-one prime with
no missing branch: the actual localized source there is the finite integral
normalization. Thus its rational trace has finite poles only among the h_i,
and unique factorization gives T subset A[1/d]. This does not discard
isolated omitted points or assume that the original source map is proper.
Also A subset T by Tr(a/mu)=a.

Every polynomial top form on the whole source plane has a polynomial
primitive. For b in B write a primitive of b dP wedge dQ as
rho=u dP+v dQ, u,v in B. Then b=D_U v-D_V u. Taking trace gives

    T=partial_U T+partial_V T.                                (3.1)

Every D_A-module quotient N of T therefore satisfies

    N/(partial_U N+partial_V N)=0.                            (3.2)

Only the WHOLE polynomial plane supplies (3.1). It is not applied without
proof to a localized source.

## 4. Finite-point module lemma, without coherence assumptions

**Lemma.** If N is any left D_A-module whose A-module support lies in a
finite set of closed points, then

    H^0_dR(N)=H^1_dR(N)=0,
    H^2_dR(N)=direct_sum_p W_p,
    W_p=ker(U-U(p)) intersect ker(V-V(p)) in N_p.              (4.1)

If N is nonzero then some W_p is nonzero. Neither finite A-generation nor
finite D_A-generation is required.

For each n in N, the cyclic A-module An is finite and is supported on those
points. Chinese remainders decompose it into its point-primary parts. The
union gives the same decomposition of N. Derivatives preserve each part:
if m_p^k n=0 and a in m_p^(k+1), then

    a partial_U n=partial_U(a n)-(partial_U a)n=0,

and similarly for partial_V. Translate one point to u=v=0. Both u and v act
locally nilpotently. If u^(N+1)m=0, put w_N=(-1)^N u^N m/N!. This lies in
ker u, and m-partial_u^N w_N has lower u-nilpotence order. Induction yields
m=sum_j partial_u^j w_j with u w_j=0. Uniqueness follows by applying the
highest power of u, using u partial_u^j w=-j partial_u^(j-1)w.
The kernel of u is stable under v,partial_v. Repeating gives

    N_p=C[partial_u,partial_v] tensor_C W_p.                  (4.2)

The unshifted de Rham complex is now the cochain Koszul complex for
multiplication by the two polynomial variables partial_u,partial_v. It has
only top cohomology, the constant coefficient W_p. Each element involves
finitely many coefficients, so this holds for an arbitrary vector space
W_p. The nilpotence argument also proves W_p is nonzero when N_p is nonzero.
This proves (4.1). Combining it with (3.2) shows that T has no nonzero
finite-point-supported D_A-module quotient.

## 5. Algebraic completion of the trace-image equality

At a point outside d=0, (Tlog)_p=A_p[1/d]. At a smooth point of the REDUCED
curve d=0, suppose d_U is a unit in A_p. Then 1/d belongs to (Tlog)_p.
The localized module is stable under xi=d_U^-1 partial_U, and xi(d)=1.
Therefore xi^n(1/d)=(-1)^n n!/d^(n+1), so (Tlog)_p=A_p[1/d]. The d_V
case is identical. Differentiating localization denominators keeps them
invertible; no finite-generation assumption was used.

The singular locus of a reduced plane curve in characteristic zero is
finite. Explicitly, a height-one factor h dividing d only once cannot divide
both d_U and d_V: reduce the derivatives modulo h and use a nonzero
characteristic-zero derivative of the irreducible h. Thus no curve is in
V(d,d_U,d_V).

We proved Tlog subset T subset A[1/d], with equality locally off that finite
set. Hence T/Tlog has finite point support. It is a quotient of T, so the
lemma and (3.2) give T/Tlog=0. This proves (T), including every singular
finite point. The OTHER quotient A[1/d]/T need not be zero.

No analytic factorization, singularity classification, local-system
extension, intersection module, or holonomicity theorem entered this proof.

## 6. Algebraic H1 of the target complement

For any reduced d with irreducible factors h_i,

    H^1_dR(A[1/d])=direct_sum_i C[d log h_i].                  (6.1)

Here is a rational-function proof. For a closed rational one-form
omega=a(U,V)dU+b(U,V)dV, partially fraction a in U after a finite normal
extension of C(V) splitting its poles. At a moving pole U=rho(V), the
simple-pole coefficient of partial_V a is the V-derivative of its residue;
partial_U b has no simple-pole coefficient. The residues are consequently
constants of the finite one-variable function field, hence lie in C.
Galois invariance makes them equal at all roots of an irreducible U-factor.
Subtract these constants times its logarithmic differential.

The remaining dU coefficient has no simple poles, so integration of its
polynomial part and higher-order fractions has a rational antiderivative.
Average over the finite normal extension to descend it to C(U,V). Subtract
that exact differential. Closedness leaves g(V)dV, whose ordinary partial
fractions are a rational exact form plus constant logarithmic forms of
vertical factors. Clearing rational V-coefficients of the former U-factors
only adds such vertical logarithmic forms. Thus

    omega=df+sum_H c_H d log H,

with rational f and finitely many irreducible polynomials H.

An exact rational differential has zero normal residue. If omega has poles
only on d=0, all c_H outside d vanish. The remaining df has no pole outside
d. A pole of f of order m>0 there would produce a normal pole of df of
order m+1 with nonzero leading coefficient. Hence f has no such pole and
belongs to A[1/d]. Independent normal residues of the h_i prove (6.1).
This calculation does not require a regular extension to projective space;
polynomial parts are integrated rather than dropped as infinity terms.

## 7. Complete trace-kernel cohomology and polynomial representatives

Let Q=A[1/d]/T. The smooth-point calculation makes Q supported at the finite
singular set. Section 4 gives H^0(Q)=H^1(Q)=0. The long exact sequence of
0->T->A[1/d]->Q->0 therefore identifies

    H^1_dR(T)=H^1_dR(A[1/d]).

By Section 2 all coefficients of d log h_i already belong to T. The sequence
0->K0->B->T->0, together with polynomial H^1(B)=H^2(B)=0 in the Keller
coframe, identifies H^1(T) with H^2(K0). Its connecting morphism is exactly
c_i=D_U b_i-D_V a_i. This proves (K) and choice independence.

All complexes have degrees 0,1,2. No perverse or dimension-shifted convention
is hidden here. H^2 of the restricted K0 is NOT H^2 of B.

If s actual missing components lie over r distinct target images, the map
from the A0-10 component classes to H^2(K0) is the r-by-s matrix with entry
f_j when E_j maps to h_i, and zero otherwise (with the common sign convention
fixed as in Section 2). It is onto and its kernel is

    sum_(j:h_j=h_i) f_j lambda_j=0 for every i.

Its kernel dimension is s-r. When the sums vanish, the corresponding sum of
polynomial beta_E already has trace-zero coefficients and is a K0-valued
primitive. It need not be Hsat_0-valued. A0-11 proves the same transfer on the
constructed finite-dimensional subspace; (K) additionally proves that the
image is the ENTIRE H^2(K0), without a C0 intersection-module input.

## 8. Controls and failure boundaries

* Automorphisms: S=A=B, d=1, T=A, K0=0; all statements have zero obstruction.
* For d=UV the module generated by the logarithmic derivatives is
  A[1/U]+A[1/V]. Its quotient in A[1/(UV)] is the nonzero point module of
  mixed negative powers. The product of 1/U and 1/V is NOT in that module.
  This is a module control, not an assertion of a Keller nonproper cross.
* The curve-supported module (C[U,U^-1]/C[U]) tensor C[V] has zero top
  derivative coinvariants but is nonzero. Finite POINT support in Section 4
  is essential; deleting that hypothesis invalidates the lemma.
* F_m=(x,xy^m+y) has actual poles but a nonconstant source Jacobian. At m=2,
  the frame difference is y dx/(1+2xy), not a polynomial source form.
  Neither the global polynomial D_A action nor the dual-source adapter may
  be imported into that control.
* The exact-J=1 localized source U=t^2-t,
  B_*=C[t,t^-1,(2t-1)^-1,V] has nonzero H^1. A logarithmic form can be
  regular there without a polynomial primitive. It is not B=C[x,y].
* P=x+x^2y alone provides no polynomial mate, Keller coframe or two-coordinate
  trace map for this theorem. Its relative torsion is a different module.
* Both-polar branches, common-power cancellations, same-image missing primes,
  f_j>1 and unramified e_j=1 are retained. No weighted-initial exclusion was
  used. Exceptional finite points were handled by a module quotient, not
  by assuming local regularity of the source normalizer.

## 9. Finite Luna obligations and exact graph boundary

T-L1 reconstruct the finite prime-ideal/Cohen--Macaulay A-module argument and
BOTH polynomial trace-dual frames; retain f rather than ef and the O_X(-E) sign.
T-L2 verify the Gram derivative and determinant identity globally.
T-L3 prove the arbitrary-size point-module decomposition and all Koszul indices.
T-L4 verify localization of Tlog, reducedness of d, and finiteness of the
singular locus; reject replacement of T/Tlog by A[1/d]/T.
K-L1 reconstruct moving-pole partial fractions, constant residues, vertical
factors, Galois descent and support of the rational primitive.
K-L2 check both long exact sequences and the entire C^r conclusion.
K-L3 test the same-image trace-blind combinations without identifying K0
with Hsat_0.

Proposed effect, pending review of the repaired version: remove the
analytic/minimal-intersection comparison as a dependency for C0/02's EQUALITY
T=Tlog and its trace-kernel basis. Do not declare the IC identification, exact
branch-count multiplicities, all singular trace numerator ideals, C0, E or
A0 closed from this alone. The independent restricted-primitive annihilation
remains OPEN.

## 10. Sources and execution

Classical finite-module statements rechecked in primary HTML on this
continuation: Stacks 0AVB (height-one characterization of reflexivity),
0AVT (especially the depth property of reflexive sheaves on normal schemes,
and local freeness on a regular surface), 00R4 (miracle flatness), and
Quillen--Suslin as in Dicks, arXiv:2112.02272v1, Section 6. The source and
codifferent hypotheses are reconstructed in Section 2 and in reviewed
A0-05. The point-module and rational-form results are proved here.
URLs: https://stacks.math.columbia.edu/tag/0AVB ;
https://stacks.math.columbia.edu/tag/0AVT ;
https://stacks.math.columbia.edu/tag/00R4 ;
https://arxiv.org/html/2112.02272v1 . No novelty claim follows from this search.

No CAS, repository gate, Lean or fresh independent review was executed by
this author. An incoming independent review is cited as an upstream record,
not claimed as this author's execution. Direct Git ls-remote failed with
'Could not resolve host: github.com'. Repository writes use the currently
exposed GitHub contents API. Missing local repository/gate execution is not a
PASS. Remote verification and exact commit SHAs are recorded by the
continuation handoff.
