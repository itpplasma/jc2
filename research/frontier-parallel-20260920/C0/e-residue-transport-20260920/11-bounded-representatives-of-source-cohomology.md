# E transport: complete bounded representatives of actual source cohomology

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Authoring route: GPT-6 Astra Pro. Novelty unresolved: classical curve de Rham and Riemann--Roch ingredients, with the exact E/source-space identification proved here. No mathematical CAS, repository gate, Lean run or independent review is claimed.

Pre-write main: `1e02ffa1d648fe0c1688456c7b7827048774b147`. Dependency inputs: this directory's 01 at blob `384133314175f8365b0b9bccdf6a3165881f4837`; E-GENERIC/logarithmic-transport/02 at blob `5d09ded89ae0f1d2542cdc8390a9918e21139e2b`; the correction in this directory's 10. The main refresh was unchanged. No generic lift, finite-value extension or unproved source-vanishing statement is assumed.

## 1. Quantified result

Let k=C(t), with delta=d/dt. Let C/k be smooth, projective and geometrically integral, of genus g>=2. Let q be nonconstant. Let U be an affine open on which q is regular and dq has no zero. Its COMPLETE reduced boundary is

    C minus U = S_f disjoint_union T,

where S_f consists of the finite-q omissions and T is the reduced pole divisor of q. After finite separable splitting, write

    q=alpha_b+unit*z_b^e_b at b in S_f, e_b>=1,
    q=unit*z_a^(-m_a) at a in T, m_a>=1.

All conjugates remain present. Before splitting every degree and residue sum has its residue-field weight. Set

    s_f=deg(S_f), s_i=deg(T), E=sum_a m_a a, mu=deg(E),
    Z=sum_b e_b b, Kq=div(dq)=Z-S_f-E-T,
    Fcal=L(Kq+Z-E), Acal=L(Kq+Z).

Thus Fcal*dq=H0(C,Omega_C(Z-E)), and Acal*dq=H0(C,Omega_C(Z)). Let W=C minus S_f: it FILLS every q-pole, not the finite missing points. Its de Rham cohomology embeds in H1_dR(U).

Define the moment functional on H1_dR(W) by

    ell_q([omega])=sum_b Tr_(kappa(b)/k)(alpha_b Res_b omega).

This is defined on classes because exact differentials have zero residues. There are at least two distinct finite omitted values in the intended g>=2 setting; equivalently one may include that as an explicit hypothesis.

**Theorem BR.** The map f -> [f dq] has image exactly

    H_bnd := ker(ell_q:H1_dR(W)->k),                    (1)
    dim_k H_bnd = 2g+s_f-2.                            (2)

Its kernel has dimension g+s_i-1. In particular every class of H1_dR(C) has a representative f dq with f in the COMPLETE Fcal and with every individual finite residue zero. This is surjectivity onto ALL 2g compact classes, not a holomorphic-subspace test.

For the actual Keller source S=C[x,y], k=C(P), q=Q, U=Spec(k tensor_C[P] S), all such coefficients f belong to the ORIGINAL base localization of S. A common nonzero polynomial in P clears the coefficients of any finite basis of these representatives. No extra affine deletion and no auxiliary isomorphic source is used.

## 2. The finite-pole complex computes actual H1(U)

First put X=C minus T, N=O(X). Write

    J=Gamma(X,O_X(Z-S_f)),
    M=Gamma(X,O_X(2Z-S_f)).

Multiplication by dq identifies the two-term coefficient complex

    J --Dq--> M

with

    Gamma(X,O_X(Z-S_f)) --d--> Gamma(X,Omega_X(Z)).      (3)

Its inclusion in the de Rham complex on U is a quasi-isomorphism. Locally at b, the quotient has the omitted Laurent terms z^(-j), j>=e_b, paired with their differentials -j*z^(-j-1)dz. Characteristic zero makes all coefficients -j invertible. Thus the quotient complex is acyclic at every omitted point. This argument is valid after completion because its successive principal-part quotients are finite modules; equivalently prove it one pole order at a time and take the union. Away from S_f the complexes already agree. Since X is affine and their terms are quasi-coherent, global sections compute the hypercohomology. Hence

    M/Dq(J) = H1_dR(U).                                (4)

In the actual finite-normalization application, N is A tensor_C[P] k. Its trace codifferent is J: at a finite ramification point it has order 1-e_b, and at all other finite points it is integral. If I is the radical ideal of S_f in N, then

    M=I^(-1)*(N^vee)^2.

