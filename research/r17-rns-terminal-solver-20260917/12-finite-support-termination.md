# Native finite support: the first mixed Newton face and the true surviving obstruction

17 September 2026. Status: AUTHOR-PROOF; independent review required.
Terminal verdict in this note: OPEN.

This note separates two statements which must not be confused:

1. the corrected Faber/rectified `T_j` series of note 10 is generally infinite,
   even when the original P,Q are polynomials;
2. the ORIGINAL finite support nevertheless has a useful bottom-up consumer at
   the first mixed Newton face adjacent to the monomial short edge forced by
   note 11.

The second statement gives a direct escaping-graph contradiction whenever that
face has a simple nonzero root. Hence after the two-edge theorem the only
remaining mixed-face obstruction is genuinely repeated-root.

## 1. Setup at a monomial highest-y edge

Assume the note-11 conclusion on the y-edge,

    b(x)=x^u,

so the coefficient of `y^(rv)` in P is literally `x^(ru)`. Write

    P(x,y)=sum_(j=0)^(rv) p_j(x)y^(rv-j),
    p_0=x^(ru),                                             (1)

and put `d=rv`, `t=y^-1`. On the fibre P=p define the actual polynomial

    F_p(x,t)=t^d(P(x,t^-1)-p)
            =x^(ru)+sum_(j=1)^d p_j(x)t^j-p*t^d.            (2)

Because P has a polynomial Keller mate, U2's original source-line lemma says
that the positive-y coefficients of P have no common root. Since
`p_0(0)=0`, some `p_j(0)` with `1<=j<d` is nonzero. Consequently the lower
Newton polygon of (2), starting at `(ru,0)`, reaches the t-axis strictly before
the parameter point `(0,d)`.

Let E be the FIRST compact lower edge leaving `(ru,0)`. Choose coprime positive
integers A,B such that every exponent `(i,j)` on E satisfies

    A*i+B*j=n=A*ru.                                      (3)

The t-axis intercept is

    lambda=n/B=A*ru/B < d.                               (4)

In fact `lambda<=j0<=d-1`, where j0 is the least t-axis exponent present in
(2). The parameter term `-p*t^d` therefore lies strictly above E.

Set

    x=tau^A X,       t=tau^B.                            (5)

After dividing (2) by `tau^n`, the initial polynomial is

    G(X)=sum_((i,j) in E) c_(i,j) X^i,                   (6)

independent of p. It has leading term `X^(ru)` and at least one other term.

## 2. A simple nonzero face root produces an original escaping branch

Suppose G has a simple nonzero root X0. The implicit-function equation obtained
from (2),(5) has derivative `G'(X0)!=0`, so there is a unique convergent branch
for every fixed p,

    X=X(tau,p),    X(0,p)=X0,                            (7)

and its formal coefficients belong to C[p]. Thus

    x=tau^A X(tau,p) -> 0,
    y=tau^(-B) -> infinity,
    P(x,y)=p.                                            (8)

This is an escaping branch in the ORIGINAL source plane; (5) is only its
Puiseux parametrization, not a source-coordinate change.

## 3. Exact differential order

Differentiate P in the original variables. A monomial from E contributes to
`P_y` at common tau-order

    n-B(d-1).                                            (9)

The coefficient at X is

    H(X)=sum_E (d-j)c_(i,j)X^i.

Using (3), `j=(n-A*i)/B`, hence

    H=(d-n/B)G+(A/B)X G'.                               (10)

At the simple nonzero root X0,

    H(X0)=(A/B)X0 G'(X0) != 0.                          (11)

Therefore

    ord_tau P_y=n-B(d-1).                               (12)

Also `ord_tau dx=A-1`. Along a P-fibre the Keller equation gives exactly

    dQ=-kappa*dx/P_y.                                   (13)

Combining (3),(4),(12),

    ord_tau(dx/P_y)
       =A-1-n+B(d-1)
       =A-1+B(d-1-lambda) >= 0,                         (14)

because `lambda<=d-1`. Thus dQ is regular at tau=0.

The substituted actual polynomial Q is a finite Laurent series in tau after
inserting (7). A negative Laurent term would differentiate to a negative-order
term, contradicting (13)-(14). Hence Q has a finite limit

    Q(x(tau,p),y(tau)) -> q0(p).                        (15)

Only finitely many coefficients of (7) can enter the constant Laurent
coefficient of a fixed polynomial Q; those coefficients are polynomial in p.
Thus

    q0 in C[p].                                         (16)

For every p in C, the original source therefore has escaping arcs whose target
limit is `(p,q0(p))`. The entire closed polynomial graph is contained in the
nonproper set. The exact no-affine-line-component theorem used in U2 note 05
then contradicts a constant nonzero Jacobian. Hence:

    BOXED: the first mixed Newton face E can have NO simple nonzero root. (17)

This proof retains all lower mixed rows: they determine the actual Newton edge
E and its complete face polynomial G.

## 4. What survives: an exact repeated-root mixed face

A nonconstant polynomial G with no simple nonzero root can still exist. After
factoring the possible zero root,

    G(X)=X^h prod_nu (X-alpha_nu)^(m_nu),
    alpha_nu!=0,     m_nu>=2.                            (18)

Thus note 11 plus the original source-line lemma and (17) reduce the monomial
short-edge problem to a repeated-root mixed Newton face. This is the precise
place where the easy escaping-branch argument stops; dividing by G' or assuming
a generic root would be invalid.

The U2 repeated-face note gives an unbounded critical-point theorem for one
important repeated family, but explicitly does not classify arbitrary coupled
rows. Therefore (18) cannot currently be handed to U2 RB by analogy.

## 5. Why corrected-series nontermination is not a finite-support proof

The rectified series of note 10 uses

    h=p^(1/r),  K=h/a,  z=t*K^(-1/u).

These normally have infinite tails. Hence polynomial P,Q do not make the
corrected T_j vanish for large j. The tempting implication

    nonzero T_j -> infinitely many native rows -> contradiction

is false. The actual endpoint is the inhomogeneous constant row

    u*a*W'-a'*W=(kappa/r)*a,                            (19)

and its exchanged analogue. The repeated-root worker's classification of
(19), combined with the opposite edge, is what produced the monomial short
edge in note 11.

## 6. Full-equation rational falsifier

The known rational control makes the limitation especially sharp. Put

    C=x*(1+x*y),       Z=y/(1+x*y).

Then `J(C,Z)=1`. For any coprime r,s>1,

    P=C^r,
    Q=C^s+Z/(r*C^(r-1))                               (20)

has exact bracket one as a rational pair and has the same kind of monomial
boundary roots and fully integrable formal edge towers. But Q has genuine
finite poles. Thus neither all homogeneous edge equations nor their endpoint
ODEs can replace literal polynomiality of the interior coefficients. This is a
falsifier of an edge-only closure, not a polynomial Keller counterexample.

## 7. Next exact finite-support target

The surviving target is now narrower than note 08:

* one rectangle edge is monomial by note 11;
* its first mixed Newton face must have only repeated nonzero roots by (17);
* for `(r,s)=(2,3)` the first ordinary lower edge row is already literally
  divisible by the shared root, by note 09;
* the repeated cluster must nevertheless terminate inside a finite original
  polynomial while satisfying the opposite-edge tower and the nonzero constant
  row.

The next proof must either show that such a repeated mixed face forces an
actual affine critical point, or promote its native divisibilities to the exact
U2 BP/RB hypotheses. No such universal promotion is asserted here.

OPEN
