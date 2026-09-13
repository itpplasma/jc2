# GGV corner tables beyond Table 2 for the (1,4), (1,5) and (3,5) charts

14 September 2026. **QUOTED-CHECKED statements plus PROVED-HERE
classification at the stated scope, controller-reviewed (Astra one-shot
with the primary source, lane L-J; 14 exact face-certificate families,
independent lattice enumeration over eleven bounded domains, all 19
quotation blocks verified verbatim; independent Opus review PASS with a
164-check oracle validated against GGV's Tables 1 and 2, two write-up
repairs applied in the addenda at the end, recorded in
`chris-wave-independent-reviews-20260913.md`).** Technical package T2 of the plan, first delivery.
Necessary survivors (corner and auxiliary-face classification, not
constructions of Keller pairs; Remark 7.14's unproved lists not used as an
oracle):

- **(1,4):** first surviving d=5, A_0=(5,20), direction (5,-1); face
  R=x p(xy^5) with deg p=4 and multiplicity patterns (4), (3,1), (2,2),
  (2,1,1), with exact root-ratio equations; chart leading form
  H=r prod (r-lambda_i w)^(e_i), degree 5.
- **(1,5):** d=4,5 excluded; at d=6 both A_0=(6,30) (direction (6,-1),
  six multiplicity patterns, H of degree 6) and A_0=(6,15) (direction
  (3,-1), multiplicities (5) or (4,1), vertical successor to (6,30),
  ordinary leading form H=c r^6 w^15 of degree 21, primitive face at
  weight (-2,1) with the contribution of B(y) tracked) survive.
- **(3,5):** d=3,4,5 excluded; at d=6, A_0=(18,30), direction (2,-1),
  R=x^3(xy^2-lambda)^15, gamma=15, via the Laurent change
  (x,y)=(X^2 Y, X^(-1)); on the cubic cover the leading form
  U^3(U-lambda V)^15 does not descend to C[U^3,V^3]. (The parallel wall
  test at d=4 finds the corner (12,20) with direction (2,-1); it is not
  excluded there because the wall test evaluates GGV's corner conditions
  only in the literal coordinates, whereas the weight-(2,-1) map of the
  proof of Proposition 6.9 excludes d=4 and d=5 and leaves d=6; settled by
  the review, see the addenda.)

First unresolved implication: polynomial descent of the complete
transformed pair; face data alone do not supply it (exact control). The
leading-form tables are therefore conditional inputs of the finite row
systems; the nonzero determinant row is w^2 for beta=4 and w^3 for beta=5.

Frozen lane files: candidate SHA256 `eb11f827041921d3d072f09ff20f1fa70bfd69ba28409f9d8b4b468eee2db906`, checker SHA256 `0a12271edbb0cef1ef560cc20a1fda95c2c02f3b9a0d9085c3729c242002c32e` (copied
verbatim as `check_ggv_corner_tables.py`). JC2 remains OPEN. The lane
text follows unchanged.

---

# General GGV corner data for literal charts — working candidate

Started 2026-09-13, 21:19 UTC. Bounded lane; repository read only.

## Frozen working packet

TERMINAL CLAIM: extract the cited general GGV v3 results faithfully, then classify all starting-corner candidates allowed by those necessary results at the smallest requested literal-chart parameters with starting-corner sum exceeding 20. Give face support, permitted root multiplicities, and the correct chart weights. No JC2 conclusion or existence of a Keller pair is claimed.

ESTABLISHED: source is the supplied local GGV v3 TeX/text and the project chart and normalization records; exact statements and hypotheses will be transcribed below.

FIRST GAP: whether GGV necessary starting-corner constraints and the literal top rectangle determine a finite set of faces, and whether a face transports to an ordinary homogeneous chart leading form.

FALSIFIER: a claimed exclusion also excludes a published GGV corner or a legal zero/repeated-root stratum; a claimed ordinary chart weight disagrees with the exact monomial substitution.

FORBIDDEN INFERENCES: Table 2 is not exhaustive beyond its stated bound; Remark 7.14 lists are unproved; necessary corner conditions do not construct a Keller pair; source normalization must not be silently transferred to a literal pair; no generic-root or saturation deletion of zero strata.

CHECK: verbatim source extraction; finite exact enumeration with explicit bounds and independent lattice/support identities; symbolic chart substitution. Predictions will precede the calculations.

Evidence classes: QUOTED/CHECKED for GGV; PROVED HERE for justified consequences; OPEN for the first missing bridge.

## Predictions recorded before arithmetic enumeration

P1. At (alpha,beta,d)=(1,4,5), the necessary corner constraints force A0=(5,20), direction (5,-1), A0prime=(1,0), and R=x p(xy^5), deg p=4, p(0) nonzero. The selected maximal root multiplicity should be at least two; the face is ordinary homogeneous after transport to the quartic adapted chart.

P2. For (1,5), d=4 and d=5 should have no permitted corner; d=6 should first permit A0=(6,30), direction (6,-1), and R=x p(xy^6), deg p=5. This is a prediction about necessary corner data, not existence of a Keller pair.

P3. For (3,5), d=3 should be excluded. The first arithmetic pass will test d=4,5,6 as well. I predict that passing to the explicit Laurent transformation P(X^2Y,X^(-1)) will exclude d=4 and d=5 using the proved small-corner theorem, and will sharpen the surviving d=6 faces. The first unsupported bridge, if any, will be retained explicitly.

P4. A face with primitive normal (rho,-h) is carried by the monomial part of the (1,beta) chart to weight (rho-beta*h,h) on (r,w). It agrees with ordinary chart degree exactly when rho=(beta+1)h. For (3,5), a face generally needs a cyclic cover or fractional weights; a linear-factor expression in r,w alone must not be assumed.

## QUOTED/CHECKED: verbatim supplied GGV v3 source

Source: J. A. Guccione, J. J. Guccione and C. Valqui, *On the shape of possible counterexamples to the Jacobian Conjecture*, arXiv:1401.1784v3 (2016), supplied ggv-v3.tex. Blocks preserve the source TeX verbatim apart from newline normalization. Labels are retained; section numbers are supplied in the headings. The quotations come from the user-provided document, including its typographical errors. L=K[x,y], L^(l)=K[x^(1/l),x^(-1/l),y]; K=C here.

### Proposition 6.1 — all nine items

```tex
\begin{proposition}\label{primitivo} Let $(P,Q)$ be a standard $(m,n)$-pair. There exists exactly
one regular corner $((a,b),(\rho,\sigma))$ of $(P,Q)$ of type~II.b).
Moreover,
\begin{enumerate}

\smallskip

\item $\sigma<0$,

\smallskip

\item $v_{\rho,\sigma}(P)>0$ and $v_{\rho,\sigma}(Q)>0$,

\smallskip

\item $\frac{v_{\rho,\sigma}(P)}{v_{\rho,\sigma}(Q)}= \frac mn$,

\smallskip

\item $[\ell_{\rho,\sigma}(P),\ell_{\rho,\sigma}(Q)]=0$,

\smallskip

\item $(\rho,\sigma)\in \Dir(P)\cap\Dir(Q)$,

\smallskip

\item There exists $\mu\in \mathds{Q}$ greater than $0$ such that
$$
\en_{\rho,\sigma}(F) = \frac{\mu}{m}\en_{\rho,\sigma}(P),
$$
where $F\in L^{(1)}$ is the $(\rho,\sigma)$-homogeneous element obtained
in Theorem~\ref{central},

\smallskip

\item $v_{1,-1} \bigl(\en_{\rho,\sigma}(P) \bigr)<0$ and
    $v_{1,-1} \bigl(\en_{\rho,\sigma}(Q)\bigr)<0$,

\smallskip

\item $\frac{v_{\rho',\sigma'}(P)}{v_{\rho',\sigma'}(Q)}=\frac mn$ for all
    $(\rho,\sigma)<(\rho',\sigma')<(1,0)$,

\smallskip

\item $v_{1,1}(\en_{\rho,\sigma}(P))\le v_{1,1}(\en_{1,0}(P))$,

\end{enumerate}

\end{proposition}
```

