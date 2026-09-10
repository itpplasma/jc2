# Two proper-power ends and arbitrarily long original-source jets

AUTHOR DERIVATION, independent review pending. These are exact polynomial
controls, not full scalar-tail branches and not Keller counterexamples.

For any integer K>=1 put alpha=K+1, beta=K+2, L=1, p=6 and q=6K+3. Define

    H=y+x^alpha(y^beta+y^(beta-2)),
    P=H^p+x,
    Q=y+sum_(r=0)^K binom(q/p,r) x^r H^(q-pr).              (1)

Every exponent q-pr is at least three. Thus these are original polynomials,
and their complete marked constant rows are exactly

    P(x,0)=x,                  Q(x,0)=0.                    (2)

Their Jacobian is

    [P,Q]=1+p H^(p-1)H_x
             +3 binom(K+1/2,K) x^K H^2 H_y.                (3)

Consequently [P,Q]=1 modulo x^K in C[x,y], and [P,Q](x,0)=1 identically.
The bracket is nevertheless nonconstant: its coefficient of x^K y^2 is
3 binom(K+1/2,K), which is nonzero.

To prove (3), write the sum in Q as F(x,H). The chain rule gives
[P,Q]=1+pH^(p-1)H_x+(F_H-pH^(p-1)F_x)H_y. Consecutive terms cancel by
(q-pr)binom(q/p,r)=p(r+1)binom(q/p,r+1). The last term is exactly the third
term of (3), since q-pK=3. Also H_x contains x^(alpha-1)=x^K. The first
correction in (3) has y-degree at least p+beta-3>2, while the last one has
the stated coefficient at x^K y^2. This proves both the jet assertion and
the failure of the full Jacobian equation without a degree cutoff search.

## Support, descent and both ends

Each monomial of H has x degree at most alpha, y degree at most beta, and
j-i<=1. Therefore P has support in [0,alpha p] x [0,beta p] and j-i<=p.
For a term x^r H^(q-pr) of Q the x degree is at most
r+alpha(q-pr)<=alpha q, its y degree is at most beta q, and j-i<=q-pr-r<=q.
The added x and y terms obey the same bounds. The unique highest corners
are (x^alpha y^beta)^p and (x^alpha y^beta)^q, and the leading y rows are
x^(alpha p) and x^(alpha q). Thus the prescribed rectangles, strip and
original polynomial descent conditions all hold exactly.

Put x=z^beta and t=z^alpha y, with marking k=0. Then

    D=t^beta+z^(2alpha)t^(beta-2)+z^(-alpha)t,
    A=D^p+z^beta,
    B=z^(-alpha)t+sum_(r=0)^K binom(q/p,r)z^(beta r)D^(q-pr).

A is monic and depressed of degree n=beta p; B is monic of degree m=beta q.
At zero substitute t=z^(-1)tau. Since alpha=beta-1,

    z^beta D(z,z^(-1)tau) -> tau^beta+tau.

The second term of D has strictly higher z order. The added term of A and
every r>0 term of B have higher order than the leading powers; so does
z^(-alpha)t, whose order is -beta>-beta q. Hence

    A_0=(tau^beta+tau)^p,    B_0=(tau^beta+tau)^q.

At infinity substitute t=z^alpha tau. Then

    z^(-alpha beta)D(z,z^alpha tau) -> tau^beta+tau^(beta-2).

The extra A term is lower since beta<alpha beta p. A term with r>0 in B
loses degree beta r(alpha p-1)>0 relative to D^q; the added z^(-alpha)t
has degree zero. Thus

    A_inf=(tau^beta+tau^(beta-2))^p,
    B_inf=(tau^beta+tau^(beta-2))^q.

Both ends are nonmonomial proper-power systems, with slopes epsilon=-1
and delta=alpha. For K=1 the two lower t powers of D coincide; their z
exponents remain distinct and the same endpoint calculation holds.

The elementary arithmetic filters p,q composite, gcd(p,q)=3, and neither
p|q nor q|p hold for every K. No claim is made that these meet every
additional residual-sector hypothesis in the repository.

## Exact logical consequence and limitation

For every fixed finite x-adic order J, take K>=J. Then (1) satisfies all
the displayed geometric and descent conditions, both proper-power ends,
the entire marked rows (2), and the full equation [P,Q]=1 modulo x^J for
every y, but fails [P,Q]=1. Thus no criterion consisting solely of those
conditions and a fixed finite number of x-adic Keller rows can force the
full Keller equation. The degrees grow with J; this does not disprove a
degree-dependent finite verifier or an argument using all rows.

In particular these controls do not satisfy the full fixed-constant Magnus
and scalar equations. Their simultaneous satisfaction in the admissible
L=1 chart would give [A,B]_(z,t)=n eta constant, hence an exactly constant
original Jacobian, contrary to (3). One cannot replace the missing full
equations by the observed endpoint geometry or arbitrarily long fixed jets.
No value of the full-tail trace-dual defect e is assigned to these controls.

Construction supplied by the controller and checked here by independent
chain-rule, support and endpoint calculations. No novelty claim is made.
