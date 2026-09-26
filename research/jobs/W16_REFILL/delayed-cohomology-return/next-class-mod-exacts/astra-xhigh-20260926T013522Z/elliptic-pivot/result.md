# Two forbidden infinity faces of the same-source elliptic pencil

AUTHOR-LEVEL — genuine narrowing; independent Astra xhigh review pending.
Consumer: W16_INTEGRALITY. Mode: DISCOVER, then hostile-control/REPAIR.
Frozen base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
No promotion, source existence, full profile exclusion, or W16 closure.

## Frontier and result

Keep the frozen elliptic candidate's SAME finite P,Q,H, over C, with d>=4,
J_st(P,Q)=kappa!=0 and membership in

    I=C[s,t] intersect C[u,c], u=1/s, c=s^3*t+s.

Write R=s^(d+1)(s-1)^(d-1), S=s(s-1), n=d+1. The input candidate supplies

    P=R^2*t^(2d)+A1*t^(2d-1)+...,  A1=(R/S)*U,
    H=Q^2-P^3-P=K0*t^n+K1*t^(n-1)+...,
    K0=-kappa*s^(d+2)*(s-1)^d,
    K1=-kappa*n/(2d)*U+gamma*R,  gamma in C,
    deg U<=3d, deg_t Q=3d,
    J_st(P,H)=2*kappa*Q.

All omitted coefficients remain the original finite arrays; no membership
row, source endpoint, or nonzero-J hypothesis is discarded.

**New necessary cut: deg U<=3d-2, hence deg A1<=5d-4 and deg K1<=3d-2.**
Equivalently, the two highest previously allowed coefficients of U vanish.
The proof uses a branch of the actual generic fibre H=h over C(h), and a
one-unit disagreement between two orders of the SAME differential. It uses
neither the inverse differential tower nor a residue formula. It is
conditional on the displayed input identities, not an independent review
of the frozen candidate's derivation.

This cut is not supplied by the trace packet: for r=0,1 the top data
U=R*S*s^(d-r-2) have the forbidden degree 3d-r but make
(A1/R^2) ds=s^(d-r-2) ds polynomial and exact. These are coefficient
controls only, not full nonzero-J pairs.

First gap after this result: the remaining finite arrays are not excluded.
Falsifier: an error in the exact chart coefficients or branch orders below,
or a full same-source solution with either forbidden coefficient nonzero.
Forbidden inference: degree alone identifies a source, a finite target
critical point has mu preimages, or every boundary point maps to infinity.

## Exact local calculation

Put Ptilde=P(1/u,u^2*(u*c-1)) and similarly Htilde,Qtilde. These are
polynomials by membership. Their degrees in c are 2d,n,3d. The chain rule
and the elliptic identity give, on any smooth branch of Htilde=h,

    J_uc(Ptilde,Htilde)=-2*kappa*u*Qtilde,
    eta=dPtilde/(2*Qtilde)=-kappa*u*du/Htilde_c.       (1)

This is an identity of rational differentials; it does not divide away
points where a displayed denominator vanishes.

Suppose deg U=3d-r, r=0 or 1, and let b!=0 be its leading coefficient.
Write p_j(u),h_j(u) for the c-coefficients. Direct substitution gives

    p_(2d)=u^(2d)*(1-u)^(2d-2),
    p_(2d-1)=u^(6d-3)*A1(1/u)
                    -2d*u^(6d-1)*R(1/u)^2
             =b*u^(d-1+r)+higher powers,
    h_n=-kappa*u^n*(1-u)^d,
    h_(n-1)=u^(3d)*K1(1/u)-n*u^(3d+2)*K0(1/u)
             =a*u^r+higher powers,
    a=-kappa*n*b/(2d).

All lower p_j,h_j are polynomials in u; no coefficients are set to zero.
Use w=1/c and F(u,w)=w^n*(Htilde(u,1/w)-h). For ell=n-r the substitution
w=u^ell*v gives

    u^(-n)*F(u,u^ell*v)=-kappa+a*v+terms divisible by u.

Indeed the remaining w^j terms, j>=2, have order at least 2ell>n.
Since a!=0, solving coefficients recursively produces a unique formal
branch with uniformizer u and

    w=L*u^ell*(1+O(u)),  L=kappa/a=-2d/(n*b),
    ord_u F_w=r.

It is a branch of the unchanged H=h, not an invented covering. Along F=0,
Htilde_c=-w^(2-n)*F_w, so (1) yields

    ord_u eta=1+(n-2)*ell-r.                         (2)

If Ptilde has a pole of order 2m on this branch, Qtilde^2=Ptilde^3+Ptilde+h
forces Qtilde to have pole order 3m. Differentiating its nonzero leading
term in characteristic zero then gives the elementary local identity

    ord_u(dPtilde/(2*Qtilde))=m-1.                   (3)

No global Riemann-Hurwitz theorem or unverified external theorem is used.

## First face: r=0

Here ell=d+1. The top two terms of Ptilde have order -2d^2; every lower
c-term has order at least -(2d-2)*(d+1)=-2d^2+2. Their leading sum is

    L^(-2d)*(1+b*L)=L^(-2d)*(1-d)/(d+1) != 0.

