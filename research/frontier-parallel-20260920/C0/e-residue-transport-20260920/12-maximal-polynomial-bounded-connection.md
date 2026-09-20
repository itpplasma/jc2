# E transport: the maximal original-polynomial bounded connection

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. No mathematical CAS, gate, Lean or independent review was executed. Novelty unresolved.

Pre-write main: `6ed5a892850f6a5f0c42d879224617e26c17681d`. Comparison from the preceding new packet added only D0 reviews and their shared integration; it did not change the E inputs. The finite-step and flat-core inputs are this directory's 01--02, with independent review 08. The new cohomology input is 11, commit `328fb54cf2a361d4e6ecfb767260a6e4ce85c8a7`, blob `d22a4cced1de18a0c0d958b0343d4b2be878935b`; it remains author mathematics.

## 1. What is constructed, rather than assumed

Use ONE actual polynomial Keller source S=C[x,y], t=P, q=Q, J(P,Q)=1, with k=C(t) and the complete generic curve/boundary of packets 01 and 11. Let

    Fcal=L(Kq+Z-E), Acal=L(Kq+Z),
    V=k[T]/Delta, d=deg Delta>=2,
    tau=Tr_(V/k), nabla=delta+c partial_T,
    c=-Delta_t/Delta_T mod Delta,
    W={r in V:tau(r)=tau(T*r)=0}.

The map rho:Fcal->W is the actual source residue pushforward, with every omitted point and residue field kept before aggregation. The reviewed full-space residue-duality adapter makes rho surjective. It is not the source field trace; the latter is recovered from its simple-pole expansion.

The reviewed finite stopping theorem identifies the largest nabla-stable k-subspace of W:

    Kflat = span_k{1,T,nabla(T),...,nabla^(d-2)(T)}^perp,

with perpendicular for the nondegenerate value trace pairing. Put

    Fstar={f in Fcal:rho(f) in Kflat},
    Mstar=S intersect Fstar,
    M_A=S intersect Acal.                              (1)

**Theorem MP.** There exist ONE nonzero h(t) in C[t], a C[t]-linear map

    A:Mstar -> M_A,

and a C-linear map T_h:Mstar->Mstar such that, for EVERY f in Mstar,

    h(P) D0(f)=T_h(f)+Dq(A(f)),                         (2)
    T_h(p(P)f)=h(P)p'(P)f+p(P)T_h(f).                  (3)

All coefficients and every iterate T_h^n(f) are ORIGINAL source polynomials and satisfy the SAME complete Fcal pole bounds. The h in (2) is fixed for the entire module and for every iterate, not chosen again for each finite chain.

Moreover Mstar is MAXIMAL: any C[t]-submodule of S intersect Fcal admitting an identity of the form (2)--(3), with any nonzero base multiplier and with corrections in M_A, is contained in Mstar.

T_h is a module connection, NOT a derivation of S and NOT a vector field on the complete curve. Its base velocity is h*d/dt. It does not give a regular d/dt lift over a zero of h. These distinctions are part of the theorem.

## 2. Finite free polynomial lattices, with no guessed degree cutoff

For any finite-dimensional k-subspace L0 of k tensor_C[P] S, the intersection S intersect L0 is finite free over C[P] and spans L0 over k. Here is a direct source proof.

Choose a graded monomial order and divide P by its nonzero leading scalar. If m=LM(P), the source monomials w not divisible by m form a C[P]-basis of S. To prove spanning, write a monomial as m^n*w with maximal n, replace its leading term by P^n*w, and induct on the strictly smaller monomials in the difference. To prove independence, LM(P^n*w)=m^n*w is different for every pair (n,w); a finite nonzero linear combination cannot cancel its largest leading term.

A finite k-basis of L0 uses only finitely many such w after clearing its base denominators. In their coordinate space k^N, membership in L0 is the kernel of a finite rational matrix. Clearing denominators gives a matrix over C[t]. Its kernel in C[t]^N is exactly S intersect L0. Noetherianity and torsion freeness over the PID C[t] prove finite freeness. Clearing the denominators of the original k-basis proves that its rank is dim_k L0.

Apply this to Fstar and Acal. This establishes the polynomial lattices in (1) independently of any review of packet 03's more elaborate correction module. Certified complete curve-space bases are needed for a numerical implementation; no such implementation is claimed here.

## 3. Why the generic correction stays in Fstar

For any f in Fstar, its residue r lies in Kflat. Since c=nabla(T) belongs to the stabilized cyclic span, tau(c*r)=0. The reviewed bounded-step theorem therefore supplies

    D0 f=g+Dq a, g in Fcal, a in Acal.                 (4)

The SAME theorem gives rho(g)=nabla(r). Stability of Kflat now puts g in Fstar. Thus generic correction exists on the WHOLE Fstar and maps back into it. This uses more than a first-step zero pairing: vectors in ker Lambda outside Fstar can fail on a later step.

The corrections are on the one actual curve, not on unrelated branchwise models. The complete principal-part and infinity hypotheses of packet 01 stay attached to (4).

## 4. One multiplier and a simultaneous polynomial construction

Choose a C[t]-basis f_1,...,f_N of Mstar. For each basis member use (4) to obtain g_j in Fstar and a_j in Acal. These functions lie in k tensor_C[P] S: they are regular at every original affine point. Choose one nonzero h(t) clearing the finitely many base denominators of ALL g_j and a_j. Then

    h*g_j in Mstar, h*a_j in M_A,
    h*D0 f_j=h*g_j+Dq(h*a_j).                          (5)

