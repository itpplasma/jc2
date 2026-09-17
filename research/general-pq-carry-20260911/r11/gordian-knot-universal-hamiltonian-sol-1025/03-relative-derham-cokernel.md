# Relative de Rham cokernel and the transverse Keller connection

2026-09-16. Status: **AUTHOR PROOF of the algebra below; independent review pending.** This is a new structural reduction on this worker branch, not a proof of H9/H10/JC2.

Decision: **FOLLOW THROUGH** on the two-variable Hamiltonian/de Rham route.

## 1. Keller frame as the polynomial de Rham frame

Let

    A=C[x,y],
    J(P,Q)=kappa in C^*,

and define

    D_P=-J(Q,-)/kappa,
    D_Q= J(P,-)/kappa.

Then

    D_P(P)=1, D_P(Q)=0,
    D_Q(P)=0, D_Q(Q)=1,
    [D_P,D_Q]=0.                                         (1)

Because

    dP wedge dQ = kappa dx wedge dy,                     (2)

the one-forms `dP,dQ` form an A-basis of `Omega_A^1`, dual to `D_P,D_Q`. Hence for every `f in A`,

    df = D_P(f) dP + D_Q(f) dQ.                          (3)

For `a,b in A`, direct differentiation gives

    d(a dP+b dQ)
      =(D_P b-D_Q a) dP wedge dQ.                        (4)

This rewrites the ordinary polynomial de Rham complex of A^2 entirely in the Keller frame.

## 2. The Hamiltonian cokernel

Define the C[P]-module

    H_Q := A / D_Q(A).                                    (5)

It is a C[P]-module because `D_Q(P)=0`. Commutation in (1) makes `D_P` descend to an additive operator on H_Q, and the Leibniz rule gives

    D_P(f(P) [a])=f'(P)[a]+f(P)D_P[a].                   (6)

Thus `D_P` is a connection on H_Q over the P-line.

## 3. Main theorem: the transverse connection operator is bijective

**Theorem 3.1.** The induced C-linear map

    D_P : H_Q -> H_Q                                     (7)

is bijective.

This uses only polynomial de Rham exactness of affine two-space and the Keller frame.

### Injectivity

Suppose `D_P[f]=0` in H_Q. Then for some `g in A`,

    D_P f = D_Q g.                                        (8)

By (4), the polynomial one-form

    alpha=g dP+f dQ                                      (9)

is closed. Polynomial de Rham `H^1(A^2)=0`, so `alpha=dh` for some `h in A`. Comparing the dQ coefficient using (3) gives

    f=D_Q h.                                              (10)

Hence `[f]=0` in H_Q. This proves injectivity.

### Surjectivity

Take arbitrary `f in A`. The polynomial two-form

    f dP wedge dQ                                        (11)

is exact because polynomial de Rham `H^2(A^2)=0`. Hence there exist `a,b in A` with

    d(a dP+b dQ)=f dP wedge dQ.                          (12)

Using (4),

    f=D_P b-D_Q a.                                        (13)

Therefore in H_Q,

    [f]=D_P[b].                                           (14)

So (7) is surjective. QED.

By symmetry, `D_Q` is bijective on `A/D_P(A)`.

No centralizer theorem, degree bound, H9 chart, H10 projection, properness, or generic-fibre theorem is used here.

## 4. Generic-fibre interpretation: this is the Gauss-Manin connection

Let

    K=C(P),
    A_K=A tensor_{C[P]} K.                               (15)

This is the coordinate ring of the generic affine P-fibre. Since (3) survives localization and `dP=0` relative to K,

    Omega^1_(A_K/K)=A_K dQ.                              (16)

The relative de Rham differential is

    f |-> D_Q(f) dQ.                                      (17)

Consequently

    H^1_dR(A_K/K)
      ~= (A_K/D_Q(A_K)) dQ
      ~= (H_Q tensor_{C[P]} K) dQ.                       (18)

Under this identification the connection induced by the horizontal lift `D_P` is exactly the generic-fibre Gauss-Manin connection. Equation (7) is therefore a global polynomial-lattice statement about that connection before localizing in P.

This does NOT imply the relative H1 vanishes. The C[P]-module H_Q need not be finite, and a nonzero finite polynomial connection can have a bijective connection operator if it is irregular at infinity.

## 5. Exact negative control: bijective connection does not mean zero