Thus Ptilde has pole order 2d^2. Formula (3) gives d^2-1, whereas (2)
gives d^2. Contradiction. In particular this branch cannot escape the
argument by mapping to a finite elliptic point: its P pole is explicit.

An independent algebraic check of this first exclusion is available.
For the weight ord(u)=1, ord(c)=-(d+1), set X=u^(d+1)*c. The initial
polynomial of Ptilde, after its u factor is removed, is
X^(2d-1)*(X+b), which is not a square. Htilde and Ptilde have strictly
higher weight than Ptilde^3, so the full power identity would make this
initial polynomial a square (Q_initial^2=P_initial^3). This is impossible.

## Hostile control and repair: r=1

A blanket claim that the next initial polynomial is never a square fails.
Now ell=d. The only possible initial terms of Ptilde are

    P_initial=u^(-2d*(d-1))*f(X),  X=u^d*c,
    f(X)=X^(2d-2)*(X^2+b*X+g),  g=p_(2d-2)(0).

All lower c-powers have strictly higher weight. The full power identity
forces f to be a square: Htilde has weight 1-d^2, greater than
-6d*(d-1), and Ptilde also has greater weight than its cube. Factorization
in C[X] therefore forces g=b^2/4. This completion really passes the
initial power equation, with

    f=X^(2d-2)*(X+b/2)^2,
    q=X^(3d-3)*(X+b/2)^3,  q^2=f^3.

Retain this control instead of calling the square test an exclusion.
On the actual H-branch, however, X tends to X0=1/L=-n*b/(2d), and

    X0+b/2=-b/(2d) !=0.

Hence Ptilde still has pole order 2d*(d-1). Formula (3) gives
 d*(d-1)-1; (2) gives d*(d-1). This repaired ramification argument excludes
the second face even after its strongest square completion.

## Boundary of the conclusion and next discriminator

The next degree, deg U=3d-2, prevents extrapolation. The same H-branch has
ell=d-1, ord F_w=2, and ord eta=(d-1)^2-1. If
 g=p_(2d-2)(0)!=0, that lower coefficient now DOMINATES the top two P terms:
it gives a P pole of order 2*(d-1)^2. Formula (3) then agrees exactly.
This is a compatible local valuation control, not a full polynomial pair.
Its leading coefficient comparison in (1) further requires

    g=((d-1)^2*(d+1)*b/(2d))^2.                      (4)

Indeed the chart side of eta has leading coefficient L^d; the elliptic
side has coefficient -m*epsilon*g^(-1/2)*L^(d-1), m=(d-1)^2,
epsilon^2=1. Squaring their equality gives (4). This does not prove a
continuation, and the separate g=0 stratum is not excluded here.

The finite critical scheme (Q,3P^2+1) is a reduced inverse image of the
two elliptic critical points. Its support can be counted only on the actual
source. Neither those two values nor deg_t H fixes the number of inverse
images or the contributions at infinity. No critical-count/Bezout
contradiction is established. The new information here is instead a
branchwise pole order and a coefficient forced by the SAME source.

Proposed capsule: **W16_INTEGRALITY / joint infinity Newton admission**.
Premise -> consequence: the full finite chart arrays and elliptic equations
must admit every boundary Newton branch with (1); on the first surviving
face with b*g!=0, impose (4), then test the second joint Newton face of
Ptilde,Qtilde,Htilde, including its polynomial support, for all d>=4.
Executable target: substitute c=X/u^(d-1), retain every coefficient on the
two lowest nonzero joint faces, eliminate the Q-face using Q^2=P^3+P+H,
and impose J_uc(P,H)=-2*kappa*u*Q on that same face. Keep the b=0 and g=0
strata separate. Return an all-d face obstruction or a compatible face
certificate; do not extend a finite inverse-series prefix.
Exact missing premise for a full exclusion: a same-array condition that
prevents the lower P/Q coefficients from realizing this compatible pole
order and coefficient (4), or an obstruction on another actual branch.
Hostile control: the r=1 square completion and the r=2 valuation/coefficient
balance above. Falsifier: a compatible joint face satisfying all tested
identities defeats an exclusion at that face; it is not a source witness.

## Evidence and provenance

Read the frozen elliptic and trace packets, both AUTHOR-LEVEL pending
independent review. Their SHA256 digests, respectively, are
`a10c11a01ecc4a9431674542d87df135b00680736dd64dbf32c194d0a50d9af5` and
`a78c1a2f1e69d3d49131532806496a1872302b890d0462f07d3943edcb047401`.
The trace packet is context only; none of its new claims is a premise here.

Scratch `elliptic-pivot-scratch/verify.py` checks d=4,5,7 over exact rational
function fields: chart coefficient extraction, both order disagreements,
the repaired square/cube identity, a mutated square coefficient, and the
next-stratum valuation balance. A separate positive P=s,Q=t elliptic
control checks signs and the finite critical Hessian; it is outside this
I/profile and is never transferred to it. Command: `timeout 120 python3
/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/elliptic-pivot-scratch/verify.py`.
All checks passed in under one second. The universal proof is above, not
the finite samples. Only this result.md is persisted in the assigned subtree.

Verifier SHA256: `b3259bfeee7bb2e9be88a429b320f5daece81faba1b3fb39d2ddc0936826e41c`.
Scratch `freeze.json` records this file digest and the deterministic,
output-only unified patch digest against an absent result.md at the frozen base.
