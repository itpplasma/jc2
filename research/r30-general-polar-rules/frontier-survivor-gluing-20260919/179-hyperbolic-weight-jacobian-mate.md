# Hyperbolic weighted Jacobian-mate obstruction and M1 repair

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Base current main at the time of writing: `93bdc78c`. This note repairs the
mixed-weight part of the proposed missing-valuation M1 route. It proves a
clean polynomial theorem and explicitly retires the false general valuation
step. It does not by itself produce a missing valuation contradiction or
prove JC2.

## 1. False step to retire

For a general divisorial valuation \(\nu\) of \(\mathbf C(x,y)\), the
inequality

\[
\nu(\partial_x f)\ge \nu(f)-\nu(x)
\]

is false. For example, with

\[
x=t^{-1},\qquad y=t+t^2s,\qquad \nu=\operatorname{ord}_t,
\]

we have \(\mathbf C(x,y)=\mathbf C(t,s)\). Taking
\(f=xy-1=ts\),

\[
\nu(f)=1,\qquad \nu(\partial_xf)=\nu(y)=1,
\qquad \nu(f)-\nu(x)=2.
\]

Thus the proposed deduction
\(\nu(x)+\nu(y)\ge\nu(P)+\nu(Q)\) is not available in this
generality.

Also, for a discrete valuation, whenever both values are nonzero,
\(\nu(x)/\nu(y)\in\mathbf Q\) automatically. There is no separate
irrational-ratio discrete branch.

No downstream argument may consume either assertion.

## 2. Hyperbolic homogeneous normal form

Fix coprime positive integers \(a,b\) and the weight

\[
\operatorname{wt}(x)=-a,\qquad
\operatorname{wt}(y)=b.
\]

Set

\[
T=x^b y^a.
\]

Every nonzero weight-homogeneous polynomial can be written

\[
F=x^r y^s f(T)
\]

for some \(r,s\ge0\) and \(f\in\mathbf C[T]\), after extracting the
coordinate monomial common to its support. Likewise write

\[
G=x^u y^v g(T).
\]

Put

\[
p=-ar+bs,\qquad q=-au+bv.
\]

A direct differentiation gives

\[
J(F,G)=x^{r+u-1}y^{s+v-1}
\left[
(rv-su)fg-pfTg'+qTf'g
\right].                                      \tag{1}
\]

The bracket is a polynomial in \(T\).

## 3. Constant-Jacobian classification

**Theorem.** If \(F,G\in\mathbf C[x,y]\) are nonconstant homogeneous for
the above mixed-sign weight and

\[
J(F,G)\in\mathbf C^\times,
\]

then, up to exchanging \(F,G\) and multiplying by nonzero constants,

\[
F=x,\qquad G=y.
\]

### Proof

If the bracket in (1) has a nonzero monomial \(cT^k\), the corresponding
monomial of the Jacobian has exponents

\[
r+u-1+bk,\qquad s+v-1+ak.
\]

For a nonzero constant Jacobian both must vanish.

Since \(r,s,u,v,k\ge0\), this forces \(k=0\). Indeed, \(k>0\) would
give \(r+u\le1-b\) and \(s+v\le1-a\); the only numerical edge case is
\(a=b=1,k=1,r=s=u=v=0\), where both \(F,G\) are functions of
\(T=xy\) and the Jacobian is zero.

Hence

\[
r+u=1,\qquad s+v=1.                           \tag{2}
\]

The same-coordinate choices in (2) have zero constant term in the bracket:
the remaining terms are divisible by \(T\). Thus, up to exchange,

\[
F=x f(T),\qquad G=y g(T).
\]

Formula (1) becomes

\[
J(F,G)=fg+a fTg'+b Tf'g.                       \tag{3}
\]

Let \(m=\deg f\), \(n=\deg g\). If their leading coefficients are
\(c_f,c_g\), the coefficient of \(T^{m+n}\) in (3) is

\[
c_fc_g(1+an+bm),
\]

which is nonzero. Therefore constancy forces \(m=n=0\). This proves the
claim. \(\square\)

## 4. No polynomial mate for a genuine mixed-weight edge

**Corollary.** Let \(H\in\mathbf C[x,y]\) be homogeneous for the same
mixed-sign weight. If there exists \(R\in\mathbf C[x,y]\) with

\[
J(H,R)=1,
\]

then \(H\) is, up to a nonzero scalar, \(x\) or \(y\). In particular,
a genuine multi-term mixed-weight edge has no polynomial Jacobian mate.

### Proof

Decompose \(R=\sum_w R_w\) into weight-homogeneous pieces. If
\(\operatorname{wt}(H)=h\), then every
\(J(H,R_w)\) is homogeneous of weight

\[
h+w+a-b.
\]

The weight-zero component of \(J(H,R)=1\) therefore supplies one
homogeneous piece \(R_{b-a-h}\) satisfying

\[
J(H,R_{b-a-h})=1.
\]

Apply the theorem. \(\square\)

## 5. What this does and does not repair

This closes the previously stated subproblem

\[
J(H_0,R_1)=1
\]

whenever \(H_0\) is a genuine multi-term hyperbolic weighted edge.

It does **not** prove that a missing divisorial valuation produces such a
single pairing. In a full weight expansion

\[
P=P_0+P_1+\cdots,\qquad Q=Q_0+Q_1+\cdots
\]

with \(J(P_0,Q_0)=0\), the first weight-zero Jacobian layer can contain
several cross terms

\[
\sum_{i+j=k}J(P_i,Q_j)=1,
\]

not merely one \(J(H_0,R)\). A legal approximate-root or target
transformation reducing that complete layer to one mate remains unproved.

Thus the repaired M1 frontier is:

\[
\boxed{
\text{reduce the first nonzero Jacobian layer of an actual missing-end
expansion to one hyperbolic homogeneous mate, or construct a genuine
multi-pair cancellation survivor.}
}
\]

The theorem above is safe to consume in such a reduction; the retired
valuation inequality is not.

**Status: NEW AUTHOR THEOREM; REVIEW REQUIRED.**
