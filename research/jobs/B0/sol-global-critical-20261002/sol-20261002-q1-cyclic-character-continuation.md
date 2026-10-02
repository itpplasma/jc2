# q=1: source-produced polynomial row and the exact cyclic character

2 October 2026. Exact adapter audit and a scoped character no-go.
The finite residue row was already available; no stronger finite-P,Q
exclusion, first-resonance elimination, or inverse theorem is claimed.

## Frozen source and division of work

Base: `0834ff993c8a30b2fb00f1ac793e3b362bb98c1e`.
Full staged-plus-unstaged `git diff --binary HEAD` at input freeze:
1723 bytes, SHA-256
`699432be495b692e5a01b51a02fbe8b8e9ccc51fbe7f0560c84a69fd1de8ade7`.
Exact patch preserved in /tmp/jc2-q1-cyclic-freeze.patch.
Input hashes, including untracked inputs where applicable:

- mathematical-contract.md:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- rns-polynomial-extension/coefficient-coupling/
  leading-edge-residue-20261001/result.md:
  `0e8704f84501851d876f32a3ca4340647865282150ee9730f06eb6a759124dfb`.
- sol-global-descent-20261002/sol-20261002-general-n-support-review.md:
  `7d9e7f7385f8ccf5daa073ed8930e8d6b3ff7478dcd3e9507a030154a5db6dc1`.

The descent lead owns the full formal q=1 gap adapter. This packet audits
only its cyclic coefficient-field interface and the known source residue
producer. The separate root-classification worker owns global bounds from
the polynomial row. No expansion campaign or source-row search is added.

Assume ONE actual polynomial Keller pair P,Q over C, J(P,Q)=kappa nonzero,
whose top y rows are

    P=A(x)^r y^d+lower y powers,
    Q=beta A(x)^s y^e+lower y powers,
    d=rg, e=sg, g>=3, gcd(r,s)=1, 1<r<s,
    deg A=gp, p>=2, beta nonzero.

This keeps the literal source C[P,Q] inside C[x,y]. The coefficient
extension below does not construct a new Keller source or put a formal
root of P in the actual source field.

## 1. Polynomial B is produced before any character projection

Put K0=C(x), choose a with a^g=A, and set L=K0(a). Define the formal unit

    C0=(P/(A^r y^d))^(-1/d)=1+O(y^(-1)) in K0[[y^(-1)]],
    ell=P^(-1/d)=y^(-1)a^(-1)C0.

The actual finite residue is

    B=(1/d) res_y[Q y^(-1)C0 P_y dy] in K0,
    b=B/a=(1/d) res_y[Q ell P_y dy] in L.              (1)

Only coefficients of C0 through y^(-(d+e-1)) can contribute. Its
denominators are powers of A and nonzero integers. Hence this is a
finite rational expression in ACTUAL coefficients of both P and Q;
rationality of B is explicit before a is adjoined.

Differentiate (1) in x and subtract the coefficient residue of the
formal y derivative of Q ell P_x. The mixed derivatives cancel and
ell_x P_y-ell_y P_x=0. Since Q_x P_y-Q_y P_x=-kappa,

    d b'=-kappa res_y(ell dy)=-kappa/a.

Thus, with c=-kappa/d nonzero,

    B'-(A'/(gA))B=c,
    gA B'-A'B=gc A=-(kappa/r)A.                     (2)

This is the swapped already-established coefficient-residue theorem,
including its sign. It needs no assumed constant field, Galois character,
formal inverse, monicity of a key, or global rational root of P.

For completeness, (2) proves polynomiality at EVERY finite point. If B
has pole order h>0 at a root of A of multiplicity n, the leading left
coefficient is (-h-n/g) times the nonzero pole coefficient, impossible.
Outside A=0 the analogous coefficient is -h, also impossible. Therefore
B lies in C[x], with no root or denominator prime discarded. This does
not assert that the complete formal series is valid on a mixed branch.

## 2. The actual cyclic degree may be smaller than g

Write A=C product_i(x-alpha_i)^(n_i), and define

    h=gcd(g,n_1,...,n_N),       m=g/h.