### Definition 6.2 — starting triple and primitive corner

```tex
\begin{definition}\label{starting triple}
The  {\it starting triple} of a  standard $(m,n)$-pair $(P,Q)$ is
$(A_0,A_0',(\rho,\sigma))$, where $(A_0,(\rho,\sigma))$
is the unique regular corner of $(P,Q)$ with $(\rho,\sigma)\notin A(P)$,
and $A_0'=\frac 1m \st_{\rho,\sigma}(P)$.  The point $A_0$ is called the
{\it primitive corner} of $(P,Q)$.
\end{definition}
```

### Proposition 6.4 — hypotheses and notation

```tex
Let $(P,Q)$ be a standard $(m,n)$-pair and $(A_0,A_0',(\rho,\sigma))$ its
starting triple. Let $\lambda$ and $m_\lambda$ be as in
Proposition~\ref{case IIb}, let $\varphi\in\Aut(L^{(\rho)})$
and $A^{(1)}$ be as in Proposition~\ref{encima de la diagonal} and let $F$
be as in Proposition~\ref{case II}.
Note that $F\in L$. In fact, for $(i,j)\in \Supp(F)$, we have
$$
\rho i+\sigma j = v_{\rho,\sigma}(i,j) = v_{\rho,\sigma}(F) = \rho+\sigma > 0,
$$
which implies that $i\ge 0$, since $\rho>0$, $\sigma <0$ and $j\ge 0$. Write
$$
(f_1,f_2):=\en_{\rho,\sigma}(F),\quad (u,v):=A_0,\quad (r',s'):=A_0' \quad\text{and}\quad
\gamma:=\frac{m_\lambda}{m}.
$$
```

### Proposition 6.4 — all nine items

```tex
\begin{proposition}\label{final} It is true that $A_0,A_0'\in\mathds{N}_0\times \mathds{N}_0$ and
$v_{\rho,\sigma}(A_0) = v_{\rho,\sigma}(A_0')$. Moreover,

\begin{enumerate}

\smallskip

\item $s'<r'<u<v$,

\smallskip

\item $2\le f_1<u$,

\smallskip

\item $\gcd(u,v)>1$,

\smallskip

\item $\en_{\rho,\sigma}(F) = \mu A_0$ for some $0<\mu<1$,

\smallskip

\item $uf_2 = vf_1$ and $\rho\le u$,

\smallskip

\item $(\rho,\sigma)=\dir(f_1-1,f_2-1)=\left(\frac{f_2-1}{d},\frac{1-f_1}{d}\right)$, where
    $d:=\gcd(f_1-1,f_2-1)$,

\smallskip

\item $A^{(1)}=A_0'+(\gamma-s')\left(-\frac{\sigma}{\rho},1 \right)$,

\smallskip

\item If $A^{(1)}=(a'/\rho,b')$, then $\rho-a'/b'>1$ or $\gcd(a',b')>1$,

\smallskip

\item $\gamma\le (v-s')/\rho$. Moreover, if $d=\gcd(f_1-1,f_2-1)=1$, then $\gamma=(v-s')/\rho$.

\smallskip

\end{enumerate}
\end{proposition}
```

### Proposition 6.4, proof — common homogeneous polynomial R and its endpoints

```tex
\begin{proof} By statements~(2), (3) and~(4) of Proposition~\ref{primitivo} and statement~(2b) of
Proposition~\ref{P y Q alineados}, there exist $\lambda_P,\lambda_Q\in K^{\times}$ and a
$(\rho,\sigma)$-homogeneous element $R\in L^{(1)}$ such that
\begin{equation}\label{R existe}
\ell_{\rho,\sigma}(P) = \lambda_P R^m\quad\text{and}\quad\ell_{\rho,\sigma}(Q) = \lambda_P R^n.
\end{equation}
This implies that
$$
A_0 =\en_{\rho,\sigma}(R)\qquad\text{and}\qquad A'_0 =\st_{\rho,\sigma}(R).
$$
Hence, $v_{\rho,\sigma}(A_0) = v_{\rho,\sigma}(A_0')$. Moreover, the same
argument given above for $F$ shows that $R\in L$, and so $A_0,A'_0\in
\mathds{N}_0\times \mathds{N}_0$
```

The second scalar in the source equation labelled `R existe` is printed `lambda_P`; it should read `lambda_Q`, as the preceding sentence, Proposition 2.1(2b), and Corollary 7.13 confirm. We retain the source above and use independent nonzero scalars in deductions. The d in Proposition 6.4(6),(9) is a lattice gcd, **not** the literal degree gcd d; below it is delta_F.

### Proposition 6.5

```tex
\begin{proposition}\label{primera cota para primitivos} If $A_0$ is as before Proposition~\ref{final}, then
$v_{1,1}(A_0)\ge 16$.
\end{proposition}
```

### Proposition 6.7

```tex
\begin{proposition}\label{u(u-1)} Let $(P,Q)$ be a standard $(m,n)$-pair and let $A_0=(u,v)$ be as before
Proposi\-tion~\ref{final}. Then $v\le u(u-1)$ and $u\ge 4$.
\end{proposition}
```

### Theorem 7.6 — regular corners and all eight successor restrictions

```tex
\begin{theorem}\label{divisibilidad}
Let $(A_0,(\rho_0,\sigma_0)),(A_1,(\rho_1,\sigma_1)),\dots,(A_k,(\rho_k,\sigma_k))$ be the regular corners
of an $(m,n)$-pair $(P,Q)$ in $L^{(l)}$, where $(\rho_i,\sigma_i)<(\rho_{i+1},\sigma_{i+1})$ for all $i<k$.
The following facts hold:
\begin{enumerate}

\smallskip

\item $A(P)=\{(\rho_1,\sigma_1),\dots,(\rho_k,\sigma_k)\}$.  In particular, if $(P,Q)$ is a standard $(m,n)$-pair, then
$(A_0,A'_0,(\rho_0,\sigma_0))$ is the starting triple of $(P,Q)$, where $A'_0:=\frac{1}{m}
\st_{\rho_0,\sigma_0}(P)$.

\smallskip

\item For all $j\ge 1$ there exists $d_j\in\mathds{N}$ maximum such that
 $\ell_{\rho_j,\sigma_j}(P)=R_j^{md_j}$ for some $(\rho_j,\sigma_j)$-
ho\-mo\-geneous $R_j\in L^{(l)}$. If $A_0$ is of type~II, then this holds also for $j=0$.

\smallskip

\item
For all $j>0$ the element $F_j$ constructed via Theorem~\ref{central} satisfies
$$
\en_{\rho_j,\sigma_j}(F_j)=\frac{p_j}{q_j}\frac 1m \en_{\rho_j,\sigma_j}(P),
$$
where $p_j$ and $q_j$ are coprime. If $A_0$ is of type~II, then this holds also for $j=0$.

\smallskip

    \item $q_i\nmid d_i$ for all $i>0$.

\smallskip

    \item $q_j \mid d_i$ for all $i>j>0$.

\smallskip

    \item $q_i\nmid q_j$ for all $i>j>0$.
\end{enumerate}
\smallskip

\noindent Set $D_j:=\gcd(a_j,b_j,a_{j-1},b_{j-1})$, where $A_j=(a_j/l,b_j)$ and
    $A_{j-1}=(a_{j-1}/l,b_{j-1})$. Then
\smallskip
\begin{enumerate}[resume]
    \item $d_j\mid D_j$ and $\Omega(D_j)\ge \Omega(d_j)\ge j-1$ for all $j>0$,
    where for $n\in\mathds{N}$ we let $\Omega(n)$ denote the number of prime factors of $n$,
     counted with multiplicity.

\smallskip

    \item If $A_0$ is of type~II, then $q_0\nmid d_0$ and for all $i>0$, we have
    $$
   q_0\mid d_i,\quad q_i\nmid q_0,\quad \text{and}\quad \Omega(d_i)\ge i.
    $$
  \end{enumerate}
\end{theorem}
```

