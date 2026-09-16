# R9-08 theorem: all-k translated Newton hull and exclusion off the 2/3 cluster

Status: AUTHOR PROOF inside the `m=c=0`, one-contact, `s=2k-2`, `v=0` Laguerre presentation. The Laguerre presentation itself is rederived from its finite coefficient formula below rather than promoted from an unregistered note. This theorem does NOT yet exclude the repeated `v(w)=2/3` cluster.

Let

`s=2k-2`, `n=s+1=2k-1`, `theta^2=(3k-1)/3`,
`pi=theta^-1`, `v(pi)=1`, `v(3)=2`,
`delta=theta(1+w)`.

Set

`B(delta)=L_s^(theta-s)(delta)`,
`A(delta)=L_s^(theta-s-1)(delta)`,

and scale

`Bbar(w)=s! theta^(-s) B(theta(1+w))`.

The contact polynomial is

`C0=2delta B'+[2delta(3k-2)-2k+theta+4]B`,                 (1)

which is algebraically identical to the R8 formula after the contiguous identity `delta B'=theta A-(theta-s)B`. Define

`Cbar(w)=s! theta^(-(s+1)) C0(theta(1+w))`.                (2)

A full v=0 solution also obeys the origin equation, equivalently at `C0=0`,

`3(4k-3) delta B^3 L=2k`,
`L=2delta(3k-1)+2k-theta`.                                (3)

## 1. Reversed Laguerre recurrence

Define

`E_m=L_m^(theta-m)(theta)`.

The finite coefficient formula gives

`E_m=[u^m](1+u)^theta exp(-theta u)`
`   =[u^m] exp(theta(log(1+u)-u))`.                        (4)

Hence, by logarithmic differentiation,

`(m+1)E_(m+1)=-m E_m-theta E_(m-1)`.                      (5)

Put

`e_m=theta^(-m) E_m`.

Then

`e_0=1`, `e_1=0`,
`(m+1)e_(m+1)=-pi(m e_m+e_(m-1))`.                       (6)

The translation formula follows by regrouping the same finite coefficient sum:

`Bbar(w)=sum_(i=0)^s b_i w^i`,
`b_i=(-1)^i (s!/i!) e_(s-i)`.                             (7)

No analytic Laguerre theorem or reality assumption is used.

## 2. Exact valuations of the reversed coefficients

Write `f(r)=v_3(r!)`. For every `j>=0`,

`v(e_(3j))=-2f(j)`,                                       (8a)
`v(e_(3j+2))=1-2f(j)`,                                   (8b)

and for `j>=1`,

`v(e_(3j+1))=2-2f(j-1)`.                                 (8c)

Proof is a strict-valuation induction from (6).

For `e_(3j)`, use (6) at `m=3j-1`. The two terms inside the parentheses have valuations

`1-2f(j-1)` and `2-2f(j-2)`

(with the second absent for `j=1`); the first is strictly lower. Division by `3j`, whose valuation is `2+2v_3(j)`, gives (8a).

At `m=3j`, the terms `3j e_(3j)` and `e_(3j-1)` have valuations

`2-2f(j-1)` and `1-2f(j-1)`;

the second is strictly lower, giving (8c).

At `m=3j+1`, the terms `(3j+1)e_(3j+1)` and `e_(3j)` have valuations

`2-2f(j-1)` and `-2f(j)`;

the second is lower by `2+2v_3(j)`, giving (8b). No cancellation is possible at any step.

## 3. The complete Newton hull of Bbar

Use (7)-(8) and Legendre's formula. The lower hull can be written uniformly by `s mod 3`.

### (B0) s=3q

The hull is

`(0,2q) ---- (s,0)` with slope `-2/3`.                    (9)

For example if `m=s-i=3j`,

`v(b_i)=2j+2v_3(binomial(q,j)) >=2j=2m/3`.                (10)

For `m=3j+1,3j+2`, the corresponding formulas contain additional nonnegative valuations of `j binomial(q,j)` or `(j+1)binomial(q,j+1)` and lie strictly above the line. The endpoints are equalities.

### (B1) s=3q+1

The hull is

`(0, 2q+2+2v_3(q)) -- (1,2q) -- (s,0)`.                  (11)

The long second edge has slope `-2/3`. For `m<=3q` the same factorial argument gives `v(b_i)>=2m/3`, with equality at `i=1` and `i=s`. At `i=0`, (8c) gives the displayed exact valuation.

### (B2) s=3q+2

The hull is

`(0,2q+1) -- (s-2,1) -- (s,0)`.                          (12)

The first edge has slope `-2/3`, the last slope `-1/2`. For `m>=2`,

`v(b_i)>=(2m-1)/3`,                                      (13)

with equality at `m=s` and `m=2`; `b_(s-1)=0`, and `b_s=1`.

All inequalities are just valuations of factorial quotients; no finite-k interpolation occurs.

## 4. Differential contact operator and the Cbar hull

From (1)-(2), with `z=1+w`, one gets the exact operator

`Cbar = 2pi(1+w) Bbar'`
`     + [3n+(3-n)pi+(3n-1)w] Bbar`.                      (14)

At weight `v(w)=2/3`, the term `2pi Bbar'` lies one third above the B-edge, while `(3n-1)wBbar` lies two thirds above. The support of the initial B-edge determines whether the derivative initial form vanishes in characteristic 3:

- if `s=3q+1`, every B-edge exponent is `1 mod 3`, so its derivative is nonzero;
- if `s=3q` or `s=3q+2`, every B-edge exponent is `0 mod 3`, so its derivative is zero and the first possible contact height is two thirds above the B-edge.

