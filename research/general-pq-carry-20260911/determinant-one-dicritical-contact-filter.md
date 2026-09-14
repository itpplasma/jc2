# Determinant-one contact filter for an attached dicritical

12 September 2026. AUTHOR PROOF with exact SymPy replay. Original unrestricted
plane JC2 remains OPEN.

## Necessary contact recursion

Let v be a boundary divisorial valuation with local parameter u and residue
parameter xi. Write

    x=sum_(i>=-a) X_i(xi)u^i,
    y=sum_(j>=-b) Y_j(xi)u^j.

The coefficient of u^(k-1) du wedge dxi in dx wedge dy is

    C_k=sum_(i+j=k) (i*X_i*Y_j' - j*X_i'*Y_j).        (1)

For a Keller pair with J(P,Q)=kappa, one has

    dP wedge dQ=kappa*dx wedge dy.                       (2)

If the boundary is dicritical for the original map, then v(P)>=0 and
v(Q)>=0. The left side of (2) has no negative u-orders, so

    C_k=0 for every k<=0.                                (3)

This is a genuine determinant-one constraint on an eventual original-plane
Newton-Puiseux attachment. If both x and y have poles, its first relation is

    b*Y_(-b)*X_(-a)' - a*X_(-a)*Y_(-b)'=0.                (4)

Higher C_k are the exact successive contact filters; they must be checked
before invoking a dicritical/nonproper-value theorem.

## Frontier effect

The selected D-adic valuation has poles in the target coordinates A and B and
therefore cannot satisfy the dicritical nonnegative-order premise. Auxiliary
Kummer ramification also does not provide the expansions in (1). A future
G1 attachment must construct x(u,xi), y(u,xi), verify (3) at every negative
order, and show that the residue pair (P-bar,Q-bar) is nonconstant.

This contact recursion is necessary, not sufficient: it does not construct a
boundary divisor, force a surviving projector to satisfy it, or prove JC2.
It is the smallest determinant-one invariant currently available for testing
the missing attachment.

## Cubic-like hostile local control

The contact equations alone also survive an explicit original-plane local
model.  Put

    t=x*y=u,       s=x^4*y^3=xi,
    x=xi*u^(-3),   y=xi^(-1)*u^4.

Then `C(x,y)=C(xi,u)`, and for

    P=x^4*y^3,       Q=x^8*y^6+x*y,

one has `P=xi`, `Q=xi^2+u`.  Thus both target residues are finite and
nonconstant.  Direct expansion gives `C_1=-xi^(-1)` and `C_k=0` for every
`k<=0`, while

    J_xy(P,Q)=x^4*y^3=xi

is a nonzero generic unit but not a constant.  The cubic-like source root

    R=x*(y^3+1)-y

has expansion `R=xi*u^(-3)-xi^(-1)*u^4+xi^(-2)*u^9`, hence a pole of order
three.  This is a hostile control only, not a Keller pair: it shows that
negative-order contact cancellation, finite nonconstant residues and a
cubic-like source pole do not supply the missing global constant-Jacobian
condition.

Replay: check_determinant_one_dicritical_contact_filter.py.