### Proposition 7.8 — all four items

```tex
\begin{proposition}\label{factores}
With the notations of Theorem~\ref{divisibilidad}, we have:
\begin{enumerate}

\smallskip

  \item If $\Omega(d_{j_0})= j_0-1$ for some $j_0>0$, then $l-\frac{a_{j_0}}{b_{j_0}}>1$.

\smallskip

  \item Assume that $(A_0,(\rho_0,\sigma_0))$ is of type~II.b) and that
$\ell_{\rho_0,\sigma_0} (P)$ is at
most an $m$th power in $L^{(l')}$, where $l'\!:=\!\lcm(\rho_0,l)$. Write
$A^{(1)}\!=\!(a/l',b)$, where $A^{(1)}$ is constructed via
Pro\-positions~\ref{case IIb} and~\ref{encima de la diagonal}. Then
$$
l'-\frac ab>1.
$$

\smallskip

  \item Let $(P,Q)$ be a standard $(m,n)$-pair. Assume that $A_0=(1,0)+r(1,\rho_0)$ for
   some $r\ge 1$, $\sigma_0=-1$ and $A_0'=(1,0)$.
    If $\gcd(r,\rho_0)=1$ or $\rho_0$ is a prime number, then
  $\ell_{\rho_0,\sigma_0} (P)$ is at most an $m$th power in $L^{(\rho_0)}$. Moreover,
  in both cases $\gamma(\rho_0-2)>\rho_0$, where $\gamma=\frac{m_\lambda}{m}$
      is as before Proposition~\ref{final}.

\smallskip

  \item If $(P,Q)$ is a standard $(m,n)$-pair, then $\gcd(a_0,b_0)\ne 2$ and
$q_0\ne 2$.
\end{enumerate}
\end{proposition}
```

### Corollary 7.9

```tex
\begin{corollary} Let $(P,Q)$ be a standard $(m,n)$-pair in $L$. Write $(a,b):=\frac 1m \en_{1,0}(P)$.
Then $(a,b)\in\mathds{N}\times \mathds{N}$ and $\gcd(a,b)>2$. Furthermore $B\ne p$ and $B\ne 2p$ for any
prime $p$, where $B$ is as at the beginning of Section~\ref{section4}.
\end{corollary}
```

### Corollary 7.10

```tex
\begin{corollary}\label{no hay lados verticales} Let $(P,Q)$ be a standard $(m,n)$-pair and let
$(\rho,\sigma)$, $A_0$ and $F$ be as in the discussion above Proposition~\ref{final}. By
Proposition~\ref{final}(4) there exist $p,q\in \mathds{N}$ coprime, such that
$\en_{\rho,\sigma}(F)=\frac pq A_0$. Assume that
$A_0=\frac 1m \st_{1,0}(P)$.
If $A_0=(q,b)$, then $\st_{1,0}(P)=\en_{1,0}(P)$.
\end{corollary}
```

### Theorem 7.11 — proved small-corner input, not extrapolated Table 2

```tex
\begin{theorem}\label{cota para primitivos} Let $(P,Q)$ be a standard $(m,n)$-pair and let $(\rho,\sigma)$,
$A_0$, $F$ and $\gamma$ be as before Proposition~\ref{final}. We have either $v_{1,1}(A_0)>20$, or
$A_0=(4,12)$, $(\rho,\sigma)=(4,-1)$, $\gamma=3$ and $\en_{\rho,\sigma}(F)=(3,9)$.
\end{theorem}
```

### Remark 7.14 — explicitly unproved lists, not an exclusion oracle

```tex
\begin{remark} As long as we are not able to discard the possibility $B\!=\!16$, there can be expected no
real progress in proving or disproving the JC just by describing the admissible $A_0$'s. However we submit
without proof a complete list of small values. Let
$$
B_0:=\frac 1m \st_{1,0}(P)\qquad\text{and}\qquad B_1:=\frac 1m \en_{1,0}(P).
$$
If $B\le 50$, then necessarily

\begin{enumerate}
\item[a)] $A_0$ belongs to the following set:
\begin{align*}
\qquad\mathcal{X}:=\{&(4,12),(5,20),(6,15),(6,30),(7,21),(7,35),(7,42),(8,24),(8,28),(9,21),\\
&(9,24),(9,36),(10,25),(10,30),(10,40),(11,33),(12,28),(12,30), (12,33),\\
&(12,36),(14,35),(15,35),(18,30)\}.
\end{align*}

\item[b)] $B_0\in \mathcal{X}$ or $B_0=(8,40)$ and $A_0=(4,12)$.

\item[c)] $B_1\in\mathcal{X}$ or $B_1\in\{(8,32),(8,40),(6,18),(6,24),(6,36), (6,42),(9,27)\}$.
    Furthermore,

\begin{itemize}

\item[-] if $B_1=(8,32)$, then $B_0=(8,28)$,

\item[-] if $B_1=(8,40)$ then $B_0=B_1$ or $B_0=(8,28)$,

\item[-] if $B_1=(6,18+6k)$, then $B_0=(6,15)$,

\item[-] if $B_1=(9,27)$, then $B_0=(9,21)$ or $B_0=(9,24)$.

\end{itemize}
\end{enumerate}
The cases listed in a) and b) coincide with the list for $B_0$ given in~\cite{H}*{Theorem~2.24(1)}, where
$B_0=(E_1,D_1)$ is written as $(D_1,E_1)$ and $B_1=(E,D)$ is written as
$(D,E)$. However, our list in c), in addition to the cases considered in~\cite{H}, contains the pairs
$\{(6,18),(6,24),(6,36),(6,42),(9,27)\}$. His result follows from a computer search and some
computations on a parameter $\alpha$, which should be the same as our $q$. Our list was found using the same
techniques as
in Theorem~\ref{cota para primitivos} and Corollary~\ref{cota para B}.
\end{remark}
```

## First arithmetic outcome and correction of P2

P1 passes the arithmetic sieve. P2 is **REFUTED in its uniqueness clause**: at beta=5,d=6 there are two surviving primitive corners, (6,30) and (6,15). The latter has direction (3,-1), end(F)=(4,10), A0prime=(1,0), and an unavoidable vertical successor ending at (6,30). It must not be replaced by the top corner. Both d=4 and d=5 are excluded. P3 excludes d=3 and d=5 directly; d=4 initially leaves three arithmetic multiplicity partitions and needs the explicit Laurent transform. P4's weight identity is confirmed algebraically below.

The initial exact sieve used all endpoint pairs and all integer partitions: beta=4,d=5 gives partitions (4),(3,1),(2,2),(2,1,1); beta=5,d=6 gives (5),(4,1) at (6,15), and (5),(4,1),(3,2),(3,1,1),(2,2,1),(2,1,1,1) at (6,30). For (3,5),d=6 the initial seven partitions are only a preliminary sieve, not the final classification. No coefficient saturation or genericity assumption was used.

## PROVED HERE: the corner sieve and why it is exhaustive at its scope

Write B1=(U,V)=(alpha*d,beta*d), A0=(u,v), A0prime=(r0,s0), and end(F)=(f1,f2). In standard coordinates, A0 is a support point divided by m. The rectangle and Proposition 6.1(9) give u<=U, v<=V and u+v<=U+V. Propositions 6.4, 6.5, 6.7 and 7.8(4) give

    4<=u<v<=u(u-1), u+v>=16, gcd(u,v)>2,
    (f1,f2)=mu*(u,v), 2<=f1<u, 0<mu<1,
    delta_F=gcd(f1-1,f2-1), (rho,-h)=((f2-1)/delta_F,(1-f1)/delta_F),
    1<=h<rho<=u, q0=denominator(mu)>2.

Every possible other endpoint has the form

    (r0,s0)=(u,v)-L*(h,rho), L>=1 integral, 0<=s0<r0<u.