These are equalities on the actual Dedekind curve. They do not identify ordinary products with reflexive hulls on a singular surface. Both J and M consist of functions regular on the ORIGINAL U, hence lie in its ring.

## 3. The connection in (4) is canonical, not an arbitrary finite model

Take c in k[q] with c(t,alpha_b)=delta(alpha_b) at every omitted point, and define

    Vc=D0+c Dq,
    Dc(f)=D0(f)+Dq(c*f).

The local logarithmic calculation makes Vc preserve J and makes Dc preserve M. The identity

    Dc(Dq a)=Dq(Vc a)

therefore defines a semilinear connection on (3). On U it is chain-homotopic to the connection computed with the original horizontal lift D0, using multiplication by c as the homotopy on one-form coefficients. Thus (4) identifies it with the ACTUAL generic-fibre Gauss--Manin connection.

Different choices c and c+Delta*b give the SAME connection on (4). Indeed their difference on M is Dq(Delta*b*f), and Delta*b*f lies in J: its finite order is at least e_b+(1-2e_b)=1-e_b. On J the difference is Delta*b*Dq a. Multiplication by Delta*b is the required chain homotopy. This proves choice independence without dividing by Delta_q on the source.

No assertion that Dc preserves Fcal has been used. Section 10 of the preceding correction packet explains why the nonprojectable Hamiltonian is a different operation.

## 4. A finite global model for H1(W)

Set A0=Z-S_f. Since

    A0=Kq+E+T,

its degree is 2g-2+mu+s_i, so H1(O(A0))=0. Also H1(Omega_C(Z))=0 because Z is nonempty. The same local pole-order quasi-isomorphism as in Section 2 now applies on the proper curve C and gives

    H1_dR(W)=H0(Omega_C(Z))/d L(A0).                    (5)

Riemann--Roch yields

    dim L(A0)=g-1+mu+s_i,
    dim H0(Omega_C(Z))=g-1+deg Z,
    dim H1_dR(W)=2g+s_f-1.                             (6)

The usual residue sequence is

    0 -> H1_dR(C) -> H1_dR(W)
      -> { (r_b): sum_b Tr(r_b)=0 } -> 0.               (7)

It follows from the logarithmic de Rham exact sequence and the same elimination of higher pole orders. Its last boundary map is total residue. It is not a statement about the sheet monodromy of the original surface map.

The analogous sequence for deleting T from W proves the injection H1_dR(W)->H1_dR(U). The codimension of H_bnd inside H1_dR(U) will be s_i+1, not one: the s_i infinity residues must be removed BEFORE imposing the moment equation.

## 5. Compute the kernel of the bounded representative map

If f dq is exact on U, say f dq=dh, the infinity regularity forces h to have no pole at any a in T. At a finite omitted point, the pole bound on f dq is e_b, so h has pole order at most e_b-1. Thus h lies in L(A0).

At a q-pole a, f dq vanishes to order at least m_a. Therefore dh=f dq requires

    h=h(a)+O(z_a^(m_a+1)).                             (8)

Conversely every h in L(A0) satisfying (8) has dh in Fcal*dq.

Consider the COMPLETE jet evaluation map at E+T:

    L(A0) -> H0(O_(E+T)).

Its kernel is L(A0-E-T)=L(Kq), of dimension g. Its cokernel has dimension one, since H1(O(A0))=0 and H1(O(Kq))=k. Under the multiplication-by-dq identification, the obstruction to a jet tuple (h_a) is

    sum_a Tr Res_a(h_a dq).                            (9)

Every tuple constant separately at each closed point a satisfies (9): dq has zero residue at each point. Consequently EVERY such constant-jet tuple lifts to L(A0). The tuples have k-dimension s_i, with their residue fields retained. The space of h satisfying (8) therefore has dimension g+s_i. Quotient by the one-dimensional kernel of d, namely k, to obtain

    dim ker(Fcal -> H1_dR(U))=g+s_i-1.                (10)

This proves a complete kernel calculation; it does not choose a guessed primitive space.

## 6. Image and moment equality

Riemann--Roch gives

    dim Fcal=g-1+deg Z-mu=3g-3+s_f+s_i.

