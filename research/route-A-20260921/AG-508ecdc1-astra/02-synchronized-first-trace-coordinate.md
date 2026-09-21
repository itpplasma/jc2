# Simultaneous pole exposure by one polynomial source coordinate

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; fresh independent review pending.
Initial source 508ecdc1890b4da6847854675929686251cc6aab; last pre-publication ref 49a63bbaa5a71eb7669ae6977bad88978e658a13.

## Exact delta and scope

This is complementary to AP's resonant trace packets and its separately owned simple-pole-coordinate task. We do NOT try to make a valuation have pole order one. Instead, a legal triangular source automorphism amplifies coordinate poles and synchronizes their nonzero traces. The result handles all missing primes, all residue degrees and tied slopes on the same original source. It supplies a first-trace pole witness under nonproperness, not a proof that such nonproperness is impossible.

The older Newton detector and AP's adaptive residue theorem already imply that a coordinate pole is detected by some power. Packet 01 supplies fixed passport exponents and generic linear avoidance. The additional result here is that ONE polynomial coordinate can have its FIRST trace pole simultaneously on EVERY nonproper component, with an explicit finite exponent bound once the actual valuations are supplied. A trace-regularity theorem is still missing.

## 1. Source and finite inputs

Let F=(P,Q):X=A2_C -> T=A2_C be a polynomial Keller pair, and use R=C[U,V] subset B=C[x,y], L/K, mu, and the actual finite normalization S exactly as in packet 01. Assume its complete nonproper divisor D is nonempty. Let the missing primes be M_j, each with normalized valuation w_j, normal index a_j and residue degree f_j over the corresponding C_i.

By packet 01's GL lemma choose lambda so that

    z=x+lambda*y,       w0=y

is a polynomial coordinate pair and m_j=-w_j(z)>0 at every missing prime. Put

    A=lcm_j a_j,
    c_i=sum_(M_j over C_i) f_j,
    C=product_i c_i.

All these are positive integers. Choose an integer T>=1 satisfying

    A*T*m_j > -w_j(w0)  for EVERY missing prime j.       (1)

The finite choice T=max(1, 1+max_j floor((-w_j(w0))/(A*m_j))) works. This bound depends on actual coordinate valuations and is not a universal degree bound.

For each component C_i, complete at its generic point with uniformizer u_i. Set

    s_i=max_(M_j over C_i) m_j/a_j,
    p_i=A*s_i in Z_{>0},
    beta_ij = residue of u_i^(p_i) z^A

in the dominant missing factors attaining s_i. These beta_ij are nonzero in their actual residue fields. Every nondominant factor, including every retained factor, has zero residue after this scaling. Define

    M_i(n)=sum_(dominant j over C_i) a_j Tr(beta_ij^n).    (2)

These are elements of the function field of C_i, not numbers assigned to an abstract cover.

## 2. A simultaneous weighted-moment lemma

**Lemma SM.** For finitely many sequences

    M_i(n)=sum_nu b_i,nu theta_i,nu^n,

where every theta_i,nu is nonzero in a characteristic-zero field extension and every b_i,nu is a positive integer, assume sequence i has at most c_i entries before grouping equal theta's. For EVERY integer T>=1, some ell with

    1<=ell<=C=product_i c_i

satisfies M_i(T*ell)!=0 for ALL i.

Proof. Embed the finitely many coefficient fields and their finite splitting fields in one common algebraically closed extension. This is only an injective scalar extension for testing coefficient nonvanishing; it changes neither the original source field nor its degree or Euler data. For complex curve function fields it can be constructed using independent transcendental parameters and then an algebraic closure.

The product sequence has the expansion

    product_i M_i(T*ell)
      = sum_(nu_1,...,nu_r) (product_i b_i,nu_i)
            ((product_i theta_i,nu_i)^T)^ell.           (3)

There are at most C terms, every base is nonzero, and every weight is a positive integer. Group coincident bases; grouped weights remain nonzero in characteristic zero. If (3) vanished for ell=1,...,C, the weighted Vandermonde lemma of packet 01 would force all grouped weights to vanish. Contradiction. Thus the product is nonzero for one such ell, and all its factors are nonzero. Injectivity of the field embeddings descends this conclusion. QED.

One may alternatively use the minimal polynomial of the finite set of product bases and its nonzero constant term, as in AP's recurrence proof. No assertion about positivity of complex moment values, Skolem--Mahler--Lech theorem, density, or infinite search is used.

After splitting every actual residue extension, (2) has at most c_i entries with weights a_j. Hence SM applies to all components simultaneously.

## 3. The first-trace exposure theorem

**Theorem FE.** For some ell in {1,...,C}, put

    N=A*T*ell,       W=w0+z^N.

Then W is an actual polynomial coordinate of the ORIGINAL affine source and

    ord_(C_i) Tr_(L/K)(W) = -p_i*T*ell < 0

for EVERY irreducible component C_i of the complete nonproper divisor. In particular

    A*T <= N <= A*T*product_i c_i.                       (4)

Proof. Choose ell by SM so M_i(T*ell)!=0 for all i, and write r=T*ell. On each complete local factor over C_i, u_i^(p_i*r) z^(A*r) is integral. The Artin-fibre trace formula gives its trace residue M_i(r).

The contribution of w0 vanishes in the same residue computation. At a missing factor j,

    w_j(u_i^(p_i*r) w0)
      = a_j p_i r+w_j(w0)
      >= A m_j r+w_j(w0) > 0,

