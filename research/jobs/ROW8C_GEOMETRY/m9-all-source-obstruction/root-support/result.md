# Same-factor restriction test for the m=9 source factorization

25 September 2026. **SCOPED NO-GO FROM CURRENT IDENTITIES.** Exact-J squarefreeness gives a joint indexing of the two signed boundary ledgers by the same source factors, but the reviewed inputs supply no relation that selects a paired restriction of an individual factor. The missing input is the actual global source factor (or a theorem controlling its paired initial forms from its complete normalizer divisor).

## Source factorization and exact signed initial terms

Fix one unchanged exact-Keller pair \(P,Q\in\mathbb C[x,y]\) and put
\[
G=Q^2-P(P+1)^2=c\prod_{j=1}^N h_j,
\]
with \(c\in\mathbb C^*\) and pairwise nonassociate irreducible \(h_j\in\mathbb C[x,y]\). By the reviewed exact-J argument, every \(h_j\) occurs once. Use the two actual substitutions
\[
x=D_i/t^2,\qquad y=t^3/D_i,
\quad D_0=1+t^2w_0,\quad D_1=1+t+t^2w_1,
\]
and their signed orders \(\nu_i\). Define the nonzero initial coefficient
\[
H_{i,j}(w_i):=[t^{\nu_i(h_j)}]
 h_j(D_i/t^2,t^3/D_i).
\]
The coefficient is taken in the Laurent expansion in \(t\), with \(w_i\) held generic. Since both full boundary restrictions of \(G\) have order zero, \(\sum_j\nu_i(h_j)=0\). Multiplying initial terms gives the exact, unit-preserving equations
\[
c\prod_j H_{0,j}(w_0)=-\frac7{16}w_0^2(8w_0^2+1),\qquad
c\prod_j H_{1,j}(w_1)=-\frac1{16}(56w_1^4+119w_1^2+64).
\]
Write \(G_i(w_i)\) for the displayed boundary restriction in chart \(i\). The first equation retains the order-two root at \(w_0=0\):
\[
\sum_j\operatorname{ord}_{w_0=0}H_{0,j}=2.
\]
These equations include signed source orders and the common scalar \(c\); replacing them by unsigned degree counts would lose information.

For any selected irreducible \(f=h_j\), set \(K=c\prod_{k\ne j}h_k\). Then for each chart separately,
\[
\nu_i(f)+\nu_i(K)=0,\qquad H_i(f)H_i(K)=G_i(w_i),
\]
where \(H_i(K)\) is the initial coefficient of the entire cofactor, including its signed order and scalar unit. This is the compatibility relation available for the requested \(G=fK\); it is columnwise and supplies no equation linking \(H_0(f),H_1(f),H_0(K),H_1(K)\).

## What follows, and what does not

The two displayed identities are the full immediate factorwise consequence of the currently reviewed exact-J, source-factorization, and boundary-restriction inputs. They give two factorizations of known boundary polynomials, indexed by one common list of source factors. They do not identify any particular pair \((H_{0,j},H_{1,j})\), constrain its two signed orders beyond the column sums, or determine how the double-root order two is assigned among the factors. Each \(H_{i,j}\) is indeed obtained from the same source polynomial \(h_j(x,y)\), but using that fact to relate the two initial forms requires information about the global polynomial factor \(h_j\), such as its weighted initial data and cancellations under both \(D_0-1\) and \(D_1-1\). The listed identities do not provide that information. Nor does squarefreeness provide it.

The boundary maps alone cannot fill this gap: independently factoring the two right-hand polynomials assigns boundary factors but does not prove that any assigned pair is the restriction of one irreducible source factor. That would be precisely the cross-chart assertion still to prove, so no such interpolation is used here.

## Precise missing input and scope

A new selector would need a source-valid statement controlling, for one actual irreducible component \(h_j=0\) of \(G(P,Q)=0\), its paired initial forms \(H_{0,j},H_{1,j}\), including their signed orders and the distribution of the \(w_0=0\) order. Suitable input would be an explicit global factor/normalizer correspondence with a complete divisor or a proved theorem deriving those paired initial forms from the original source ring and exact Keller identity. No such factor or normalizer datum is among the frozen reviewed inputs. Thus this packet proves neither existence of a factor pattern nor impossibility of one, and gives no new root-partition restriction or m=9/JC2 conclusion.