Conversely these exhaust all nonnegative lattice points on the face crossing the diagonal; none is silently removed. Since B1 lies in the Newton polygon, its supporting inequality is

    rho*U-h*V <= rho*u-h*v.

The common face is precisely

    R=x^r0*y^s0*p(T), T=x^h*y^rho,
    p(T)=product_i (T-lambda_i)^e_i, sum_i e_i=L,

up to a nonzero scalar; every lambda_i is nonzero, and distinct lambdas are grouped with their positive integer multiplicities. Its support is **contained in** {(r0+h*k,s0+rho*k):0<=k<=L}, with both endpoints present. Internal coefficients may vanish, and their vanishing is retained by the factored parametrization.

### Successor divisibility lemma

If A0 differs from B1, B1 is the point of the last regular corner (the fact used in the proof of Corollary 7.9). Theorem 7.6 gives q0|d_k|gcd(U,V). It also gives q_k|gcd(U,V) because end(F_k)=(p_k/q_k)B1 lies in Z^2, and q_k does not divide q0. Therefore if gcd(U,V) is a prime, or is 4, A0 must equal B1: the only possible q0>2 is the entire gcd, and then every q_k divides q0. This lemma does not assume GGV gcd-minimality.

More generally the sieve retains an off-top A0 only if q0 divides gcd(U,V) and some divisor q_k>1 of that gcd does not divide q0. These are necessary conditions; they are not a substitute for constructing a whole successor chain.

For u+v<=20 we use the actual universal statement of Theorem 7.11: only (4,12), direction (4,-1), end(F)=(3,9), gamma=3 survives. We do not use the unproved lists in Remark 7.14 to remove any tuple.

### Multiplicity conditions, with the covers distinguished

Choose a root of largest multiplicity gamma. It satisfies Proposition 5.16's lower bound gamma>=1/mu; hence it is a permitted choice of the root in Proposition 6.4. Set

    a1=rho*r0+h*(gamma-s0), A^(1)=(a1/rho,gamma).

Proposition 6.4(8) requires rho-a1/gamma>1 or gcd(a1,gamma)>1. If delta_F=1 then gamma=L. The largest power dividing R in L is gcd(r0,s0,e_1,...,e_t); the largest power on the source-root cover L^(rho) is gcd(rho*r0,s0,e_1,...,e_t). These are different integers. If the latter is 1, Proposition 7.8(2) requires the strict inequality rho-a1/gamma>1. Theorem 7.6(8) also requires q0 not to divide the former. Finally Proposition 7.8(3) applies with its stated hypotheses only.

The checker enumerates these finite integer ranges without saturation. Its output is a certificate for this bounded arithmetic sieve, not for the full Keller equations.

## Second predictions, before the face certificates

P5. Every multiplicity partition listed for the quartic and quintic primitive faces admits the necessary polynomial identity [F,R]=R, but only at constrained root configurations. I predict four quartic families, six quintic top-corner families, and two quintic lower-corner families. The identity does not construct the auxiliary G0 in GGV Theorem 2.6 or a Keller companion.

P6. At (3,5),d=4, the map (x,y)=(X^2Y,X^(-1)) followed by the explicitly allowed translation of Y forces a monomial right coefficient by Theorem 7.11 and Corollary 7.10. This contradicts the two distinct roots already forced in that coefficient. At d=6 the same map should leave only R=x^3(xy^2-lambda)^15, gamma=15. Its cubic-cover leading form should be U^3(U-lambda*V)^15, which does not descend to a polynomial in r=U^3,w=V^3.

## PROVED HERE: final bounded corner classification

“Survives” throughout means not excluded by the quoted necessary GGV results and the polynomial F face identity. It does **not** assert realization by a Keller pair.

| Literal slope | d tested | Starting corners remaining | Direction | A0prime | end(F) | delta_F | q0 |
|---|---:|---|---|---|---|---:|---:|
| (1,4) | 5 | (5,20) | (5,-1) | (1,0) | (4,16) | 3 | 5 |
| (1,5) | 4,5 | none | — | — | — | — | — |
| (1,5) | 6 | (6,30) | (6,-1) | (1,0) | (5,25) | 4 | 6 |
| (1,5) | 6 | (6,15) | (3,-1) | (1,0) | (4,10) | 3 | 3 |
| (3,5) | 3,4,5 | none | — | — | — | — | — |
| (3,5) | 6 | (18,30) | (2,-1) | (3,0) | (3,5) | 2 | 6 |

Thus the first d with total normalized degree greater than 20 is 5,4,3 respectively; the first **surviving necessary corner data** occur at d=5,6,6 respectively. No assertion is made here for larger d. The original sum bounds are 5d,6d,8d. The lower quintic corner has sum 21 while its top corner has sum 36.

### Small arithmetic proofs supplementing the complete enumeration

For the quartic d=5, the successor lemma gives A0=B1=(5,20). The proportional integral possibilities for end(F) are (2,8),(3,12),(4,16). The first two have rho=7,11>5. The last gives (rho,-h)=(5,-1), and the unique crossing endpoint is (1,0). Hence L=4, delta_F=3; Proposition 7.8(3) gives 3*gamma>5.

For the quintic d=4 or 5 the same successor lemma gives A0=B1. But (4,20) violates v<=u(u-1), as does (5,25). At d=6 any off-top corner has q0=3: q0=6 would leave no q_k dividing 6 but not q0. Thus its coordinates are multiples of 3, with u<=6 and u>=4, so u=6. Testing mu=1/3,2/3 and v=9,12,...,30 gives only (6,15), mu=2/3 and (3,-1), with endpoint (1,0). Values with sum<=20 are excluded by Theorem 7.11; the other values either have rho>6 or no lattice endpoint below the diagonal. At the top corner (6,30), only end(F)=(5,25) survives. For (6,15), 7.8(3) says gamma>3, leaving (5),(4,1). For (6,30), it says 4*gamma>6, leaving the six partitions tabulated below.

At the lower quintic corner, there is no room for a nonvertical successor, since the primitive corner already has x-coordinate 6. Hence its next and last regular corner is ((6,30),(1,0)); Theorem 7.6 forces d_1=3 and q_1=6. These satisfy every successor condition: 3|d_1, 6 does not divide 3, and Omega(d_1)=1. In particular Corollary 7.10 does not apply, since the first coordinate is 6 while q0=3. The normalized right coefficient is of the form

    [x^(6m)]P = y^(15m) q(y)^(3m), deg q=5, q(0)!=0,

after compatible scalar normalization; Q has the same expression with m replaced by n. This follows from the third-power statement for the vertical face and both endpoint multiplicities. It is additional necessary data; q is not set to a monomial.

### The (3,5) exclusion and repair by an explicit Laurent change

The exact sieve first forces A0=(3d,5d) at d=3,4,5,6, whenever any candidate remains. For d=3 and d=5 the endpoint and source-cover power conditions leave none. At d=4, only direction (2,-1), A0prime=(2,0), L=10 remains, with preliminary partitions (10),(8,2),(6,4). At d=6, only direction (2,-1) remains: A0prime=(4,2), L=14, partitions (14),(12,2),(10,4),(8,6), or A0prime=(3,0), L=15, partitions (15),(12,3),(9,6). These lists are exact finite arithmetic consequences, independently checked by lattice enumeration. They do not yet use the full polynomial F identity.

For a surviving direction (2,-1), use the explicitly invertible Laurent map

    x=X^2 Y, y=X^(-1); inverse X=1/y, Y=x*y^2.

Its Jacobian is 1. Therefore Ptilde=P(X^2Y,X^(-1)) and Qtilde form a Keller pair in L^(1). Their normalized right endpoint is (d,3d), since the original primitive face has weight d and ends at (3d,5d). Also v_(1,1)(Ptilde)=v_(3,-1)(P), and Proposition 6.1(8) gives the necessary ratio m/n; the (1,0) ratio is given by 6.1(3). The inequality d-3d<0 verifies the remaining (m,n)-pair hypothesis. Proposition 5.20 standardizes this pair by a translation of Y alone. This preserves the endpoint (d,3d), and shifts but does not merge distinct roots of its right coefficient. All of these statements apply in L^(1), without asserting plane polynomiality of Ptilde.

