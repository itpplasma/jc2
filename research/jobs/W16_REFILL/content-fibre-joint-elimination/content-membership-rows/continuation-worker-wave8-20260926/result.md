# First non-top H rows with endpoint valuations: precise block

## Same-array reduction for D>=2

Keep the selected strict q-chart=1 pair, nonzero `kappa`, and content sets
`V_P,V_Q`. Put

```text
U_P=Pi_P^2 Pi_Q, U_Q=Pi_P Pi_Q^2,
X=P_(p-1)/U_P, Y=Q_(q-1)/U_Q,
L_P=P_p/U_P=alpha*r^h/U_P, L_Q=Q_q/U_Q=beta*r^k/U_Q.
```
For `D>=2`, the z^1 common-power coefficient is zero and gives the exact
same-array identity

```text
Y = (k*beta/(h*alpha))*r^(k-h)*(U_P/U_Q)*X.       (C2)
```
The first factored membership rows are exactly the two tail systems

```text
[s^(3p-3-r)]X = p*[s^(3p-1-r)]L_P,  0<=r<K_P,
[s^(3q-3-r)]Y = q*[s^(3q-1-r)]L_Q,  0<=r<K_Q,
K_P=deg U_P, K_Q=deg U_Q.
```
Thus the P row prescribes a finite high-degree tail of X, while C2 transports
the entire X to Y and the Q row tests the resulting high-degree tail. This is
a coupled linear coefficient problem once `r,Pi_P,Pi_Q` are fixed. The
quotient coefficients below those tails remain free at this stage; no
rank/valuation contradiction follows without using further rows.

At `a in V_P`, with `m=ord_a(r)`, the exact fibre data give
`P(a,t)=0`, `Q(a,t)=c*t+e`, `P_s(a,t)=kappa/c`. Hence
`ord_a(P_(p-1))>=2` and `ord_a(Q_(q-1))>=1`. Since `ord_a(U_P)=2` and
`ord_a(U_Q)=1`, C2 imposes

```text
ord_a(Y)-ord_a(X)=m*(k-h)+1.
```
At `b in V_Q`, the symmetric fibre data give orders at least 1 and 2 for
`P_(p-1),Q_(q-1)`, respectively; consequently

```text
ord_b(Y)-ord_b(X)=m*(k-h)-1.
```
These are consistent local consequences of C2 and the endpoint rows. They do
not constrain the high-degree tails appearing in the H equations, so they do
not yet eliminate C2 against those rows. The separate H_0,H_1 equations
remain essential because only `Pi_P|P_0`, `Pi_P^2|P_1`, `Pi_Q|Q_0`, and
`Pi_Q^2|Q_1` are available there.

## D=1 boundary

When `D=1`, the z^1 coefficient is `G_0=gamma`, not zero. The exact equation
is

```text
h*beta^(h-1)*r^(k*(h-1))*Q_(q-1)
 - (k*beta^h/alpha)*r^(h*(k-1))*P_(p-1) = gamma.   (D1)
```
Therefore C2 is unavailable. At a P-content root of multiplicity m, the
endpoint orders above and `gamma^d=C*r^w` give

```text
ord(gamma)=m*w/d,
ord(first term)>=k*m*(h-1)+1,
ord(second term)>=h*m*(k-1)+2.
```
At a Q-content root the endpoint lower orders 2 and 1 are exchanged. These
bounds can force an additional vanishing when one displayed term would have
lower order than gamma; they do not give a contradiction uniformly. For
example, the allowed endpoint lower bounds can be exceeded by the free first
correction coefficients, and both terms can then occur at the required order.
No C2-based argument has been applied at D=1.

## Disposition and first missing implication

The first non-top H rows have been reduced to the explicit shared-tail system
above, with endpoint orders and the exceptional D=1 equation kept separate.
This does not eliminate the system against the nonlinear second power row,
`E_1`, `H_0,H_1`, and polynomial termination, nor exhibit a complete pair.
The precise missing implication is that the constrained high-degree tails and
endpoint valuations force an incompatibility with those remaining same-pair
rows, or else a fully terminated nonzero-kappa array attaining the content
budget. The no-content boundary `Pi_P=Pi_Q=1` has `K_P=K_Q=0` and no endpoint
rows, so none of these content conclusions applies there.