For f=sum_j p_j(t) f_j define

    A(f)=sum_j p_j(t)*h*a_j,
    T_h(f)=sum_j p_j(t)*h*g_j + h*sum_j p_j'(t) f_j.    (6)

The basis makes these definitions unambiguous. All terms are original polynomials in the specified lattices. Leibniz for D0 and the identity Dq(h)=0 prove (2). Formula (6) proves (3). Induction gives T_h^n(f) in Mstar for every n>=0, with the SAME h and the SAME map A throughout.

No simultaneous infinite choice of denominators is being made: a finite basis is corrected once and then a fixed polynomial connection is iterated. This does not contradict the old countercontrol against one common multiplier for an infinite chain of the UNSCALED D0. The operator in (2) is hD0, and its Leibniz rule explicitly retains h.

Different choices in (4) change the coefficient connection by bounded exact terms. On actual de Rham classes, packet 11 gives

    [T_h(f)dq]=h * nabla_GM([f dq]).                    (7)

So its induced connection is canonical even though the chosen polynomial representatives and correction map are not.

## 5. Maximality on the actual source

Let M0 be any C[t]-submodule of S intersect Fcal, and assume there are maps with

    h0 D0(f)=T0(f)+Dq(A0(f)),
    T0(f) in M0, A0(f) in M_A, h0 in C[t] nonzero.

Taking residues of the relative differential, exactness gives

    rho(T0(f))=h0*nabla(rho(f)).                       (8)

Let R0 be the k-span of rho(M0). It is contained in W. Since h0 is a unit in k, (8) and the connection Leibniz rule imply nabla(R0) subset R0. By the defining maximality of Kflat, R0 is contained in Kflat. Thus M0 is contained in Mstar. This proves the maximality statement without assuming finite generation of M0; its k-span already lies in finite-dimensional Fcal.

A proposed bounded source connection carrying any f with rho(f) outside Kflat is therefore impossible at this scope, not merely unconstructed. Obtaining such a connection from an independent whole-plane argument would be the remaining contradiction; neither finite Hamiltonian stability nor ambient polynomial exactness supplies it.

## 6. Exact ranks and geometric content

Let kappa=dim_k Kflat. Packet 11 identifies the exact representatives killed on passing to cohomology and every same-value residue kernel. Consequently

    rank_C[t] Mstar = 3g-1+s_f+s_i-d+kappa,            (9)
    dim image(Mstar in H1_dR(U))=2g+s_f-d+kappa.        (10)

The entire compact 2g-dimensional part and every same-value cancelling residue class occur in (10), and now have a simultaneous bounded ORIGINAL-POLYNOMIAL connection as in (2). No genus-zero or low-genus conclusion is substituted for these actual classes.

Under the separately reviewed legal cofinite boundary projection of packet 02, write r for the number of global nonproper components, n_i for their projection degrees, and zeta_i=a_i*t+b_i for their centroids. Then

    kappa=r-rank_C [[n_i],[n_i*a_i],[n_i*b_i]].          (11)

The matrix columns are indexed by global components, not missing points or source sheets. For irreducible D, kappa=0. In that case the maximal module is exactly

    Mstar={f in S intersect Fcal:Tr_src(f)=0}.

Nevertheless its cohomology contains ALL compact classes. Existence of a nonzero bounded module or a bounded compact class is therefore not a terminal obstruction.

Without the generic-projection hypotheses, use the cyclic-span formula for Kflat, not (11). The special imprimitive controls have a different flat core and are not counterexamples to the generic-projection statement.

## 7. Positive and negative controls

For the localized isotrivial family y^2=q^n+t, odd n>=5, the fixed choice h=t gives an explicit bounded connection

    T_t(f)=t*D0(f)+Dq(q*f/n),
    A(f)=-q*f/n,
    t*D0(f)=T_t(f)+Dq(A(f)).                            (12)

The underlying vector field is (q/n)*partial_q+(y/2)*partial_y, and the density term is 1/n. It preserves the complete finite bounds and every infinity order, so the whole Fcal works for this special affine-motion projection. The Laurent ring is not the original polynomial plane. Formula (12) confirms the role of h, rather than removing the genuine unscaled pole at t=0.

Conversely, the non-affine hyperelliptic control has members with Lambda(f)!=0. No nonzero base h makes (2) possible for them, since it would give h*Lambda(f)=0. This remains a control of the missing generic direction, not a Keller counterexample.

The correction map A in (6) is not multiplication by a fixed function. Assuming that stronger property would reintroduce an unproved vector-field/polarization producer. A connection on a finite module is not a flow on the original plane.

## 8. What has been completed and what remains open

The maximal bounded polynomial MODULE transport problem has a complete answer: its exact domain is Mstar, a simultaneous connection exists with one fixed base multiplier, and no larger domain admits one under the stated correction bounds. This is stronger than a finite-chain denominator-clearing statement.

It does not finish E. The unknown universal source statement would have to force a forbidden additional nonflat residue direction into such a bounded domain, or give a different incompatible evaluation. That domain enlargement is not inferred from polynomiality in this packet.

Finite Luna obligations: rebuild finite freeness from the actual C[P]-basis; check that every basis correction stays in Fstar; verify (6)--(8), fixed-multiplier iteration and the distinction from a derivation; verify (9)--(11) using packet 11 and every residue degree; replay (12); test the imprimitive and non-affine controls at their actual hypotheses. No independent review or execution is asserted. Shared dashboards were not changed.