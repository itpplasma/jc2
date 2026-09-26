# Cubic family: uniform rational-time obstruction

MODE / RESULT: REPAIR/independent reconstruction; exact scoped no-go, awaiting
fresh independent review. No project status is promoted by this packet.

Base commit: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
Consumer/capsule: `POISSON_CANDIDATE_ADMISSION`,
`POISSON/cubic-residue-defects/fiber-infinity`.
Input and output hashes are recorded in `freeze.json` beside this file.

## Claim and scope

Fix complex parameters and polynomials

\[
 A=w-v,\quad B=aw+b,\quad \deg C\le2,\quad\deg E\le3,
 \quad \lambda v C(0)\ne0.
\]

In the function field of
\(B_2=\mathbb C[q,w,r]/(q^2r-w(w-1))\), with \(\{q,w\}=q^2\), put

\[
 F=\lambda rw^2+q^3A^3+q^2A^2B+qAC+E.
\]

There is no rational \(G\in\mathbb C(q,w)=\operatorname{Frac}(B_2)\)
with \(\{F,G\}=1\). In particular, there is no native polynomial mate.
All coefficient specializations within these degree bounds, including
\(v=1\), are retained. The proof actually only needs \(\lambda v\ne0\),
but the displayed claim keeps the assigned family. No conclusion about
arbitrary native profiles, decoded plane functions, or unrestricted JC2 follows.

## 1. Exact field and differential adapter

Write \(H=\lambda w^3(w-1)\), \(X=qA\), and \(J=HA^2\). This is a
birational change: \(q=X/A\), as an identity of rational function fields.
It is not asserted to be a native automorphism. Then

\[
 f(X,w)=X^3+BX^2+CX+E+J/X^2=F.
\]

Let \(t\) be transcendental over \(\mathbb C\), and work over
\(k=\overline{\mathbb C(t)}\). A model of the geometric generic fiber is

\[
 K=X^5+BX^4+CX^3+(E-t)X^2+J=0. \tag{1}
\]

If a rational mate existed, restriction to this fiber would give

\[
 dG=\frac{dw}{q^2F_q}=\frac{A\,dw}{K_X}=:\eta. \tag{2}
\]

Indeed, along \(F=t\),
\(dG=(G_w-G_qF_w/F_q)dw=dw/(q^2F_q)\), with the sign fixed by
\(\{F,G\}=q^2(F_qG_w-F_wG_q)\).
Since \(F_q=A f_X\) and \(f_X=K_X/X^2\) on (1), the second equality
follows. These are function-field identities; their apparent chart
denominators do not authorize deletion of any point of the normalization.

## 2. Geometric irreducibility and the projective infinity point

Use homogeneous coordinates \([X:W:Z]\) and total degree six. On \(Z=0\)
the homogenization is \(\lambda W^6\), so its only infinity point is
\(P=[1:0:0]\). In the chart \(X=1\), write \(u=W/X,z=Z/X\), and write
\(C=c_2w^2+c_1w+c_0\), \(E=e_3w^3+e_2w^2+e_1w+e_0\).
The equation becomes

\[
\begin{split}
L={}&z[1+au+bz+c_2u^2+c_1uz+c_0z^2\\
 &\qquad +e_3u^3+e_2u^2z+e_1uz^2+(e_0-t)z^3]\\
 &+\lambda u^3(u-z)(u-vz)^2=0.
\end{split}
\]

Here \(L_z(0,0)=1\). Thus \(P\) is smooth, \(u\) is a uniformizer, and
\(z=-\lambda u^6+O(u^7)\).

This also proves geometric irreducibility, without an assumption about
general coefficients. If the homogeneous polynomial factored into two
positive-degree factors over \(k\), their restrictions to \(Z=0\) would
both be nonzero scalar multiples of positive powers of \(W\): their
product is \(\lambda W^6\), and neither restriction can be zero.
Both factors would vanish at \(P\), forcing the gradient of their product
to vanish there, a contradiction. Repeated factors are excluded by the
same argument. Consequently its normalization \(D\) is a smooth connected
projective curve with the required function field.

The affine coordinates at \(P\) are \(X=1/z,w=u/z\). Therefore

\[
\operatorname{ord}_P(X,w,dw)=(-6,-5,-6).
\]

In \(K_X=5X^4+4BX^3+3CX^2+2(E-t)X\), the first term has order
\(-24\), and all other terms have orders at least \(-23,-22,-21\),
respectively. Hence

\[
\operatorname{ord}_P(K_X,A,\eta,w\eta)=(-24,-5,13,8). \tag{3}
\]

This calculation includes every degree drop in \(B,C,E\).

## 3. All finite points of the normalization

There are no singular points with \(X\ne0\) on the geometric generic
fiber. For an elementary justification, consider the regular function
\(f\) on \(\mathbb G_m\times\mathbb A^1\). Its critical locus has
finitely many irreducible components. On the function field of each such
component the differential of the restriction of \(f\) is zero, since
both partial derivatives vanish. In characteristic zero this forces that
restriction to be constant: a nonconstant element can be extended to a
separating transcendence basis and has nonzero differential. The constants
are in \(\mathbb C\), which is algebraically closed. Thus the critical
values form a finite subset of \(\mathbb C\), and none equals the
transcendental \(t\). This argument also survives base change to \(k\).

At any smooth finite point, \(dw/K_X\) is regular: where \(K_X\ne0\)
use that expression, and where \(K_w\ne0\) use
\(dw/K_X=-dX/K_w\). Thus only the points with \(X=0\) require analysis.
They lie above the roots of \(J\).