Subtracting (10), its image has dimension 2g+s_f-2. For any f in Fcal, the form q*f*dq is regular at EVERY q-pole. At finite b its residue equals alpha_b Res_b(f dq), because q-alpha_b has order e_b while f dq has pole order at most e_b. The global residue theorem therefore gives ell_q([f dq])=0.

Finally ell_q is a nonzero functional on H1_dR(W): via (7), a residue vector supported on two points with distinct values detects their difference. This can be checked after finite splitting; nonvanishing and the dimension descend. Its kernel has dimension 2g+s_f-2 by (6). The inclusion with the computed equal dimension proves (1), not merely a necessary moment equation. This proves Theorem BR.

## 7. Separate compact, same-value and nonflat residue classes

Let d=deg Delta, the number of DISTINCT geometric finite values. The residue-field pushforward

    pi_res: direct_sum_(closed b) kappa(b) -> k[T]/Delta

sums every individual residue over its value, using relative field traces. It is onto: in characteristic zero the trace for each nonempty finite separable fibre of this value map is onto. Its kernel has dimension s_f-d.

Define H_zero inside H1_dR(W) as the preimage of ker(pi_res) under (7). Then

    0 -> H1_dR(C) -> H_zero -> ker(pi_res) -> 0,         (11)
    dim H_zero=2g+s_f-d.                               (12)

This is a differential submodule for the actual Gauss--Manin connection: residue maps, separable field traces, and extension of delta commute. It lies in H_bnd and has COMPLETE bounded representatives. They are exactly the classes represented by f in Fcal with zero source-field trace to k(q). Indeed, the tame trace and infinity orders give

    Tr_src(f)=sum_alpha pi_res(Res f dq)(alpha)/(q-alpha),

with no polynomial part; all numerator moments through order q^(-2) vanish. Zero aggregate residues therefore mean zero scalar trace. Exact bounded representatives have zero trace by the same formula, so the assertion is independent of the representative.

The entire remaining quotient is consequently

    H_bnd/H_zero ~= {r in k[T]/Delta: tau(r)=tau(T*r)=0}, (13)

of dimension d-2. All 2g compact classes, and all s_f-d classes cancelling between different source points with one value, are accounted for before entering this quotient. They cannot be treated as missing obstructions on the strength of high genus alone.

Equation (13) is NOT asserted to be a differential quotient of H_bnd: H_bnd itself need not be preserved by Gauss--Manin. Its second fundamental form is exactly the known velocity-weighted functional. The next packet constructs a bounded polynomial connection on its maximal stable part; it does not presume stability of all of (13).

## 8. Source adapters, controls and first gap

For the original Keller plane, each f in Fcal is in k tensor_C[P] C[x,y], since dq is an affine coframe and all its allowed finite poles occur only at omitted points. Choosing representatives for a finite cohomology basis and clearing one common P-denominator gives ORIGINAL polynomials with all the same curve valuation bounds. Their represented classes are multiplied by that scalar; it is not claimed that the original unscaled class has polynomial coefficients without clearing.

For y^2=q^5+t on y!=0, g=2, s_f=d=5, s_i=1. The formulas give dim Fcal=9, exact kernel dimension 2, bounded cohomology image dimension 7, and H_zero dimension 4. These are deductions from the proof, not reports of a CAS run. The source is localized; it is a control, not a Keller counterexample.

The result removes the unspecified compact-cohomology representative problem: all compact classes have the required full E representatives. It does not force the moving moment hyperplane to be horizontal. That nonflat residue quotient, and its whole-polynomial-source incompatibility, remain open.

## 9. Primary inputs and finite Luna obligations

Primary text inspected in this continuation: Stacks 0B5B, Lemma 53.5.2 (curve Riemann--Roch and duality); 0C1B (characteristic-zero differential orders and residue-degree weights); 0FMU, Lemmas 50.15.2 and 50.15.7 (logarithmic residue sequence on a smooth curve with a finite separable reduced divisor). The proof above supplies the higher-pole cutoff comparison and the precise bounded-image application. No novelty claim is made for those classical ingredients.

https://stacks.math.columbia.edu/tag/0B5B
https://stacks.math.columbia.edu/tag/0C1B
https://stacks.math.columbia.edu/tag/0FMU

Fresh Luna must check the local quasi-isomorphisms, global acyclicity in (5), the independent-constant jet surjectivity in (9), every dimension, and the source-field/value-field trace distinction in (11)--(13). In particular, test multiple infinity points and multiple source points with the same value. No independent review, gate, CAS or Lean receipt is supplied.