This gives the long `2/3` contact edge. The endpoint coefficients follow directly from (14), `b_s=1`, `b_(s-1)=0`, and

`b_(s-2)=-s(s-1)pi/2`.                                    (15)

The resulting all-k contact root classification is:

### (C0) k=0 mod 3, equivalently s=1 mod 3

Every contact root has

`v(w)=2/3` or `v(w)=1/2`.                                 (16)

The `2/3` edge runs from exponent `0` to `s-1`; the final length-two edge has slope `-1/2` from exponent `s-1` to `s+1`.

### (C1) k=1 mod 3, equivalently s=0 mod 3

The hull is

`(0,2s/3+1) -- (1,2s/3) -- (s+1,0)`.                     (17)

Thus one root has `v(w)=1`, and all remaining `s` roots have `v(w)=2/3`.

Indeed at the left endpoint, the unique lowest term of `Cbar(0)` is `(3-n)pi b_0`, while in `[w]Cbar` the unique lowest term is `(3n-1)b_0`; hence the first edge residual is a nonzero scalar times `1+u`, so the slope-one root satisfies

`w/pi = -1  (mod pi)`.                                   (18)

### (C2) k=2 mod 3, equivalently s=2 mod 3

There is a length-two final edge of slope `-1/2`, a long edge of slope `-2/3`, and every remaining root satisfies

`v(w)>1`                                                   (19)

(possibly `w=0`; no exact deep slope is needed).

For the long edge, `[w]Cbar` has exact valuation `2q+1`, while the top endpoint at exponent `s-1` has valuation 1. At the left, (14) and (8) give `v(Cbar(0))>=2q+3` whenever it is nonzero, proving (19).

To see `[w]Cbar` has exact valuation `2q+1`, the two potentially minimal terms are `4pi b_2` and `(3n-1)b_0`. The recurrence (6) gives, at leading order,

`b_0 = -2pi b_2/s`,                                       (20)

and since `s=2 mod 3`, their residues sum to a nonzero element of the residue field. Hence no cancellation occurs.

These hulls specialize exactly to the finite checker of checkpoint 16, but the proof is independent of it.

## 5. Origin equation excludes every non-2/3 edge

Scale

`B=theta^s Bbar/s!`,
`L=theta Lbar`,
`Lbar=2(3k-1)(1+w)-1+2kpi`.                              (21)

Let `F=v_3(s!)`, `a=v_3(4k-3)`. Equation (3) would imply

`2a-3s-6F+3v(Bbar)+v(Lbar)=2v_3(k)`.                     (22)

### Slope 1/2 roots

They occur only for `k=0,2 mod 3`. The w-term of Lbar is uniquely minimal, so

`v(Lbar)=1/2`.                                             (23)

For `k=0 mod 3`, Bbar has no `1/2` edge and its highest monomial is uniquely minimal, hence `v(Bbar)=s/2`.

For `k=2 mod 3`, the Bbar top residual is, up to a unit and a monomial,

`u^2-1`,

whereas the Cbar top residual is

`u^2+1`.

They are coprime in characteristic 3, so again `v(Bbar)=s/2` at a contact root. The left side of (22) is therefore

`2a-(3/2)s-6F+1/2`,                                       (24)

a half-integer, while the right side is an even integer. Contradiction.

### The isolated slope-one root, k=1 mod 3

By (18), `w/pi=-1` in the residue field. In Lbar/pi the residue is

`2k+2(3k-1)(w/pi)=2+(-1)=1`,

so `v(Lbar)=1`. From the B-hull, `v(Bbar)=2s/3`. Also `v_3(4k-3)=v_3(k)=0`. Equation (22) becomes

`-s-6F+1=0`,                                               (25)

impossible for `k>=4`.

### The deep root(s), k=2 mod 3

For any root with `v(w)>1`, the constant coefficient of Bbar is uniquely minimal, so

`v(Bbar)=(2s-1)/3`.                                        (26)

The term `2kpi` is uniquely minimal in Lbar, hence `v(Lbar)=1`. Again `v_3(4k-3)=v_3(k)=0`, and (22) becomes

`-s-6F=0`,                                                  (27)

impossible for every `s>=2`.

## Theorem

Every common zero of the v=0 contact and origin equations `C0=O0=0` must lie in the single translated 3-adic cluster

`v(delta/theta-1)=2/3`.                                   (28)

All contact roots with valuation `1/2`, `1`, or `>1` are excluded uniformly for every `k>=2`.

This is a genuine all-k reduction, not a finite resultant. It automatically covers both complex embeddings of theta because it uses the unique ramified prime above 3.

## First gap: the repeated 2/3 cluster

On the `2/3` edge the initial residuals of Cbar and Bbar share the same repeated residue root. Therefore `v(Bbar)` at an actual contact root is strictly higher than the coarse edge value, and (22) cannot yet be evaluated terminally.

The next attack is a second Newton blow-up at that common residual root. The recurrence (6), rather than a growing resultant, should control the lifted cluster.

## Persistence decision

**FOLLOW THROUGH.** Introduce a cubic ramified parameter `rho` with `rho^3=pi^2`, write `w=rho(-1+eta)`, and derive the next initial forms of Bbar and Cbar from (6). Compute the origin valuation on every lifted eta-edge. If the repeated cluster recursively reproduces itself, encode the recursion in the base-3 digits of `s`; if it terminates, the resulting finite residue obstruction closes v=0 for all k.