At a root \(\alpha\) of multiplicity \(m\), put \(y=w-\alpha\). The
local equation is

\[
 X^2U(X,y)+y^mV(y)=0,\quad
 U(0,0)=E(\alpha)-t\ne0,\quad V(0)\ne0.
\]

Taking formal square and \(m\)-th roots of the units gives invertible
formal coordinates transforming it to \(\xi^2+\upsilon^m=0\).
In particular, \(m=1\) gives one smooth branch, \(m=2\) two smooth
transverse branches, and \(m=3\) one cusp branch. Also
\(K_X=X(2U+XU_X)\), with the factor in parentheses a unit, so its
order on every branch is exactly the order of \(X\).

The complete local orders are:

| Point and condition | Branches | ord X | ord(w−alpha) | ord dw | ord K_X | ord A | ord eta | ord(w eta) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| (0,0), all v nonzero | 1 | 3 | 2 | 1 | 3 | 0 | −2 | 0 |
| (0,1), v not 1 | 1 | 1 | 2 | 1 | 1 | 0 | 0 | 0 |
| (0,v), v not 1, each branch | 2 | 1 | 1 | 0 | 1 | 1 | 0 | 0 |
| (0,1), v=1 | 1 | 3 | 2 | 1 | 3 | 2 | 0 | 0 |

Nonzero leading coefficients follow from the units and characteristic zero,
so the displayed orders are exact, not merely lower bounds.

## 4. Retaining infinity for the original native surface

The unique projective infinity point of (1) is not the entire boundary of
the native affine surface. In particular, the change \(X=qA\) puts three
original \(q=\infty\) points at finite transformed coordinates.
At \(w=v\), the points with \(X\ne0\) are the roots of

\[
 p_v(X)=X^3+B(v)X^2+C(v)X+E(v)-t.
\]

There are exactly three distinct nonzero roots over \(k\). Nonzero follows
from \(E(v)-t\ne0\). A multiple root would be a root of
\(p_v'=3X^2+2B(v)X+C(v)\), hence algebraic over \(\mathbb C\), and
would make \(t\) constant, impossible. At each of these points
\(K_X=X^2p_v'(X)\ne0\), so \(w-v\) is a uniformizer. Consequently
\(q=X/(w-v)\) has a simple pole while both \(\eta\) and \(w\eta\)
have a simple zero.

At the cusp over \((0,0)\), \(q=X/A\) has order three and
\(r=w(w-1)/q^2\) has order minus four. This is a native infinity
point despite finite \((X,w)\), and retains the ramification index three.
At the projective point \(P\), the orders of \((q,w,r)\) are
\((-1,-5,-8)\). At \((0,1)\), in both parameter cases, \(q\) has
order one and \(r\) order zero. For \(v\ne1\), both branches over
\((0,v)\) have finite nonzero \(q\) and finite \(r\).

These are exhaustive: at other finite points \(w\) is finite, poles of
\(q=X/A\) require \(A=0\), and poles of \(r\) require a zero of
\(q\). Thus all five native infinity points have been retained: \(P\),
the cusp over zero, and the three points defined by \(p_v\).

## 5. Nonexactness, beyond a residue test

Sections 2–4 prove that \(\eta\) has exactly one pole on \(D\), a
double pole at the cusp over zero. They also prove that
\(\nu=w\eta\) is holomorphic everywhere. It is nonzero: \(w\) is
nonconstant, hence \(dw\ne0\) in characteristic zero, and its other
rational factors are nonzero. In particular \(D\) is not rational.

Suppose \(\eta=dG\) for a rational function on \(D\). In characteristic
zero a pole of order \(n\ge1\) of \(G\) gives a pole of exact order
\(n+1\) of \(dG\), and a regular \(G\) has regular differential.
Therefore \(G\) has exactly one pole, and it is simple. The associated
map \(G:D\to\mathbb P^1_k\) has degree equal to its polar divisor,
namely one. It follows that \(D\cong\mathbb P^1_k\), contradicting
the nonzero holomorphic differential \(\nu\). Explicitly, a differential
\(R(s)ds\) on \(\mathbb P^1\) regular at every finite point requires
\(R\) to be polynomial; every nonzero polynomial times \(ds\) has a
pole of order at least two at infinity.

This proves nonexistence of a rational primitive of \(\eta\), and (2)
proves the claimed rational no-mate. No residue computation, genus formula,
mate-degree bound, finite jet cutoff, or external classification theorem is
needed.

## Evidence and handoff

`identity_oracle.py` independently checks the source transformation and its
chain-rule adapter from the literal Laurent expression, homogenization,
the infinity gradient, and nonvanishing of the cubic discriminant. It
includes a positive rational-mate control \(F=q,G=w/q^2\), and a mutation
of the transformed negative term that must fail the source identity.
These finite symbolic checks supplement, and do not replace, the proof.
`oracle-results.json` records their exact outcomes.

FIRST GAP: none identified in this independent reconstruction. Fresh
independent review and controller promotion remain separate obligations.
SURVIVING CONDITIONAL SUFFIX: not needed; the whole stated argument closes.
NON-CLAIMS: no critical-point existence theorem, plane-decoder extension,
unrestricted native exclusion, or JC2 conclusion.
NEXT DISTINCT ACTION: fresh reviewer audits the geometric irreducibility,
generic-smoothness, all five native boundary points, and the single-simple-
pole implication against this frozen packet; do not enlarge mate supports.
