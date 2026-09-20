# E continuation: finite multiplication escape

20 September 2026. **AUTHOR-DERIVATION; independent Luna review pending.**
This note records a bounded consequence of the reviewed finite-pole lattice.
It does not claim E or JC2 closure and does not extend the reviewed E15
Hamiltonian-stability scope.

## 1. Setup and failed closure

Let (k=\mathbf C(P)), let (q=Q), and let (T=k[X]/(\Delta)) be the
generic finite normalization algebra, with degree (d). Let

\[
W=\{r\in T:\tau(r)=\tau(Tr)=0\}
\]

be the finite-residue subspace used by the bounded filtered module. For a
bounded witness (f\in M_F), write (r=\rho(f)\in W). Since (Q) is an
actual polynomial and the reviewed stable lattice is an (A)-module,

\[
Q^n f\in B\cap\mathfrak M,
\qquad \rho(Q^nf)=T^nr. \tag{1}
\]

The tempting claim that multiplication preserves (W) is false: (W) has
no nonzero (T)-submodule. If (Tr\subset W), then
\(\tau(vr)=0\) for every (v\in T); nondegeneracy of the etale trace
pairing gives (r=0).

## 2. Finite escape theorem

**Theorem (author).** If (r=\rho(f)\ne0), then some (1\le n\le d-2)
has no decomposition

\[
Q^nf=g+D_Qa,
\qquad g\in\mathcal F,
\]

even with arbitrary rational (a) on the complete generic curve.

**Proof.** Put (m_j=\tau(T^jr)). We have (m_0=m_1=0). Since
\(1,T,\ldots,T^{d-1}\) is a basis and the trace pairing is nondegenerate,
some (m_j\ne0), with (2\le j\le d-1). Choose the least such (j) and
set (n=j-1). Then \(T^nr\notin W\). Equation (1) preserves the
individual finite residues before aggregation. On the other hand
\((D_Qa)\,dq=da\) has zero residue at every point. Any displayed
decomposition would therefore imply \(\rho(g)=T^nr\in W\), a contradiction.
\(\square\)

This separates literal polynomial multiplication from bounded infinity
behavior. It also applies to persistent connection-flat vectors: flatness
does not make their multiplication orbit bounded.

## 3. Controls

For the reviewed quartic control, (f=-x^{12}y^3) has
\(m_0=m_1=m_2=0) and (m_3=1/9); the theorem detects escape at (n=2).
Here (Q^2f) is still polynomial, while its valuation at the (q)-pole is
below the required infinity threshold. Separately, (t^{13}f\notin\mathbf C[x,y]),
so affine multiplication alone is also insufficient.

An independent non-Keller control has complete polynomial multiplication but
fails Keller differentiation:

\[
q=y+xy^2,\quad h(q)=q^6+q,\quad t=x+h(q),\quad f=y,
\]

with (J(t,q)=1+2xy) and (D_0f=-y^2/(1+2xy)). Its source trace has a
nonzero missing-value residue, so the multiplication orbit cannot supply the
missing Keller implication. This is not a Keller counterexample.

All residue fields, missing points, (Q)-poles, zeros of the discriminant,
and scalar-blind (r=0) strata remain explicit exceptions. The E15
constant-residue, no-regular-direction, both-polar, intersection, and full
infinity sectors are not silently promoted.

## 4. First unsupported implication

For the canonical witness (f_*), the remaining source-global equation is

\[
\boxed{
\sum_{j=2}^{d-1}\gamma_j(P)\,\tau\!\left(T^j\rho(f_*)\right)=0,
}
\]

where (c=-\Delta_P/\Delta_T=\sum_j\gamma_j(P)T^j). Polynomiality and
finite multiplication force higher moments, but do not prove this weighted
moment cancellation.

## 5. Finite Luna checks

1. Recompute the quartic moments (m_0=m_1=m_2=0,m_3=1/9).
2. Verify that (Q^2f) is polynomial while its infinity valuation violates
the bounded threshold.
3. Recheck the non-Keller control's derivative pole and source residues.
4. Check the trace-pairing argument, including residue fields and (d\le2).

**Verdict: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**
