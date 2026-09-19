# Astra author note: normal jet depth versus source degree

19 September 2026. **AUTHOR-DERIVATION; not reviewed or promoted.** This note
freezes the `astra_cleanroom` candidate against the current integration head
`main@632ba020`. The Astra response itself was authored against an earlier
head; all identities and scopes below require fresh Luna checking.

## Target and proposed object

For a nonconstant (Pinmathbb C[x,y]), a value (pinmathbb C), and
(kge1), define

\[
d_k(P,p)=
\min\{\deg T:
J(P,T)-1\in(P-p)^k\mathbb C[x,y]\},
\]

with (d_k=infty) if the set is empty. The degree is total polynomial
degree. The proposed source-global criterion is

\[
\sup_k d_k(P,p)<\infty
\quad\Longleftrightarrow\quad
P\text{ has a polynomial }T\text{ with }J(P,T)=1.
\tag{1}
\]

The forward direction is intended to use stabilization of the descending
nonempty affine solution sets inside one finite-dimensional degree space and
(\bigcap_k(P-p)^k\mathbb C[x,y]=0). The reverse direction is immediate.
This criterion is not itself a JC2 proof: it needs a new implication from a
same-source retained/missing endpoint to unbounded (d_k).

## Explicit source-polynomial control

Set

\[
P=x^2y^2-y,\qquad a=x^2y,\qquad g=a(a-1)=x^2P,
\]

and define

\[
Lf=(1-2a)f+2a(1-a)f'.
\]

The candidate calculation is

\[
d_k(P,0)=6k-2.
\tag{2}
\]

For (f\in\mathbb C[a]), direct differentiation gives

\[
J(P,xf(a))=Lf.
\tag{3}
\]

Define (\Lambda(a^n)=\binom{2n}{n}/4^n). Since

\[
L(a^n)=(2n+1)a^n-(2n+2)a^{n+1},
\]

one has (\Lambda(Lf)=0) and (\Lambda(1)=1). Therefore (Lf=1) has no
polynomial solution. For every (k), put

\[
C_k=(-1)^{k+1}\frac{16^k}{\binom{2k}{k}}.
\]

The candidate asserts a unique (f_k) of degree (2k-1) satisfying

\[
Lf_k=1+C_kg^k.
\tag{4}
\]

Then (Q_k=xf_k(a)) satisfies

\[
J(P,Q_k)=1+C_kx^{2k}P^k,
\tag{5}
\]

and the degree (6k-2) is sharp among polynomial (T) with

\[
J(P,T)-1\in P^k\mathbb C[x,y].
\tag{6}
\]

The (Q_k) can be chosen coherent modulo (P^k), so this is an all-order
polynomial shadow with no polynomial Keller mate, not a counterexample.

The associated primitive formulas proposed by Astra are, with
\[
T_k=2xy\big((a-1)f_k(a)+1\big),\qquad
\eta=2y\,dx+x\,dy,
\]

\[
Q_k,dP+x,dy=dT_k+C_kg^k\eta,
\tag{7}
\]
\[
P,dQ_k+y,dx=d(PQ_k+xy-T_k)-C_kg^k\eta.
\tag{8}
\]

These identities are controls for finite-order primitive compatibility only.

## Intended JC2 bridge

The proposed new implication is

\[
q\in E\cap\overline R^{,Y}\setminus X
\quad\Longrightarrow\quad
\sup_k d_k(P,P(q))=\infty
\tag{9}
\]

for a suitable genuine target coordinate (P), where (q) is the reviewed
retained/missing endpoint. No proof of (9) is supplied. In particular, the
local endpoint equations, complete (P)- and (Q)-fiber divisor laws, or
finite-cycle transport have not been connected to the degree filtration in
(1).

## Controls and nonclaims

The control (P=x^2y^2-y) is not a Keller pair; its role is to show that
all finite normal orders and both primitive identities can be matched while
source polynomial degree grows. Cyclic node germs, separate-cyclic products,
cusps, localized Jacobian-one maps, and automorphisms must be tested without
silently identifying their source rings with (mathbb C[x,y]). No local
residue, trace regularity, retained-sheet count, or target-only cycle is a
replacement for (9).

This note claims no unrestricted JC2 proof, no polynomial Keller
counterexample, no source-to-chart adapter, and no universal bound on (d_k).
The exact first unsupported implication is (9).

## Review request

Fresh Luna review must check (1)--(8), especially the projection from an
arbitrary (T) to the (xf(a)) weight component in the sharp lower bound,
the binomial moment identity, coherence modulo (P^k), and whether (9) has
any derivation from the same-source endpoint record. A falsifier is an exact
lower-degree (T) satisfying (6), or an actual endpoint record with bounded
(d_k). Do not edit PLAN or the proof graph from this author note alone.