At d=4, the transformed starting corner has sum<=16, so Theorem 7.11 forces (4,12). It coincides with the right endpoint. There is therefore no right vertical edge, and the right coefficient must be a monomial after translation (alternatively use Corollary 7.10). But the unshifted coefficient is

    X^(4m) [Y^2 p(Y)]^m, deg p=10, p(0)!=0.

The polynomial Y^2 p(Y) has the root 0 and a nonzero root. Translation cannot make it a monomial. This proves the d=4 exclusion. It does not appeal to Remark 7.14.

At d=6, the transformed endpoint is (6,18). The same finite sieve gives only primitive corner (6,15), direction (3,-1), end(F)=(4,10). Since the x-coordinate is already 6, the right coefficient has a root of multiplicity exactly 15m after translation. Before translation it is [Y^r0 p(Y)]^m. In the seven preliminary partitions above, only r0=3 and p(Y)=(Y-lambda)^15 has a root of multiplicity 15. Every other partition has maximum multiplicity at most 14, including the root at 0. Consequently

    R=x^3(x*y^2-lambda)^15, lambda!=0, gamma=15.

Its support consists of (3+k,2k), 0<=k<=15, all present. This proves the unique remaining primitive face at d=6 at the stated necessary-data scope. The next section independently certifies [F,R]=R for this face.

## PROVED HERE: complete face-root equations

For a primitive face R=x^r0 y^s0 p(T), T=x^h y^rho, set W=rho*r0-h*s0 and e=rho-h. GGV Theorem 2.6 and Proposition 6.4 imply that the scaled auxiliary polynomial has the form F=xy*f(T), with deg f=delta_F, f(0)=1/(s0-r0), and

    (s0-r0)*f*p + e*T*f*p' - W*T*f'*p = p.                 (F)

Indeed every nonnegative lattice monomial of F has exponents (1+h*j,1+rho*j), j>=0; its first coefficient cannot vanish because the right side has nonzero constant coefficient p(0). The original GGV auxiliary element for R^m is F/m. The equation is obtained here by differentiating in x,y, not by importing a formal converse of GGV.

Write the distinct roots of f as a_1,...,a_D, D=delta_F; they are nonzero and simple. Put e_i=ord_(a_i)(p), allowing e_i=0 for the roots of f that are not roots of p. Then (F) is equivalent to

    sum e_i=L,
    sum_i (e*e_i-W)*a_i^k = 0,              1<=k<D,         (M)
    f(T) = product_i(T-a_i) / ((s0-r0)*product_i(-a_i)).

No e_i with e*e_i=W is permitted. To prove the equivalence, divide (F) by T*f*p:

    1/(T*f) = (s0-r0)/T + sum_i (e*e_i-W)/(T-a_i).

The constant moment cancels because (s0-r0)+e*L-W*D=0. The other D-1 vanishing moments make the right side decay to order T^(-D-1); comparing the residue at zero fixes the remaining constant. Conversely the identity proves (F). Simplicity and root inclusion follow directly at each nonzero root, or from GGV Proposition 2.11. This proof retains all unused roots through the e_i=0 entries.

Equations (M), nonzero distinct a_i, and the tables below give an exhaustive parameterization of the polynomial F face identity. They are necessary, not sufficient, for a whole GGV/Keller pair. The checker verifies (F) and independently differentiates [F,R]-R in the original plane for every algebraic parameter value, by exact polynomial remainder and unit checks.

### Quartic face table: A0=(5,20), T=xy^5

All rows have R=x*lambda^4*p(T/lambda), lambda!=0; p is monic. The ordinary chart leading form is H=r*lambda^4*w^4*p(r/(lambda*w)).

| Root multiplicities | permitted selected gamma | p(Z) | parameter equation |
|---|---|---|---|
| (4) | 4 | (Z-1)^4 | none |
| (3,1) | 3 | (Z-1)^3(Z-t) | 3t^2-7t+7=0 |
| (2,2) | 2 | (Z-1)^2(Z-t)^2 | t^2-3t+1=0 |
| (2,1,1) | 2 | (Z-1)^2(Z^2-3Z+3) | none |

For example the final row gives H=r(r-lambda*w)^2(r^2-3lambda*r*w+3lambda^2*w^2). The parameters in the table include every conjugate root, and no internal coefficient is assumed nonzero in setting up the classification.

### Quintic top-corner face table: A0=(6,30), T=xy^6

All rows have R=x*lambda^5*p(T/lambda), lambda!=0; the ordinary chart leading form is H=r*lambda^5*w^5*p(r/(lambda*w)).

Define

    C(t)=27t^6-216t^5+666t^4-982t^3+666t^2-216t+27,
    z(t)=(297t^5-2295t^4+6597t^3-8453t^2+4425t-333)/630,
    s(t)=4+4t-6z(t).

| Root multiplicities | permitted selected gamma | p(Z) | parameter equation |
|---|---|---|---|
| (5) | 5 | (Z-1)^5 | none |
| (4,1) | 4 | (Z-1)^4(Z-t) | (t-2)(13t^2-16t+16)=0 |
| (3,2) | 3 or 2 | (Z-1)^3(Z-t)^2 | 64t^3-216t^2+324t-81=0 |
| (3,1,1) | 3 | (Z-1)^3[Z^2+(6t-9)Z+21t^2-54t+36] | 56t^3-189t^2+216t-84=0 |
| (2,2,1) | 2 | (Z-1)^2(Z-t)^2(Z-s(t)) | C(t)=0 |
| (2,1,1,1) | 2 | (Z-1)^2(Z^3-4Z^2+6Z-4) | none |

The reducible equation in the (4,1) row is deliberately retained in full, including t=2. The coefficient denominators are nonzero rational constants; no parameter stratum is lost through them. For all roots of the displayed equations, the intended distinct roots and all auxiliary F roots are distinct and nonzero; the checker certifies this using discriminants and gcds with the parameter polynomials. The (2,2,1) equations can equivalently be kept as the three moments with weights (4,4,-1,-6) at roots (1,t,s,z), rather than the displayed elimination.

### Quintic lower-corner face table: A0=(6,15), T=xy^3

Here R=c*x*lambda^5*p(T/lambda), c,lambda!=0. The scalar c is retained because the primitive endpoint is not the monic top endpoint.

| Root multiplicities | selected gamma | p(Z) | parameter equation |
|---|---:|---|---|
| (5) | 5 | (Z-1)^5 | none |
| (4,1) | 4 | (Z-1)^4(Z-t) | 2t^2-5t+5=0 |

In both rows the primitive face has support on (1+k,3k), 0<=k<=5. Its weighted chart image is c*r*w^5*lambda^5*p(r*w^2/lambda), with weight (-2,1) on (r,w), subject to the chart qualification below. Its **ordinary** leading form is just H=c*r^6*w^15, of degree 21. The primitive roots lambda,t*lambda do not enter that ordinary leading form.

### (3,5) face table

There is one row at d=6:

    R=x^3(x*y^2-lambda)^15, gamma=15, lambda!=0.

For lambda=1 a direct auxiliary certificate is

    F=-(2/9)*x*y*(T-1)*(T-3/2), T=x*y^2,
    [F,R]=R.

For arbitrary lambda replace the two factors by (T/lambda-1),(T/lambda-3/2). This keeps F(0)/(xy)=-1/3. The coefficient -2/9 is unchanged. For R^m use F/m.

### Independent geometric tuples for the (3,5) sieve

Before the multiplicity and cover-power conditions, the complete normal-first lattice oracle returns:

