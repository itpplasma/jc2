# Finite Friedland module + regular Gauss--Manin forces zero cohomology

2026-09-16. Status: **AUTHOR PROOF modulo explicitly quoted standard regularity and surjective-derivation theorems; independent review pending.** This is a conditional consumer, not a finite-generation producer and not a new proof of JC2.

Decision: **FOLLOW THROUGH** on the Hamiltonian ODE/multi-chart route.

## 1. Setup

Let

    A=C[x,y],  R=C[P],  J(P,Q)=kappa in C^*.

Normalize the commuting Keller frame by

    D_P=-J(Q,-)/kappa,
    D_Q= J(P,-)/kappa.

Thus

    D_P(P)=1, D_P(Q)=0,
    D_Q(P)=0, D_Q(Q)=1,
    [D_P,D_Q]=0.                                         (1)

Put

    M=A/D_Q(A).                                           (2)

Note 03 proves directly from polynomial de-Rham exactness on A^2 that the induced C-linear operator

    nabla:=D_P : M -> M                                  (3)

is bijective. In particular

    ker nabla=0.                                         (4)

The present theorem adds the hypothesis

    M is finitely generated over R=C[P].                 (FG)

Friedland 2001 shows that (FG), uniformly for plane Jacobian pairs, is itself a JC-equivalent target after Kaliman's reduction. We therefore do not treat (FG) as already known.

## 2. A finite connection module over C[P] has no torsion

The Leibniz rule on M is

    nabla(rm)=r' m+r nabla(m),   r in C[P].              (5)

Let T be the R-torsion submodule of the finite module M. It is nabla-stable: if `f m=0`, then

    0=nabla(fm)=f' m+f nabla(m),

so multiplying by f gives

    f^2 nabla(m)=0.                                      (6)

Suppose T is nonzero. Since T is finite torsion over the PID R, its annihilator is a nonzero proper ideal

    I=Ann_R(T).                                          (7)

For r in I and t in T, stability gives `r nabla(t)=0`; differentiating `rt=0` yields

    r' t=0.

Hence

    r in I => r' in I.                                   (8)

No nonzero proper ideal of C[P] is stable under d/dP: if I=(f) with nonconstant f of minimal positive degree, `f' in (f)` is impossible because `deg f'<deg f`. Therefore T=0.

Thus under (FG), M is finite torsion-free over the PID R, hence

    M ~= R^r                                             (9)

for some r>=0.

This torsion argument is independent of the H9/H10 marks and does not pass to closed fibres.

## 3. The generic connection is the ordinary Gauss--Manin connection

Let K=C(P). Localization of the cokernel gives

    M_K:=M tensor_R K
       ~= A_K/D_Q(A_K),                                  (10)

where `A_K=A tensor_R K` is the coordinate ring of the generic P-fibre. Since `dP=0` relatively and `dQ` generates relative one-forms,

    H^1_dR(A_K/K) ~= M_K*dQ.                             (11)

Because `D_P(Q)=0` and `[D_P,D_Q]=0`, the Gauss--Manin connection on (11) is exactly (3) after tensoring with K.

We use the standard algebraic D-module regularity theorem: ordinary Gauss--Manin systems, i.e. direct images of the structure sheaf with its regular connection, are regular holonomic; in dimension one on the base, the generic connection therefore has only regular singularities, including at P=infinity. Roucairol 2006 states this standard theorem explicitly before studying exponential twists, whose irregular behaviour is the contrast.

This is a quoted general theorem, not a conclusion from the terminal radial chart.

## 4. A finite polynomial lattice with injective regular connection must be zero

Choose the free basis (9). The connection is represented on A^1_P by

    nabla=d/dP + B(P),                                   (12)

with B(P) an r-by-r polynomial matrix, because nabla preserves M.

Fix P0 in C. For every initial vector v in C^r the horizontal equation

    Y'(P)=-B(P)Y(P),  Y(P0)=v                            (13)

has a unique entire solution on C, since B is entire. The regular-singular property of the same generic connection at infinity says every local horizontal solution has moderate growth there. Cover a punctured neighbourhood of infinity by finitely many sectors; the entire solution (13) therefore satisfies, for some N depending on v,

    ||Y(P)||=O(|P|^N)                                    (14)

as |P|->infinity.

Each component of Y is an entire function of polynomial growth, hence a polynomial by the Cauchy estimates. Therefore every v gives a polynomial horizontal vector

    Y_v in C[P]^r=M,
    nabla(Y_v)=0.                                        (15)

