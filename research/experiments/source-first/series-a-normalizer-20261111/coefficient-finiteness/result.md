# Finitely many normalized quadratic shears in each degree

In the birational coordinates $r,v$ of Wright's ring, consider a polynomial
output $Q=r(v+\beta(r))^2+C(r)$ with $\beta(0)=0$ and $\deg C\ge2$. A rational
mate is a rational function $T$ of the original plane coordinates $x,y$ with
$Q_xT_y-Q_yT_x=1$. For fixed $n=\deg\beta$, how many complex polynomials
$\beta$ can admit such a mate?

**Theorem.** There are finitely many such shears in each degree. All their
coefficients, and all coefficients of $C'$ for these outputs, are algebraic
numbers. The additive constant of $C$ is free.

The [rational-mate reduction](../sparse-shear/result.md) gives polynomials
$U,V$ with $U(0)=V(0)=1$, $V=-C'$ and

$$
UV=1-\beta^2-r\beta^4,\qquad
2rU'-U+3rV+6r\beta^2+1=0. \tag{1}
$$

For $\beta\ne0$ put $d=2n+1$ and $K=U-r\beta^2$. Then $\deg U=d$,
$\deg K\le d$, $K(0)=1$, and eliminating $V$ gives

$$
3(K^2-K-r)=2U(U+rU'-1). \tag{2}
$$

We prove that for each $d\ge1$ even (2) has only finitely many complex
pairs under these degree and constant-term conditions.

## Two dominant powers at one radius

Write $U=1+\sum_{i=1}^d a_i r^i$, $a_d\ne0$. Consider a sequence of
solutions of (2), with radii $R\ge1$, possibly different for every member.
Let $M=\max_{1\le i\le d}|a_i|R^i$. Suppose that two different indices
attain $M$, and that $M\to\infty$ and $R/M^2\to0$. Set
$u(z)=U(Rz)/M$ and $k(z)=K(Rz)/M$. Equation (2) becomes

$$
3(k^2-k/M-Rz/M^2)=2u(u+zu'-1/M). \tag{3}
$$

The coefficients of $u$ and $u'$ are bounded. On the closed unit disk,
(3) bounds $\|k\|_\infty^2$ by a constant plus $\|k\|_\infty/M$.
Cauchy's coefficient estimate bounds every coefficient of $k$. Pass to a
subsequence with the same two maximizing indices and with coefficientwise
limits $u_*,k_*$. The two marked coefficients of $u_*$ have modulus one.
Dividing the limiting identity by $u_*^2$ gives

$$
3(k_*/u_*)^2=2(1+zu_*'/u_*). \tag{4}
$$

At any nonzero root $\alpha$ of $u_*$ of multiplicity $h$, the right side
has a simple pole with residue $2h\alpha$. A rational square has even pole
orders. Thus $u_*$ is a monomial, contradicting its two marked coefficients.
No such sequence exists.

## Finiteness of the coefficient set

The solutions of (2) with $a_d\ne0$ form a constructible set defined over
$\mathbb Q$ by coefficient comparison. Each coordinate projection is
constructible, hence finite or cofinite in the complex line (Chevalley's
theorem).

First suppose $a_d\to0$ through nonzero leading coefficients. If every
lower $a_i\to0$, then $U\to1$. Equation (2) bounds $K$ on the unit disk
as in (3), so a subsequential polynomial limit satisfies $K_*^2-K_*=r$.
A constant cannot satisfy this equation and a nonconstant left side has
even degree. Otherwise, along a subsequence $|a_j|\ge\delta>0$ for some
$1\le j<d$. Choose the radius at which the leading term first dominates
all lower positive powers, and put

$$
R=\max_{1\le i<d}\big|a_i/a_d\big|^{1/(d-i)},\qquad M=|a_d|R^d. \tag{5}
$$

Then $R\to\infty$, at least one lower power ties the top, and
$M\ge\delta R^j$. Thus $M\to\infty$ and $R/M^2\to0$, contrary to (4).
For $d=1$ the first case already applies. The possible values of $a_d$
therefore omit a punctured disk about zero. A cofinite set cannot do this,
so $a_d$ takes finitely many values.

Fix one such value. If some lower coefficient takes infinitely many values,
its projection is cofinite. Choose a sequence with $|a_j|\to\infty$.
Equation (5) again gives $R\to\infty$ and $M\ge|a_j|R^j$, which contradicts
(4). All coefficients of $U$ take finitely many values. For each $U$,
(2) is quadratic in $K$ over $\mathbb C(r)$, so there are at most two
choices. Every coordinate of this finite set is algebraic over $\mathbb Q$:
its projection is constructible over $\mathbb Q$, and a finite such subset
of the line lies in the zero set of a nonzero rational polynomial.

## Consequences for the original outputs

Recover $\beta$ from $r\beta^2=U-K$. There are at most two choices,
with algebraic coefficients, and (1) then determines $V=-C'$ by division.
For $\beta=0$, the first equation forces $U=V=1$, contradicting the second.

For example, $\beta(r)=r+\cdots+r^{10}+t r^{11}$ with transcendental
$t$ meets the previous exponent condition since its top offsets include
one. For each such $t$, factoring $1-\beta^2-r\beta^4$ and integrating a
normalized divisor gives a $C$ for which $Q$ has no affine critical point.
The theorem excludes a rational mate for every $C$ of degree at least two.
[Smooth-output construction](../sparse-shear/result.md#smooth-first-outputs-in-every-excluded-degree)

The [degree exclusions](../higher-n/notes.md) leave $n=8$ as the first
undecided degree. The remaining question for every $n\ge8$ is whether any
of the finite algebraic pairs in (2) has $(U-K)/r$ equal to the square of a
polynomial vanishing at zero. General outputs in Wright's ring and the
plane Jacobian conjecture remain open.
