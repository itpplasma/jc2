# Spectral residue obstruction beyond deg Q < beta

11 September 2026. AUTHOR PROOF; independent review pending. This strengthens
`primitive-zero-lambda-hyperelliptic-reduction.md` after removal of its
unnecessary coprimality hypothesis. Original unrestricted JC2 remains OPEN.

## 1. Setup

Keep the primitive lambda=0 first-intermediate square core

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,                             (1)

with

    R in C[t^beta]

nonconstant and squarefree as a polynomial in t. Put

    q=deg_t Q>0,
    gamma=floor((deg R-1)/2).

Assume

    q<=gamma.                                             (2)

No hypothesis `q<beta` and no coprimality hypothesis between H and Q is made.

Write

    u=lc_t(N),
    U=Q/u^2,

so U is monic of degree q. As in the smooth spectral theorem, divide

    N=K U+V,       deg V<q.

Then

    U | V^2-R.                                            (3)

Because R is squarefree, `C_R:y^2=R(t)` is a fixed smooth hyperelliptic curve.
Condition (2) makes `(U,V)` a reduced Mumford representative. Its coefficients
lie in C(z), so its divisor class gives a rational map `P^1_z -> Pic^0(C_R)`.
Properness and absence of rational curves in an abelian variety make the map
constant; uniqueness of the reduced representative gives

    **U,V in C[t].**                                      (4)

## 2. Source symmetry determines the residue class of U

The source-root action gives

    Q(zeta z,zeta^alpha t)=Q(z,t),
    u(zeta z)=zeta^(-alpha s)u(z),
    zeta^beta=1,

where `s=deg N` and `q=2s-g` with `g` divisible by beta. Hence

    U(zeta^alpha t)=zeta^(alpha q)U(t).                   (5)

Since U now has constant coefficients, every monomial `t^j` in U satisfies

    j == q (mod beta).                                    (6)

Let

    r0 = q mod beta,       0<=r0<beta.

Then

    **U=t^r0 P(t^beta)**                                  (7)

for a constant-coefficient polynomial P with `P(0)` possibly zero only if an
extra t^beta factor is present.

We prove that every nonzero residue `r0` is impossible.

## 3. Residues r0>=2

If

    2<=r0<beta,

then (7) gives

    U(0)=U_t(0)=0.

Since `Q=u^2U`, also

    Q(z,0)=Q_t(z,0)=Q_z(z,0)=0.                           (8)

Moreover `R in C[t^beta]` with `beta>=2`, so

    R_t(0)=0,
    [H,R](z,0)=H_z(z,0)R_t(0)=0.                         (9)

Thus evaluating (1) at t=0 gives `0=(8/3)J`, contradiction.

## 4. Residue r0=1

Now let

    r0=1.

Then `U(0)=0`, hence `Q(z,0)=Q_z(z,0)=0`; `Q_t(z,0)` need not vanish.

Squarefreeness of R is decisive here. If `R(0)=0`, then because
`R in C[t^beta]`, t=0 would be a root of multiplicity at least beta>=2,
contradicting squarefreeness. Therefore

    R(0) in C*.                                          (10)

Evaluating `N^2=HQ+R` at t=0 and using Q(0)=0 gives

    N(z,0)^2=R(0) in C*.                                 (11)

A rational function whose square is a nonzero complex constant is itself a
nonzero complex constant. Hence

    N_z(z,0)=0.                                          (12)

Together with `Q_z(z,0)=0`, equation (12) gives

    [N,Q](z,0)=0.                                        (13)

Again (9) holds, so (1) at t=0 contradicts J!=0.

## 5. Theorem

**Spectral residue obstruction.** In the primitive lambda=0 square core, if

    R is squarefree,
    deg Q <= genus(y^2=R),
    beta does not divide deg Q,

then no actual branch exists.

Equivalently, a squarefree spectral branch satisfying the genus bound can
survive Picard rigidity only if

    **beta | deg Q.**                                    (14)

This strictly strengthens the earlier sufficient condition `2<=deg Q<beta`.

## 6. Genuine frontier consequences

### beta=5,d=4,g=20,s=12,deg R=10

Here `q=4`, genus=4 and `q mod 5=4`, so every squarefree branch is impossible,
as already obtained by the earlier theorem.

### beta=7,d=3,g=21,s=13,deg R=14

Here `q=5`, genus=6 and `q mod 7=5`, so every squarefree branch is impossible.

### beta=5,d=4,g=20,s=13,deg R=15

Here

    q=2s-g=6,
    genus(y^2=R)=7,
    q mod 5=1.

Thus the previous `q<beta` theorem did not apply, but the residue-one argument
above does. Therefore:

    **every squarefree beta=5,s=13,deg R=15 branch is impossible.**

Only singular R remains in this maximal beta=5 s=13 remainder stratum.

## 7. Scope

When `beta | q`, source symmetry permits a constant term in U and the t=0
argument above does not apply. Singular R is also outside the smooth fixed
Jacobian used in the Picard step. Those are separate game branches, not hidden
exceptions.

Standard input: uniqueness of reduced Mumford representation and rigidity of a
rational map from P^1 to an abelian variety. No external proof prose or code is
copied.