by the definition of s_i and (1). At a retained factor w0 is integral and u_i^(p_i*r) has positive valuation. Therefore

    [u_i^(p_i*r) Tr(W)] mod u_i = M_i(r) != 0.

This proves the exact pole order without dropping any subleading term, tied factor, residue-degree copy or retained factor. It also proves (4).

The coordinate change is genuine polynomial algebra, not a valuation-field substitution. The pair (z,w0) has determinant one; the triangular shear (z,w0)->(z,w0+z^N) does too. If W is required as first coordinate, use

    phi(x,y)=(W,-z).

It has determinant one and polynomial inverse, in coordinates (Xnew,Ynew),

    y=Xnew-(-Ynew)^N,
    x=-Ynew-lambda*(Xnew-(-Ynew)^N).

Thus the assertion concerns a coordinate of the same polynomial ring B. QED.

This theorem exposes a first-trace pole. It does not derive regularity of that trace. It intentionally increases pole orders; it is not AP's proposed legal simple-pole reduction.

## 4. The exact unrestricted Route-A endpoint

**Corollary FT.** The following universally quantified assertions are equivalent:

(a) Every plane polynomial Keller map over C is a polynomial automorphism.
(b) For every plane polynomial Keller pair F=(P,Q), the FIRST trace Tr_(C(x,y)/C(P,Q))(x) belongs to C[P,Q].
(c) For every plane polynomial Keller pair and every polynomial source coordinate W, Tr(W) belongs to C[P,Q].

Proof. (a) implies (c), and (c) implies (b). Assume (b) and suppose F were nonproper. FE gives the polynomial automorphism phi with first coordinate W and a trace pole. Let Fnew=F composed with phi^(-1). Its Jacobian is the same nonzero constant, so (b) applies in the NEW polynomial coordinates. Covariance of field trace under the induced field isomorphism identifies that first trace with Tr_F(W), contradicting FE. Hence F is finite. The connected finite-etale plane-cover and normal-target suffix gives a polynomial inverse and all four identities. Thus (b) implies (a). QED.

This is a conditional, universally quantified endpoint, not a proof of (b). No claim of novelty is made for the general equivalence between universal first-coordinate trace regularity and JC2: the old dense detector and source shears already suggest it. FE adds simultaneous exposure on all components and a finite source-dependent shear bound. The equivalence is NOT valid as the unsupported assertion that, for one fixed F in one fixed coordinate frame, regularity of Tr(x) alone proves finiteness.

The new remaining producer is still genuinely source-global: prove (b), or contradict the FE leading coefficients using whole-plane polynomiality and the absence of every affine critical divisor. The finite trace arguments have not supplied either implication.

## 5. Controls on actual polynomial maps, not Keller counterexamples

Reuse, with credit, the incoming trace-regularity worker's old family

    F_a(x,y)=(x, x*y^(a+1)+y),       a>=2.

It is a whole-plane polynomial quasi-finite non-Keller map. Both original first traces are regular:

    Tr(x)=(a+1)U,       Tr(y)=0.

But the polynomial coordinate W=-x+y^a satisfies

    Tr(W)=-(a+1)U-a/U.

The coordinate pair (y,-x+y^a) has determinant one. This demonstrates why a fixed-frame first-trace claim must not replace the universally quantified endpoint. The incoming worker owns the stronger global normalizer/critical-image analysis of this family; it is not reauthored here.

A second explicit non-Keller map is

    F(x,y)=(x, x*(x-1)*y^3+x*y^2+y).

It has nonproper components U=0 and U=1. At U=0 two escaping roots have order -1/2, giving one index-two residue-one missing prime. At U=1 one escaping root has order -1, giving one index-one residue-one missing prime. The remaining roots are retained. This follows directly by balancing the leading terms; the finite roots are respectively y=V and y^2+y=V at generic V.

Its generic cubic field algebra gives

    Tr(y)=-1/(U-1),
    Tr(y^2)=1/(U-1)^2-2/(U*(U-1)).

Thus the first trace of the polynomial coordinate W=-x+y^2 has poles on BOTH components, including the unramified missing one. Neither map has constant Jacobian. No C source-Euler identity, whole-plane Keller property or JC2 counterexample is claimed for these controls.

## 6. Execution and dependency boundaries

`check_coordinate_trace.py` passed 824 exact assertions: simultaneous weighted moments and their tensor-product expansions, exact polynomial-source automorphisms, companion-matrix traces for F_a, the two-component cubic, strict pole dominance and scope mutations. `check_sparse_trace.py` separately passed 1,111 assertions. These are finite controls by one author, not independent mathematical review.

The mathematical input is packet 01's full-factor trace calculation, elementary Vandermonde/recurrence algebra, and legal source automorphisms. AP's resonant residue packet is credited and remains author-level. No deformed source is assigned the original Euler characteristic; only residue coefficient fields are faithfully extended in the proof of SM.

Reopening the source-forcing question requires information not implied by the reviewed separated all-k containment, bare exact volume, or an Euler/canonical-class calculation that drops an interior critical divisor. The incoming polynomial hostile control specifically shows that the last omission is unsafe.

Review must check the common coefficient-field construction, product weights, the uniform choice of T, strict dominance in every factor, trace covariance under phi, the logical quantifiers of FT, and the distinction between a pole witness and a contradiction. New source sectors excluded by FE/FT alone: NONE. Unrestricted JC2 remains OPEN.