| d | (A0; end(F); direction; A0prime) |
|---:|---|
| 3 | ((9,15);(3,5);(2,-1);(2,1)) |
| 4 | ((12,20);(3,5);(2,-1);(2,0)) and the same with A0prime=(3,2) |
| 5 | ((15,25);(3,5);(2,-1);(3,1)) and the same with A0prime=(4,3) |
| 6 | ((9,12);(3,4);(3,-2);(1,0)); ((15,21);(5,7);(3,-2);(1,0)); ((18,30);(3,5);(2,-1);A0prime), with A0prime=(3,0),(4,2),(5,4) |

For d=3 and 5 the cover power is 1 because gcd(rho*r0,s0)=1, and 7.8(2) would require 1-d/gamma>1. At d=4, A0prime=(3,2) would require all multiplicities even while their sum is 9, so the same strict inequality is impossible. At d=6, the off-top cases have rho=3, r0=1, s0=0 and L=4 or 7; the cover power divides gcd(3,L)=1, while the required strict inequality is 1-3/gamma>1. The top case A0prime=(5,4) similarly has cover power dividing gcd(10,4,13)=1 and is excluded. This leaves exactly the preliminary partitions used in the Laurent-transfer proof.

## PROVED HERE: charts, weights, and the leading forms supplied to rows

### Alpha=1, ordinary degree

In standard source coordinates let

    r=x*y^beta+B(y), w=1/y, B in C[y],
    x=r*w^beta-w^beta*B(1/w).

For any source monomial x^i y^j, the unique top Laurent term in ordinary total (r,w)-degree is r^i w^(beta*i-j), with degree (beta+1)i-j. All B terms have smaller total degree because their exponents in B are nonnegative. The map (i,j)->(i,beta*i-j) is injective, so these top terms cannot cancel between source monomials. Thus, whenever the full transform belongs to C[r,w],

    deg Fchart = v_(beta+1,-1)(P),

and its homogeneous leading form is obtained from that face term by term. This proves the weight identity for arbitrary B, not only a sampled B. It does not prove that the full transform is polynomial.

For a primitive normal (rho,-h), its monomial part corresponds to weights (rho-beta*h,h) on (r,w). For a nonzero B this is a filtered chart change only if rho-beta*h+h*j>0 for every exponent j in B; equality terms must instead be retained in the initial substitution. In particular the lower quintic corner has weight (-2,1): its simple monomial-face image is valid when B has only terms of degree greater than 2, and is always valid when B=0. If B has a quadratic term, that term contributes to the initial substitution; constant and linear terms can change the filtration further. The ordinary-degree statement in the preceding paragraph remains valid for every polynomial B.

A second exact chart matching this lower direction is s=x*y^3, w=1/y, with weights (0,1). Then R=c*s*w^3*lambda^5*p(s/lambda). Alternatively s=x*y^2 with ordinary weights (1,1) gives the direction (3,-1), but the face is Laurent:

    R=c*s*w^(-3)*product_i(s-lambda_i*w)^e_i.

These are explicitly named charts, not claims of polynomial descent.

### Leading-form input table

In the table a product is over the roots and multiplicities specified in the earlier exact tables. For P and Q the corresponding forms are H^m and H^n, after compatible constant scalings; the scalar c in the lower branch is retained.

| Slope and first surviving d | Primitive direction | Equals ordinary (r,w) direction? | Homogeneous leading form H | degree of H |
|---|---|---|---|---:|
| (1,4), d=5 | (5,-1) | yes | r*product_i(r-lambda_i*w)^e_i, sum e_i=4 | 5 |
| (1,5), d=6, A0=(6,30) | (6,-1) | yes | r*product_i(r-lambda_i*w)^e_i, sum e_i=5 | 6 |
| (1,5), d=6, A0=(6,15) | (3,-1) | no; ordinary direction is (6,-1) | c*r^6*w^15 | 21 |
| (3,5), d=6, on cubic cover (U,V) | (2,-1) | ordinary cover degree equals 3 times this weight | U^3(U-lambda*V)^15 | 18 |

The lower quintic ordinary face is the **monomial** at A0, since there is no nonvertical edge between (3,-1) and (1,0). It must not be replaced by r*product(r-lambda_i*w)^5. No further use of Remark 7.14 is hidden in this table.

If polynomial descent to the alpha=1 chart has been established separately, these degrees give finite row degree bounds: deg_r [w^j]Fchart <= D*m-j and deg_r [w^j]Gchart <= D*n-j, with D=5,6,21 respectively. The chart Jacobian is

    J_(r,w)(Fchart,Gchart)=-kappa*w^(beta-2),

by dx/dr=w^beta and dy/dw=-w^(-2). Thus the nonzero determinant row is w^2 in the quartic chart and w^3 in the quintic chart; the cubic-chart right-hand side -kappa*w must not be copied unchanged. These are conditional row-system inputs, not a proved row-system inconsistency.

### Alpha=3: the grading matches, but polynomial descent fails for the raw leading form

For r=x^3*y^5 and w=1/y, the formal ordinary degree of a source monomial is ((5+1)/3)i-j=2i-j. So the normal is (2,-1), not (6,-1). However, this map has degree 3 on fields. Use the explicit cover

    x=U*V^5, y=V^(-3), r=U^3, w=V^3.

Then the monomial x^i y^j becomes U^i V^(5i-3j), of total degree 3(2i-j). At the surviving primitive face,

    R(U*V^5,V^(-3))=U^3(U-lambda*V)^15.

Every exponent of V in this face is nonnegative, and all sixteen monomials are present. Its coefficient of U^17 V is -15lambda, which is nonzero and has neither exponent divisible by 3. Therefore it does not lie in C[U^3,V^3]=C[r,w]. In r,w it is only the fractional expression

    r*(r^(1/3)-lambda*w^(1/3))^15.

It cannot be called a polynomial leading form in the original (r,w) chart. If one renames cover coordinates U,V as r,w, the required linear-factor form is r^3(r-lambda*w)^15, but the cover must remain explicit. The Jacobian of this cover is -3V, so a polynomial pullback pair, **if** constructed, would satisfy J_(U,V)=-3kappa*V. The full source polynomials may still have negative V powers; the primitive face alone proves no full polynomiality. An added B(y) in r=x^3*y^5+B(y) requires a separately tracked algebraic chart; it is not the rational monomial cover just written.

## Literal normalization, precise first gap, and nonclaims

The original literal front end makes an (m,n)-pair: the total-degree and x-degree ratios are m/n, and the endpoint (alpha*p,beta*p) is above the diagonal. GGV Proposition 5.20 then uses only a source translation, say Pbar(x,y)=P(x,y+tau), to make it standard. This preserves the rectangle, the top corner, and the degree ratios. It is not the unspecified source automorphism of Proposition 4.7, and no GGV gcd-minimality is needed anywhere above.

In every top-corner branch of the table, the primitive supporting inequality at x=alpha*p forces the translated highest-x coefficient to be y^(beta*p). The repository's literal depression [x^(alpha*p)y^(beta*p-1)]P=0 then forces tau=0. Thus the top-corner faces transfer directly to the literal depressed coordinates. For the lower quintic branch the same conclusion is unavailable: if the normalized right coefficient is y^(15m)q(y)^(3m), q=y^5+c4*y^4+..., then depression gives tau=c4/10. It does not force tau=0. Either work in the explicitly translated source coordinates, or write Y=y-tau and use w=1/Y and r=x*Y^5+B(Y). Do not silently identify this with w=1/y in the original depressed chart.

**First unsupported inference for feeding the general finite row system:** the corner and face identities do not imply that the complete transformed P,Q lie in C[r,w] (nor on the chosen cover in C[U,V]). In the lower quintic branch they also do not give the cubic system's monic r-leading coefficient or its ordinary linear-factor H. Polynomial descent and the actual adapted-chart construction are separate B1-to-row obligations. The exact H tables above are the available leading-form inputs, conditional on that construction; the naive request for a polynomial H=r^a product(r-lambda*w)^b in every original chart is false on the displayed cubic-cover face.

No step in this lane asserts a Keller pair exists, excludes any d above the finite ranges stated, promotes an auxiliary F identity to the auxiliary G0 assertion of GGV, or establishes unrestricted JC2. The target remains OPEN.