Then [L:K0]=m, and Gal(L/K0) is mu_m acting by a -> zeta a.
The infinity valuation -deg A=-gp is divisible by g and does not change
h; all finite root valuations are retained in this formula.

An elementary verification avoids an unjustified full mu_g action.
Because all roots of T^g-A are constant multiples of a, L/K0 is Galois
with group a subgroup of mu_g, say of order M. Then a^M is rational,
so g/M divides every n_i. Conversely, A is an h-th power in K0, hence
a^m is rational up to a constant root of unity. Thus M>=g/h and M<=m,
giving M=m. In particular the extension may be trivial. Adjoining an
arbitrary named g-th root does not prove a degree-g cyclic field.

Since B in (1) is rational, the exact source-derived character is

    sigma_zeta(b)=zeta^(-1)b,  zeta in mu_m.           (3)

This is automatic, not a hypothesis required to manufacture B. For
m>1 it excludes adding a global constant to this character vector;
for m=1 the character is trivial and imposes no such restriction.

If rho=P^(1/d)=a y times a rational formal unit and
Q=sum_j b_j(x)rho^j, its coefficients satisfy

    sigma_zeta(b_j)=zeta^(-j)b_j.

Thus a coefficient independently known to be a nonzero constant can
force only m|j. The stronger assertion g|j requires the ADDITIONAL
verified premise m=g. The coefficient at j=1-d of the ACTUAL Q expansion is exactly b in (1),
by formal residue change from y to rho. It is not the scalar common-Phi
coefficient at that exponent: the latter is the chosen branch constant
b_infinity. The descent lead has confirmed that actual coefficients
STRICTLY ABOVE 1-d are constants and obey this m-resonance rule; this
packet does not reproduce its full expansion.

## 3. Global character does not kill a chosen infinity constant

The minimal equation a^m=A0 has deg A0=mp. Therefore there are m
unramified points over x=infinity, with a asymptotic to zeta a0 x^p.
The deck action permutes these points. It does not fix one selected
infinity expansion while multiplying its integration constant.

When deg B=p, b=B/a tends at these points to

    b_infinity,zeta=B_p/(zeta a0).

These constants are nonzero and transform exactly as (3). The local
primitive of c/a may have such a constant even though b has a nontrivial
GLOBAL character. Confusing local and global constants gives the invalid
bridge character chi^(-1) => b_infinity=0.

Two exact mutation controls, each with full minimal cyclic degree three:

    g=3, A=(x-1)^2(x+1)^4, B=x^2-1;
    g=3, A=x^5(x^2-1)^2,   B=x^3-x.

In both cases B'-(A'/(3A))B=2/3. Their finite root multiplicities have
gcd one with 3, so m=3. On the infinity branch a asymptotic to x^p,
b_infinity=1; the other limits are its deck translates. These verify
that the character-zero inference fails even with full cyclic degree
and polynomial B. They are compatible ROW controls, not polynomial
Keller pairs, and cannot refute a full-source theorem.

## Exact gain, first gap, and residual

SOURCE PRODUCER: the actual finite residue proves rational and polynomial
B and its exact true cyclic character, without assuming the character.
This source row was already known: no stronger finite-P,Q obligation is
removed by restating it. The genuine adapter correction is to use the
minimal mu_m and preserve all infinity branch constants. Neither full
mu_g nor vanishing first branch constant follows merely from a^g=A.

The first unsupported strengthening is that this character/residue row
forces the q=1 first resonance to disappear, or produces a strict y gap
for the full common-Phi expansion. The descent lead instead retains a
possibly nonzero first constant at 1-d and deck-covariant branch Phi;
its actual common correction has only a one-coordinate unit gap.

Residual source obligation: use remaining finite polynomial P,Q rows,
with these resonant constants and EVERY infinity place retained, to
produce a stronger gap, decreasing source invariant, or complete boundary
constraint. The compatible A,B controls are not those remaining rows.
No degree cutoff, all-positive-flow argument, cover/source transfer,
global root classification promotion, or inverse claim is made here.
