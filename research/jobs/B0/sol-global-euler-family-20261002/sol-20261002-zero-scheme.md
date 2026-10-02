# Universal Euler zero scheme and the missing residue-extension bridge

2 October 2026. Scoped narrowing; no B0 sign promotion.

Frozen source frame supplied by controller: base commit
`d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`; initial worktree patch
SHA-256 `fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
The decisive inputs below are the literal polynomial Keller equations, not a
finite search, profile, or imported source adapter. Context read:
`docs/agent/mathematical-contract.md` and
`research/coord-20260926/proof-paths/b0-path.md`.

## Quantifiers and carrier

Let S=C[x,y], P,Q in S, and J(P,Q)=kappa in C*, without degree or genericity
restrictions on the source. Put R=C[P,Q], K=Frac(R), L=Frac(S), and
mu=[L:K]. Fix r,s in C* (the RNS positive weights are included). Define the
commuting dual derivations

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa.

Thus D_P(P)=D_Q(Q)=1 and D_P(Q)=D_Q(P)=0. For target parameters a,b, put
E_ab=r(P-a)D_P+s(Q-b)D_Q, with source coefficients e_x,e_y.

All assertions about mu-point fibers are restricted to a nonempty target
open U over which F=(P,Q) is finite etale of degree mu. At other centers,
write n(a,b) for the actual finite fiber cardinality, possibly zero.
Etaleness makes every nonempty fiber reduced. No missing fiber point is
silently restored by a field-degree count.

## Exact scheme identification

In S[a,b],

    (e_x,e_y)^t = (1/kappa) [[Q_y,-P_y],[-Q_x,P_x]]
                 (r(P-a),s(Q-b))^t.

The displayed matrix has determinant 1/kappa and is invertible over S.
The diagonal weight matrix is also invertible. Therefore, scheme-theoretically,

    (e_x,e_y)=(P-a,Q-b),
    S[a,b]/(e_x,e_y) = S[a,b]/(P-a,Q-b) ~= S.

The parameter map on this universal zero scheme is exactly F. In particular,
the zero family is etale, but its finiteness is exactly the original
finiteness question. The invertible polynomial source matrix does not turn
this identification into a finite R-module assertion.

At a zero z, write J_F for the source-to-target derivative. Differentiating
the coefficient identity kills derivatives of J_F^{-1}, because P-a=Q-b=0.
Consequently

    dE_ab(z)=J_F(z)^(-1) diag(r,s) J_F(z),
    det dE_ab(z)=rs.

All zeros are simple with eigenvalues r,s, on every nonempty fiber.

## Residue and multiplication algebra, beyond its scalar total

For any center, let B_ab=S/(P-a,Q-b). With the ordered source coordinates
x,y and denominators e_x,e_y, define the global finite-zero residue as the
sum of its local Grothendieck residues. For h in S,

    Res_ab(h dx wedge dy/(e_x e_y))
        = (1/(rs)) sum_{z in F^(-1)(a,b)} h(z)
        = (1/(rs)) Tr_{B_ab/C}(multiplication by h).

This is the simple-zero residue formula; an empty sum is zero. Thus the
entire residue pairing, rather than only Res_ab(1), is

    <h,g>_ab=(1/(rs)) Tr(multiplication by hg).

For any C-basis h_1,...,h_n of B_ab and any ordering z_1,...,z_n of the
fiber, let V_ij=h_i(z_j). Its Gram matrix is (1/(rs)) VV^t, whence

    det(<h_i,h_j>)=(rs)^(-n) det(V)^2.

The determinant is nonzero. Under a basis change C it scales by det(C)^2;
there is no basis-independent scalar determinant beyond its discriminant
line. On U this is exactly the trace-discriminant pairing of the original
finite-etale cover. It yields no additional label distinguishing a retained
place from an omitted place. The all-parameter zero scheme, multiplication
algebras, and residue pairings therefore identify a precise reusable
carrier, but do not yet impose the marked conductor allocation B0-P.

## A finite, exact formulation of the first missing universality step

For h=x or y and j=1,...,mu, consider on U the residue moment

    M_h,j(a,b)=rs Res_ab(h^j dx wedge dy/(e_x e_y)).

It is the rational function Tr_{L/K}(h^j) in K=C(P,Q). The following
condition is equivalent to finiteness of the ORIGINAL polynomial map:

    For h=x,y and all 1<=j<=mu, M_h,j belongs to R=C[P,Q].       (EXT)

Proof of EXT => finiteness: by Newton identities in characteristic zero,
the elementary symmetric coefficients of the mu conjugates of each h
belong to R. Thus the characteristic polynomial of multiplication by h
on L is monic with coefficients in R, and annihilates h. Both x and y are
integral over R. Since S=R[x,y], S is a finite R-module.

Proof of finiteness => EXT: R is integrally closed. For h integral over R,
all conjugates of h are integral, so each power trace is integral over R.
It also lies in K and hence lies in R. This proves the equivalence.

The argument retains the exact same P,Q,x,y and field extension. It does
not replace S by its integral closure or assume a finite invariant lattice.
It is a narrowing, not an independent proof of EXT. Having polynomial
fiber equations, an invertible source coefficient matrix, a constant
finite-zero Jacobian, and a perfect pairing on each fiber does not yet
prove the parameter moments extend polynomially across target
nonproperness. That extension is the first gap in this route. Once EXT is
proved, the usual finite-etale plane conclusion and existing polynomial
inverse lemma form the surviving suffix; no extra marked-sign theorem is
needed for that direct finiteness route.

## Named controls and the exact failed source-extension row

An inverse polynomial control is P=x, Q=y+x^2, kappa=1. There is one zero
for every center, (x,y)=(a,b-a^2); the residue moments are the indicated
polynomials divided by rs, and the rank-one pairing determinant in basis
1 is 1/(rs). This passes EXT and the full-plane source hypothesis.

For m>=2, a Laurent etale control is

    S'=C[x,x^(-1),y],
    P=x^(-m), Q=-(1/m)x^(m+1)y, J(P,Q)=1.

Over U={a!=0}, every fiber has m distinct points, the Euler zero ideal
is again exactly the fiber ideal, and all zero eigenvalues are r,s.
The generic fiber has basis 1,x,...,x^(m-1), with x^m=a^(-1). Its moments
satisfy Tr(x^j)=0 for 1<=j<m but

    Tr(x^m)=m/a.

Thus EXT fails at the precise moment j=m. In that basis the residue Gram
determinant is

    (-1)^((m-1)(m-2)/2) (m/(rs))^m a^(-(m-1)).

This directly falsifies any deduction of polynomial moment or determinant
extension from the common etale/zero-scheme/residue properties alone.
It is NOT a Keller-plane counterexample: the original-plane affine
extension row fails because P=x^(-m) is not in C[x,y], and the source
algebra contains x^(-1). In this SAME control the exhibited target pole
is exactly the negative source exponent. A successful repair must use
P,Q in C[x,y] and S=R[x,y] to exclude these target poles; merely repeating
local zero regularity or the total residue cannot do so.

## Status

Established exactly: universal scheme identification; constant local
linearization; complete finite-fiber residue/multiplication/discriminant
formula; equivalence of the 2mu coordinate moment extension conditions
with finiteness; Laurent falsifier with the precise polynomial-extension
row it fails.

Open: derive EXT for arbitrary polynomial Keller pairs, or derive an
independent marked source inequality from further infinity data. No
marked corner sign, nonproperness exclusion, or polynomial inverse is
promoted by the established residue identities alone.