### Equality strata in the lower weighted chart

For clarity, if B has no constant or linear term but has coefficient B2 at y^2, the (-2,1)-initial substitution is

    x_initial=w^3(r*w^2-B2), T_initial=r*w^2-B2.

Thus the primitive image is

    c*w^3*(r*w^2-B2)*product_i(r*w^2-B2-lambda_i)^e_i.

Every stratum B2=0 or B2+lambda_i=0 is retained. These terms cannot be dropped as “lower order” in that weight. This reinforces why the ordinary leading-form table and the primitive weighted-face table are different inputs in this branch.

## Hostile controls and checks

P7, recorded before the final control computation: the published cubic R=x(xy^4-1)^3 must survive both the corner arithmetic and its polynomial F identity. The quartic pair P0=R4^2+y, Q0=R4^3 with R4=x(xy^5-1)^4 should retain the quartic primitive face and its auxiliary F identity, but have nonconstant Jacobian and a pole w^(-1) in the B=0 chart. It should refute only “face identities imply polynomial descent.” Finally R=x(T-1)^3(T-2), T=xy^5, should fail the degree-three auxiliary-F equation, showing that its multiplicity partition alone does not permit arbitrary root positions.

The cubic hostile control passes. The exact quartic near-control satisfies

    J(P0,Q0)=-3*R4^2*(R4)_x,
    P0(r*w^4,1/w)=[r(r-w)^4]^2+w^(-1).

Its two primitive faces are R4^2 and R4^3, its top corners are (10,40) and (15,60), and the degree-three auxiliary F exists. It has a pole despite these face properties. No nonexistence inference is applied to this non-Keller control. The arbitrary-ratio control fails an exact linear polynomial system for F, consistently with 3*2^2-7*2+7=5, not zero.

The final checker also verifies the exact moment-ideal equivalence for the sextic (2,2,1) family in both directions, all other root-table eliminations through Newton identities, all parameter denominators and collision conditions, every internal coefficient stratum, eleven finite corner boxes by two independent lattice enumerations, the explicit Laurent change and its inverse/Jacobian, and ordinary monomial and cubic-cover support identities. It writes no files and imports no repository code.

All claimed finite symbolic identities are exact over Q and the displayed quotient algebras, including every root of reducible parameter equations. These are proofs for those fixed algebraic systems. They do not supply a uniform exclusion in m,n. All conclusions here are lane-local candidate evidence; no authoritative repository status was edited or promoted.

## Supplementary verbatim premises used in the proofs

The source label `pavadass` is Proposition **2.11**, not Remark 2.8. Other relevant label translations are `central` = Theorem 2.6, `case II` = Proposition 5.14, `case IIb` = Proposition 5.16, `encima de la diagonal` = Proposition 5.18, `todos son Smp` = Proposition 5.20, and `fracciones de F` = Corollary 7.2.

### Theorem 2.6

```tex
\begin{theorem}\label{central} Let $P\in L^{(l)}$ and let $(\rho,\sigma)\in \mathfrak{V}_{> 0}$ be such that
$v_{\rho,\sigma}(P)>0$. If $[P,Q]\in K^{\times}$ for some $Q\in L^{(l)}$, then there exists $G_0\in K[P,Q]\setminus\{0\}$
and a $(\rho,\sigma)$-ho\-mo\-ge\-neous element $F\in L^{(l)}$ such that
\begin{equation}\label{eq central}
v_{\rho,\sigma}(F)=\rho+\sigma,\quad[F,\ell_{\rho,\sigma}(P)]= \ell_{\rho,\sigma}(P)\quad \text{and}\quad [
\ell_{\rho,\sigma}(G_0), \ell_{\rho,\sigma}(P)]F= \ell_{\rho,\sigma}(G_0)\ell_{\rho,\sigma}(P).
\end{equation}
Moreover, we have
\begin{enumerate}

\smallskip

\item If $P,Q\in L$, then we can take $F\in L$.

\smallskip

\item $\st_{\rho,\sigma}(P)\sim\st_{\rho,\sigma}(F)$ or $\st_{\rho,\sigma}(F) = (1,1)$.

\smallskip

\item $\en_{\rho,\sigma}(P)\sim\en_{\rho,\sigma}(F)$ or $\en_{\rho,\sigma}(F)= (1,1)$.

\smallskip

\item $\st_{\rho,\sigma}(P)\nsim (1,1)\nsim\en_{\rho,\sigma}(P)$.

\smallskip

\item If we define recursively $G_i:=[G_{i-1},P]$, then $[\ell_{\rho,\sigma}(G_i),\ell_{\rho,\sigma}(P)]=0$
  for $i\ge 1$.
\end{enumerate}
\end{theorem}
```

### Proposition 2.11

```tex
\begin{proposition}\label{pavadass} Let $(\rho,\sigma)\in\mathfrak{V}^0$ and $P,F\in L^{(l)}\setminus\{0\}$.
Assume that $F$ is $(\rho,\sigma)$-ho\-mo\-ge\-neous, $v_{\rho,\sigma}(P)>0$ and
\begin{equation}\label{conmutador de F y P}
[F,\ell_{\rho,\sigma}(P)]=\ell_{\rho,\sigma}(P).
\end{equation}
Write
$$
F=x^{\frac{u}{l}}y^v f(z)\quad\text{and}\quad \ell_{\rho,\sigma}(P)=x^{\frac{r}{l}}y^s p(z) \quad\text{with
$z:=x^{-\frac{\sigma}{\rho}}y$ and $p(0)\ne 0\ne f(0)$.}
$$
Then
\begin{enumerate}

\smallskip

\item $f$ is separable and every irreducible factor of $p$ divides $f$.

\smallskip

\item If $(\rho,\sigma)\in \Dir(P)$, then $v_{0,1}(\st_{\rho,\sigma}(F))< v_{0,1}(\en_{\rho,\sigma}(F))$.

\smallskip

\item Suppose that $p,f\in K[z^k]$ for some $k\in\mathds{N}$ and let $\ov p$ and $\ov f$ denote the
    univariate polynomials defined by $p(z)=\ov p(z^k)$ and $f(z)=\ov f(z^k)$. Then $\ov f$ is separable
    and every irreducible factor of $\ov p$ divides $\ov f$.

\smallskip

\item If $P,F\in L$ and $v_{0,1}(\en_{\rho,\sigma}(F))-v_{0,1}(\st_{\rho,\sigma} (F)) = \rho$, then the
    multiplicity of each linear factor (in an algebraic closure of $K$) of $p$ is equal to
$$
\frac{1}{\rho} \deg(p)= \frac{1}{\rho}\bigl(v_{0,1}(\en_{\rho,\sigma} (P)) -v_{0,1}(\st_{\rho,\sigma}(P)
\bigr).
$$

\smallskip

\item Assume that $(\rho,\sigma)\in \Dir(P)$. If $s>0$ or $\# \factors(p)>1$, then there exist no
    $(\rho,\sigma)$-ho\-mo\-geneous element $R\in L^{(l)}$ such that
\begin{equation}\label{condicions para R}
v_{\rho,\sigma}(R)=\rho+\sigma\quad\text{and}\quad [R,\ell_{\rho,\sigma}(P)]=0.
\end{equation}
Consequently, in this case $F$ satisfying~\eqref{conmutador de F y P} is unique.
\end{enumerate}
\end{proposition}
```

### Proposition 5.16

```tex
\begin{proposition}[\textrm{Case II.b)}]\label{case IIb}
Let $(P,Q)$ and $((a/l,b),(\rho,\sigma))$ be as in Proposition~\ref{case II}. Assume that
$[\ell_{\rho,\sigma}(P),\ell_{\rho,\sigma}(Q)]= 0$ and write $\ell_{\rho,\sigma}(P)=x^{k/l}\mathfrak p(z)$
where $z:=x^{-\sigma/\rho}y$ and
$\mathfrak p(z)\in K[z]$. If $\# \factors(\mathfrak{p}(z))\!>\!1$ and  $v_{1,-1}(\st_{\rho,\sigma}(P))\!>\!0$,
then there exists $\lambda\in K^{\times}$ such that $z-\lambda$ has mul\-tiplicity
$$
m_\lambda\ge \frac ml\left(\frac{a\rho+bl\sigma}{\rho+\sigma}\right)
$$
in $\mathfrak{p}(z)$.
\end{proposition}
```