If r>0 choose v!=0; uniqueness makes Y_v nonzero. This contradicts (4). Hence

    r=0,
    M=0.                                                  (16)

So the finite-generation hypothesis forces

    D_Q(A)=A.                                             (17)

This argument exposes precisely why the control connection `d/dP+1` does not contradict the theorem: it is bijective on C[P] but has the irregular horizontal solution `e^{-P}` at infinity. Regularity is load-bearing.

## 5. From surjective Hamiltonian derivation to a polynomial inverse

The derivation D_Q has divergence zero:

    D_Q=(-P_y/kappa) d/dx+(P_x/kappa) d/dy,

whose divergence is zero by equality of mixed partials. By (17) it is surjective.

Use Berson--van den Essen--Maubach, *Derivations having divergence zero on R[X,Y]*, Israel J. Math. 124 (2001): over a characteristic-zero field, a surjective divergence-zero derivation of C[x,y] is locally nilpotent. Thus D_Q is locally nilpotent.

It already has the slice

    D_Q(Q)=1.                                             (18)

For a locally nilpotent derivation with a slice, the standard slice expansion gives

    A=ker(D_Q)[Q].                                       (19)

The same Berson--van den Essen--Maubach theorem package identifies the kernel of a divergence-zero locally nilpotent plane derivation whose coefficient ideal is the unit ideal with the polynomial ring generated by its Hamiltonian potential. Here

    (D_Q x,D_Q y)=(-P_y/kappa,P_x/kappa)

is the unit ideal because

    P_x Q_y-P_y Q_x=kappa.                               (20)

The Hamiltonian potential is P up to a nonzero scalar/additive constant, so

    ker D_Q=C[P].                                        (21)

Combining (19),(21),

    A=C[P,Q].                                             (22)

Therefore x and y are polynomials in P,Q. Choose `g1,g2 in C[U,V]` with

    g1(P,Q)=x,  g2(P,Q)=y.                               (23)

Algebraic independence of P,Q (from nonzero Jacobian) makes substitution `C[U,V]->A` injective; applying it to `P(g1,g2)-U` and `Q(g1,g2)-V` gives the other two identities

    P(g1,g2)=U,  Q(g1,g2)=V.                             (24)

Thus all four polynomial inverse identities follow.

## 6. The resulting clean equivalence/consumer

For a plane Keller pair, the following implication is now reconstructed:

    M=A/D_QA finite over C[P]
        => M=0
        => D_Q surjective
        => A=C[P,Q]
        => all four inverse identities.                  (25)

The first arrow is the new short ODE/de-Rham argument of this packet, built from the transverse bijection plus regularity. The overall implication is not claimed novel: Friedland 2001 already makes finite generation a JC-equivalent target by a different monodromy/Kaliman route.

The benefit for the present programme is conceptual. The multi-chart Hamiltonian mission no longer needs to construct the full inverse directly. It would suffice to prove one exact producer:

    FIN: A/D_QA is a finite C[P]-module.                 (26)

Equivalently, patch all local relative primitives with a UNIFORM finite C[P]-generator set. Notes 01 and 04 show why local ODE solvability is not enough: Kummer/different residues and missing-sheet selectors are exactly the possible unbounded gluing data.

## 7. Relation to H9/H10

The current H9 formal Euler correction supplies local formal normal forms at a terminal infinity chart, while H10 retains the finite literal source/endpoint marks which constrain gluing. The R10-11 theorem proves that a single finite physical-base additive target cannot encode every vertical principal part. Therefore proving FIN must use the full nonlinear/two-ended incidence, not merely one source class.

A plausible sharp target is now:

> Show that for the MINIMAL prepared Keller counterexample, the complete H6/U1 two-ended marks bound the pole order of every Cech primitive needed to represent M by a number depending only on the fixed source rectangle.

A uniform pole-order bound would make M finite over C[P], and (25) would finish JC2. No such bound is proved in this note.

## 8. Literature scope

- Friedland, Ann. Polon. Math. 76 (2001), explicitly defines the Hamiltonian cokernel M, identifies its generic fibre with H1, and states finite generation as a plane-JC-equivalent condition; his Theorem 1 proves finite generation plus no critical points gives trivial monodromy.
- Roucairol, Bull. Soc. Math. France 134 (2006), introduction/abstract: ordinary Gauss--Manin direct images of O have regular singularities; the paper concerns irregular exponential twists.
- Berson--van den Essen--Maubach, Israel J. Math. 124 (2001): surjective divergence-zero plane derivations are locally nilpotent, with the stated kernel/slice structure for locally nilpotent divergence-zero derivations.

Every use above is at characteristic zero over C.
