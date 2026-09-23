# Transcription: [ALG]=arXiv:1708.07936v1 sec.2-5, the machinery behind the p.25 table

Read directly from `research/coord-20260922/bl3-r8c-b2-g16-minimal-by-heitmann/sources/1708.07936v1.pdf`
via `helpy pdf read --mode text`, pages 12-14, 19-25 (this session, 23 Sep 2026).

## What Algorithm 8 itself needs (NOT replicated here — see FIRST GAP)
Algorithm 8 ("admissible complete chains with v11(A0)<=M") builds each chain
(C0,...,Cj,Aj+1) via Algorithm 6 (`GetCompleteChains`, p.12, transcribed below) applied
repeatedly, driven by Theorem 2.20 (p.12-14, transcribed in full below), which itself rests
on GGV17's Newton-polygon apparatus: "regular corner" types I/II(a)/II(b)/III, `dir`,
`en_{rho,sigma}`, `st_{rho,sigma}`, `ell_{rho,sigma}`, "valid edge", "child of an edge",
`NumberOfFactors`. None of these primitives are defined inside [ALG] itself — they are
imported wholesale from GGV17 (arXiv's ref [1], *A Non-Existence Result for a Conjecture
about the Jacobian Conjecture*), which is a ~45-page paper this session did not read.
Building Algorithm 8 faithfully requires reproducing that entire apparatus first.

## Algorithm 6: GetCompleteChains (p.12, verbatim pseudocode)
Input: a valid edge C0=(A,A')=((a,b),(a',b')). Output: CompleteChains, all complete chains
starting at C0, length <= NumberOfFactors(gcd(b,(b-b')/rho)) + 1 where (rho,sigma):=dir(A-A').
```
(rho,sigma) <- dir(A-A')
Lmax <- NumberOfFactors(gcd(b,(b-b')/rho)) + 1
OpenChains <- (C0); j <- 0
while j < Lmax:
    POpenChains <- {}
    for CH in OpenChains:
        Last <- last element of CH
        (ChildrenList, FinalList) <- GetChildrenAndFinalList(Last)
        for A1 in FinalList: add CH+A1 to CompleteChains
        for (A1,A1') in ChildrenList: add CH+(A1,A1') to POpenChains
    OpenChains <- POpenChains; j <- j+1
return CompleteChains
```
`GetChildrenAndFinalList` is not itself printed on the pages read (it is Algorithm 5,
presumably p.11, not fetched this session).

## Theorem 2.20 (p.12-14): the structure Algorithm 8 must realise
For each standard (m,n)-pair (P,Q) there exist (P_i,Q_i),(A_i,A_i'),(rho_i,sigma_i),l_i for
0<=i<=j+1 with 14 stated properties (l0=1; (rho_i,sigma_i) strictly decreasing; A0=(1/m)en_{1,0}(P);
each (A_i,(rho_i,sigma_i)) a regular corner of type II, generating a child edge; type II.b)
corners advance l via a root lambda of a polynomial p_i(z) with multiplicity divisible by m;
the terminal corner is type I). This is the theorem Algorithm 8 computes chains for. Proof
occupies all of p.13-16 (not fully transcribed; cites GGV17 Remarks 5.8-5.12, Propositions
5.13-5.18, Theorem 7.6 throughout).

## Section 3 (self-contained, FULLY transcribed and replicated below)
**Prop 3.1** (p.19-20): a type I.a) regular corner can be moved to type I.b) by an explicit
automorphism phi(x^{1/l})=x^{1/l}, phi(y)=y+lambda*x^{sigma/rho}; regular corners are preserved.

**Prop 3.2** (p.20): for a final corner A=(a<>l,b) [meaning a in N with denominator l, i.e.
point (a/l,b)] and k with st_{rho,sigma}(Q)=(k/l,0): let e_k:=gcd(k,bl-a). Then (e_k/k)|n and
  (m+n)*b - (n*e_k/k)*((bl-a)/e_k) = 1.          (3.17)
Symmetric statement (3.18) if st_{rho,sigma}(P)=(k/l,0) instead (swap m<->n).
Proof (p.20-21): direct valuation computation from en_{rho,sigma}(P)=m(a/l,b),
en_{rho,sigma}(Q)=n(a/l,b), giving (m+n)bk - n(bl-a) = k, hence k | n(bl-a), and since
k/e_k and (bl-a)/e_k are coprime, (k/e_k)|n.

**Construction after Prop 3.2** (p.21): to find all (m,n) with (3.17): check
gcd(b,(bl-a)/e_k)=1; find Bezout M,N (N>=1 minimal) with Mb - N(bl-a)/e_k = 1; set
n:=N*k/e_k, m:=M-n; keep pairs with m>1, n>1, gcd(m,n)=1.

**Definition 3.3** (p.21): I(A):={k in N: 1<=k<l-a/b, gcd(b,(bl-a)/gcd(k,bl-a))=1}. For k in
I(A), MN_k(A):={(m,n) in N^2: m,n>1, gcd(m,n)=1, (m+n)bk-n(bl-a)=k}. MN(A):=union over
k in I(A) of MN_k(A).

**Family parametrisation** (p.21-22, eq. 3.20 + Lemma 3.4): with e_k, Delta^(1):=(bl-bk-a)/e_k,
Delta^(2):=bk/e_k, the solutions of (3.17) with m,n>1 form an arithmetic sequence
m_{kj}=m_{k0}+j*Delta^(1), n_{kj}=n_{k0}+j*Delta^(2), split into e_k/k residue classes i,
each of CONSTANT gcd(m,n) (Lemma 3.4, proved p.22); exactly one class per k has gcd=1
(same lemma). This is exactly what our `impl1_constructive.py::mn_family` builds, and what
`compare_all.py`'s brute-force direct solver of (3.17)+gcd=1 checks independently.

**Algorithm 9: GetmnFamilies** (p.23, verbatim pseudocode — read fresh this session, an
extra, unplanned but directly relevant find): computes MN(A) for a final corner A=(a<>l,b)
via the same Bezout construction, but re-uses the loop variable name `k` for both the
original k and k/e_k (line 11: "k <- k/e"), and line 19's increment tuple is printed as
"(k*Delta^(1), k*Delta^(1))" — almost certainly an OCR/typo for
(k*Delta^(1), k*Delta^(2)) (Delta^(2) appears nowhere in the printed generator otherwise,
which cannot be right dimensionally). A literal line-by-line transcription of this pseudocode
(`impl1_alg9_literal.py`) reproduces every k=1 row (21 of 24, INCLUDING the decisive G16 row
F1) exactly, but disagrees with the printed table on the three k=2 rows (F4, F6, F11) — see
FIRST GAP. The independent Prop-3.2-based construction and the brute-force solver of (3.17)
(neither of which depends on the ambiguous pseudocode lines) agree with the printed table on
ALL 24 rows, including F4/F6/F11 (see quotes.md and compare_all.py output).

## Section 5 table (p.24-25, transcribed into `table_data.py`, quoted verbatim in quotes.md)
"Applying Algorithm 8 with M=35 we obtain the admissible complete chains ... 14 admissible
complete chains of length 1 and 2 admissible complete chains of length 2." Two tables follow:
17 length-1 families F1-F17, 7 length-2 families F18-F24. Only F1 has v1,1(A0)=4+12=16.
