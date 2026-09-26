# Common-source coefficient bridge for the two m=9 valuations

25 September 2026. **SOURCE-LEVEL NARROWING.** For an actual exact-J source, the
two boundary initial forms of each irreducible factor are computed from one
common Laurent coefficient table. This gives the precise cross-chart data that
a factorwise argument must control. The reviewed inputs do not bound that table
for an actual factor of the Keller pullback, so this result selects no factor
pair or root partition.

## Source and carrier

Fix one unchanged source pair (P,Q\in\mathbb C[x,y]) with
\(dP\wedge dQ=dx\wedge dy\), and put
\[
 G(P,Q)=Q^2-P(P+1)^2=c\prod_{a=1}^N h_a,
\]
where the (h_a\) are pairwise nonassociate irreducibles in the original
source ring. The reviewed exact-J lemma makes this factorization squarefree.
Use the literal m=9 charts
\[
 t=xy,\quad D=x^3y^2,\quad x=D/t^2,\quad y=t^3/D,
 \quad D_0=1+t^2w_0,\quad D_1=1+t+t^2w_1.
\]
The fixed boundary restrictions are
\[
 G_0(w_0)=-\tfrac7{16}w_0^2(8w_0^2+1),\qquad
 G_1(w_1)=-\tfrac1{16}(56w_1^4+119w_1^2+64),
\]
so both chart orders of the full product are zero.

## One factor, one coefficient table

For any (h\in\mathbb C[x,y]), define the finite Laurent polynomial
\[
 \Phi_h(t,D)=h(D/t^2,t^3/D).
\]
Expanding at (D=1+s) gives a well-defined formal series
\[
 \Phi_h(t,1+s)=\sum_{r\in\mathbb Z,\,\ell\ge0}
                  c_{r\ell}(h)t^r s^\ell.
\]
For the first chart, distinct powers of (w_0) cannot cancel, hence
\[
 \nu_0(h)=\min_{c_{r\ell}\ne0}(r+2\ell),\qquad
 H_0(h;w_0)=\sum_{r+2\ell=\nu_0(h)}c_{r\ell}(h)w_0^\ell.
\]
For the second chart, substitution (s=t+t^2w_1) gives
\[
 \Phi_h(t,D_1)=\sum_{N\in\mathbb Z}t^N L_N(h;w_1),\qquad
 L_N(h;w)=\sum_{r+\ell+k=N}c_{r\ell}(h)\binom{\ell}{k}w^k,
\]
where (0\le k\le\ell). Thus
\[
 \nu_1(h)=\min\{N:L_N(h;w)\not\equiv0\},\qquad
 H_1(h;w_1)=L_{\nu_1(h)}(h;w_1).
\]
The possible cancellations among different ((r,\ell)) terms are included in
this formula; replacing \(\nu_1\) by \(\min(r+\ell)\) is not valid.

Applied to the actual factors (h_a), exact-J squarefreeness and the two
nonzero boundary restrictions yield the simultaneous identities
\[
 \sum_a\nu_i(h_a)=0,\qquad c\prod_a H_i(h_a;w_i)=G_i(w_i)
 \quad(i=0,1).
\]
For a selected factor and its full cofactor
\(C_a=c\prod_{b\ne a}h_b\), these sharpen to
\[
 \nu_i(C_a)=-\nu_i(h_a),\qquad
 H_i(h_a;w_i)H_i(C_a;w_i)=G_i(w_i)\quad(i=0,1).
\]
This is a source-valid paired statement: both columns use the same (h_a) and
the same complementary product, with signed orders and units retained.

## Limit of the current bridge

The common-table formula alone supplies no ordering between the two signed
orders for source polynomials. For example, the irreducible source polynomials
\(D-1=x^3y^2-1\) and (D-1-t=x^3y^2-xy-1\) have respectively
\[
 (\nu_0,\nu_1)=(2,1)\quad\text{and}\quad(1,2),
\]
as direct substitution shows. These are source-ring controls only: neither is
claimed to be a factor of this (G(P,Q)) for an exact-J pair. They refute only
an unconditioned monotonicity claim based on the shared source ring.

The exact-J input establishes squarefreeness, while the frozen boundary data
establish the two product factorizations above. Neither input controls the
coefficient tables (c_{r\ell}(h_a)) of an actual irreducible factor well
enough to pair a factor of (G_0) with a factor of (G_1), assign the double
root at (w_0=0), or restrict the seven-root partition. The first missing
bridge is a source-specific theorem on those tables derived from the full
exact-J equations or the complete same-source normalizer divisor. No
actual-source exclusion follows here.
