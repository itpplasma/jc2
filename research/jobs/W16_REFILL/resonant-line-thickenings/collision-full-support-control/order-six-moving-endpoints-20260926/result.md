# Order-six repair fiber with moving collision endpoints

**Disposition: scoped narrowing.** For the capsule's fixed line pair and collision at (t_1=1,t_2=-1), the full moving-endpoint equations can be solved uniquely as formal series for every prescribed coefficient array. They therefore add no compatibility equation to the bounded twelve-parameter lower-jet family. The order-six repair compatibility ideal over that family is still unclassified; the seven sampled inconsistent fibers do not prove it empty.

## Exact endpoint calculation

For

```text
p=t^4+t^3-t+31/64
q=t^6+(3/2)t^5+(3/8)t^4-(25/16)t^3+t/16
```
the collision at (t_1=1,t_2=-1) has (p(1)=p(-1)=95/64) and (q(1)=q(-1)=11/8). Differentiation gives

```text
[[p'(1),-p'(-1)],[q'(1),-q'(-1)]] = [[6,2],[83/8,37/8]],
determinant = 7.
```

Equivalently, for the divided differences (F=(P(s,t_1)-P(s,t_2))/(t_1-t_2)) and (G=(Q(s,t_1)-Q(s,t_2))/(t_1-t_2)), the endpoint Jacobian in ((t_1,t_2)) has determinant (7/4) at (s=0,(t_1,t_2)=(1,-1)). It is a unit in the formal power series ring.

The formal implicit function theorem therefore gives unique series (t_1(s),t_2(s)), with initial values (1,-1), solving (F=G=0), for any prescribed formal (P,Q) whose constant-in-(s) terms are this (p,q). In particular, the first-order equations

```text
r(1)-r(-1)+p'(1)*tau1-p'(-1)*tau2=0,
v(1)-v(-1)+q'(1)*tau1-q'(-1)*tau2=0
```

uniquely determine ((tau1,tau2)) for every first jet ((r,v)); they do not require either jet to agree at the two endpoints. At each later order the same invertible matrix determines the next endpoint coefficients from the already chosen polynomial jets. This handles all moving-endpoint equations on this fixed endpoint fiber without dividing on any additional stratum. It says nothing about other line pairs where this determinant vanishes.

## Repair system and remaining ideal

The capsule verifier checks the exact fixed prefix through power rows (s^0,…,s^5), Jacobian rows (s^0,…,s^4), all displayed literal-membership rows, and terminal (t)-degrees ((12,18)). With the displayed lower jets fixed, the unrestricted degree-compatible order-six system has coefficient/augmented ranks ((27,28)), so that fiber has no repair.

For the verifier's bounded twelve-parameter lower-jet family, the coefficient matrix remains fixed of rank 27. Consistency is the vanishing of its left-kernel compatibility vector, giving at most nine scalar equations in those twelve parameters. The endpoint equations just computed eliminate uniquely and impose no further equations on that parameter family. I did not compute the common zero locus of the lower-row solution ideal and these order-six compatibility equations. Consequently this result does not show that all bounded fibers fail, and the verifier's degree caps are not established for every source-admissible array.

## Verification and limit

Ran the capsule `verify_repair.py` with Python 3.14 / SymPy 1.14.0; it passes the exact collision, finite power/Jacobian rows, membership checks, terminal-degree checks, and baseline order-six ranks `(27,28)`. The local `verify_moving_endpoints.py` independently checks both endpoint matrices and determinants exactly.

**Missing bridge:** classify the vanishing locus of the order-six left-kernel equations after imposing all lower-row equations over the full source-admissible coefficient family, with source-derived bounds for every jet. A compatible order-six point would still need later rows and polynomial termination; emptiness in the current bounded family would not by itself exclude actual charts. No uniform resonant-branch conclusion follows.