Let R=C[p], M=R and define

    nabla(f)=f'+f.                                        (19)

This is an R-connection. It is injective: `f'+f=0` has no nonzero polynomial solution. It is surjective: for any polynomial `g`, solve the coefficients of `f'+f=g` recursively from the highest degree downward, obtaining a unique polynomial f.

Thus

    nabla : M -> M

is bijective although M is nonzero and finite free rank one.

Analytically the horizontal equation `f'+f=0` has solution `e^{-p}`, displaying an irregular singularity at p=infinity. This is the exact model for the missing extra hypothesis.

Therefore Theorem 3.1 by itself is a structural theorem, not a JC2 proof.

## 6. Conditional regular-singular kill principle

The preceding control suggests the right finite-lattice target.

Suppose a nonzero finite C[P]-module M carries a connection `nabla`, is torsion-free (hence free over the PID C[P]), and the analytic connection has only a regular singularity at P=infinity. Then it has nonzero polynomial horizontal sections:

- coefficients of the connection matrix are polynomial, so horizontal solutions with arbitrary initial value are entire on C;
- regular singularity at infinity gives at most polynomial growth of every horizontal solution near infinity;
- an entire function of polynomial growth is a polynomial (Cauchy estimates);
- hence `ker nabla` has positive dimension when rank(M)>0.

Accordingly, on such a finite regular-singular lattice the connection operator cannot be injective unless M=0.

This paragraph uses the standard analytic characterization of a regular singular point by moderate growth of horizontal solutions. It is recorded as a **conditional consumer**, not as a newly proved regularity theorem for H_Q.

Combining with Theorem 3.1 gives:

> If the complete Keller/H9/H10 data construct a finite C[P]-lattice realizing `H_Q` (or a full nonzero connection quotient of it) and prove regular singularity at P=infinity, then that lattice must vanish.

Whether its vanishing implies `D_Q(A)=A` at the literal polynomial level requires the lattice to represent the full cokernel, not merely a finite quotient.

## 7. Weighted Euler operator on the cokernel

For H9 weights m<n define

    V=mP D_P+nQ D_Q.                                      (20)

In H_Q, multiplication by Q followed by D_Q satisfies

    [Q D_Q f]=-[f],                                       (21)

because

    D_Q(Qf)=f+Q D_Q f

is zero as a class. Therefore the induced weighted Euler operator is

    V_bar = mP D_P - n Id                                (22)

on H_Q.

At a terminal positive contact the global key equation is

    (V+c)y=-cK.                                           (23)

Passing to H_Q gives the exact quotient identity

    (mP D_P+c-n)[y]=-c[K].                                (24)

This is the cleanest algebraic bridge found here between the H9 Euler/key system and the relative de Rham connection. The infinite formal H9 correction corresponds, after quotienting source-exact D_Q terms, to solving an Euler-type homological equation for the Gauss-Manin connection at infinity.

No claim is made that `[K]` is nonzero or that (24) forces a contradiction. Determining the marked/integral meaning of `[K]` is now the next target.

## 8. Relation to the stable-lattice/different route

The R12 stable-lattice theorem studies the OTHER connection direction: on the finite normalization over `K[Q]`, `D_Q=d/dQ` develops Kummer residues measuring the different. The present theorem studies the relative de Rham cokernel of the generic P-fibre and its transverse `D_P` connection.

They are linked but not identical:

- finite-Q ramification gives the positive logarithmic residues of `D_Q` in the normalization lattice;
- H_Q records failure of `D_Q` to be surjective on the original polynomial source ring;
- D_P acts bijectively on that failure module;
- H9's Euler field is `mP D_P+nQ D_Q`, hence reduces to (22) on H_Q.

A one-shot proof would follow from a theorem showing that the complete two-ended H6/U1 marks force H_Q to admit a finite regular-singular C[P]-lattice and simultaneously identify its local singular lengths with the normalization different. That comparison is not yet established.

## 9. Next executable target

Search the existing source-class/H10 packets and the literature for the precise finite-generation/regularity theorem for `A/D_QA` (Brieskorn/Gauss-Manin module) under a polynomial submersion with a global polynomial slice `D_Q(Q)=1`. If no such theorem is available without a tameness/properness hypothesis, derive the local infinity irregularity from the terminal H9 chart and ask whether H10's final marked moment is exactly its Stokes/formal-gauge obstruction.