### Proposition 5.18

```tex
\begin{proposition}[\textrm{Case II}]\label{encima de la diagonal}

Let $(P,Q)$ and $((a/l,b),(\rho,\sigma))$ be as in Proposition~\ref{case II} and let $l'\!:=\lcm(\rho,l)$.
Assume that $[\ell_{\rho,\sigma}(P),\ell_{\rho,\sigma}(Q)]\!=\! 0$ and write $\ell_{\rho,\sigma}(P)\!=x^{k/l}
\mathfrak p(z)$ where $z\!:=x^{-\sigma/\rho}y$ and $\mathfrak p(z)\in K[z]$.
Assume also that $\# \factors(\mathfrak{p}(z))>1$
and that there exists $\lambda\in K^{\times}$ such that the multiplicity
$m_\lambda$ of $z-\lambda$ in $\mathfrak{p}(z)$, satisfies
\begin{equation}\label{mlambda}
m_\lambda\ge\frac ml\left(\frac{a\rho+bl\sigma}{\rho+\sigma}\right).
\end{equation}
Define $\varphi\in\Aut(L^{(l')})$ by $\varphi(x^{1/l'}):=x^{1/l'}$ and $\varphi(y):=y+\lambda x^{\sigma/\rho}$,
 and set
$$
A^{(1)}:=\frac 1m\st_{\rho,\sigma}(\varphi(P))\qquad\text{and}\qquad
(\rho',\sigma'):=\Pred_{\varphi(P)}(\rho,\sigma).
$$
Then

\begin{enumerate}

\smallskip

\item We have $\en_{\rho,\sigma}(\varphi(P))= \en_{\rho,\sigma}(P)$ and for all $(\rho,\sigma)
    <(\rho'',\sigma'') < (-\rho,-\sigma)$ the equalities
$$
\ell_{\rho'',\sigma''}(\varphi(P))=\ell_{\rho'',\sigma''}(P)\quad\text{and}\quad\ell_{\rho'',\sigma''}(\varphi(Q))=\ell_{\rho'',\sigma''}(Q)
$$
hold.

\smallskip

\item $(\varphi(P),\varphi(Q))$ is an $(m,n)$-pair in $L^{(l')}$.

\smallskip

\item $(\rho,\sigma)\in \Dir(\varphi(P))$, $\st_{\rho,\sigma}(\varphi(P))=\Bigl(\frac kl,0\Bigr)+
    m_\lambda\Bigl(-\frac{\sigma}{\rho},1\Bigr)$ and $m\mid m_\lambda$.

\smallskip

\item $(A^{(1)},(\rho',\sigma'))$ and $((a/l,b),(\rho,\sigma))$ are regular corners of $(\varphi(P),\varphi(Q))$.
The second one is of type~IIa).

\end{enumerate}
\end{proposition}
```

### Proposition 5.20

```tex
\begin{proposition}\label{todos son Smp} For each $(m,n)$-pair $(P,Q)$ in $L^{(1)}$, there exists an
automorphism $\varphi$ of $L^{(1)}$ such that $(\varphi(P),\varphi(Q))$ is a standard $(m,n)$-pair with
$$
v_{1,1}(\varphi(P))=v_{1,1}(P),\quad v_{1,1}(\varphi(Q))=v_{1,1}(Q)\quad\text{and} \quad
\en_{1,0}(\varphi(P))=\en_{1,0}(P).
$$
Moreover, if $(-1,1)<\Succ_{P}(1,0),\Succ_{Q}(1,0)<(-1,0)$, then
$$
(-1,1)<\Succ_{\varphi(P)}(1,0),\Succ_{\varphi(Q)}(1,0)<(-1,0).
$$
Furthermore, if $P,Q\in L$, then we can take $\varphi\in \Aut(L)$.
\end{proposition}
```

Proposition 5.20 proof explicitly gives the translation in its final bullet:

```tex
\item[-] $\varphi(x)=x$ and $\varphi(y)=y+\lambda$, for some $\lambda\in K^{\times}$.

\smallskip
```

The supplied TeX of Proposition 7.8(1) prints a subscript j0 in its displayed conclusion, while its proof discusses the initial corner A0. We preserve the statement verbatim and do not use this disputed subscript in any exclusion here. Corollary 7.10 is used as stated; the relevant q1 not-dividing q0 conclusion is explicitly Theorem 7.6(8). The bibliographic version and date were also checked against [the primary arXiv v3 page](https://arxiv.org/abs/1401.1784v3); the long quotations above use the supplied local document.

## Final validation record

The complete checker finished successfully with SymPy 1.14.0: 14 exact auxiliary-face certificate families (including the published cubic control), eleven independently enumerated corner boxes, 147 expanded ordinary-chart monomial checks, 589 Laurent-transfer monomial identities, exact parameter-ideal equivalences, cover non-descent, and all hostile controls. Every one of the 19 TeX quotation blocks was checked as a literal substring of the supplied source (newline normalization only). Markdown fences and Python syntax were checked separately from the mathematical tests.

Run from any directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 /tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/gpt-LJ/check_candidate.py
```

A root lambda_i=0 is not a discarded stratum: it changes the monomial y factor and hence A0prime, and such endpoints were included in the complete endpoint enumeration before requiring p(0)!=0. In the normalized lower quintic right coefficient, the scalar relation is c=q(0)^3. No independent genericity of c or a row coefficient is assumed.

Source SHA256: `b4908fd596d555c745b3bdce9613e64c056052d7237efc1419d9c24c0e6004d5`.

This was one solo run. Only this scratch directory was written; no git command, repository mutation, other model, agent, or protected host was used.

## Review addenda (14 September 2026, after the Opus review)

Two lemmas used above without statement, both checked in
`controller-uniform/review_oracle_wall_opus.py`.

**Corner-chain reachability.** The regular corners run counterclockwise
from A_0=(u,v) to A_k=(1/m) en_{1,0}(P)=(U,V) with every intermediate
normal strictly between (rho_0,sigma_0) and (1,0) (Theorem 7.6(1) with
Remark 5.12). Hence whenever A_0 differs from A_k,
h_0 (V-v) - rho_0 (U-u) > 0 with h_0=-sigma_0. At (3,5), d=6 this
removes the seven raw sieve survivors (6,15), (9,15), (9,21), (9,24),
(12,21), (12,30), (15,27) and leaves (9,12), (15,21) off the top corner
plus the three branches at (18,30), which is the table above.

**Exclusion of the transformed corner (4,12) at d=6.** For the image of
the (3,5) pair at d=6 under (x,y)=(X^2 Y, X^(-1)) one has
(1/m) en_{1,0} = (6,18), and Theorem 7.11 permits A_0=(4,12); the
reachability inequality from (4,12) to a right endpoint (6,e) demands
e >= 21 while e <= 15, so (4,12) is excluded, as are (6,12) and (5,15)
(Theorem 7.11) and (6,18) (no admissible A_0'); the transformed sieve
therefore gives only (6,15), as stated.

**Why the transfer is specific to (2,-1).** The map (x,y)=(X^2 Y, X^(-1))
has Jacobian 1; the analogous map for (rho,-1) with rho different from 2
has Jacobian X^(rho-2) and is not Keller-preserving. The (1,4) and (1,5)
tables above therefore rest on the plain sieve only.

**Two rows not independently re-derived.** The (1,5) top-corner rows
(3,1,1) and (2,2,1) use a re-parametrisation that the review did not
match symbol by symbol; they rest on the lane checker alone.

