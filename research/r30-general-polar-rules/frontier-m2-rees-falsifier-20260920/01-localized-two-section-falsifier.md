# Localized two-section/Rees falsifier

**Status:** `INDEPENDENT-PASS-WITH-SCOPE`; localized control only.  Base
`origin/main@50cd171e`.  Astra supplied the construction; fresh Luna replay
checked the identities.  It is not a polynomial-plane Keller pair.

Let
\[
 S=\mathbf C[s,t],\quad u=s,\quad v=t^4+t^2+st,
 \quad \Delta=s+4t^3+2t.
\]
Then (S=\mathbf C[u,v][t]) is the degree-four finite normalization and
\(J_{s,t}(u,v)=\Delta\).  The removed divisor is (E=(\Delta)), and
\[
 B=S[\Delta^{-1}]=\mathbf C[x,x^{-1},y],
 \quad x=\Delta^{-1},\quad y=-\Delta^3t.
\]
Thus (dx\wedge dy=du\wedge dv), but (B^\times=\mathbf C^\times x^{\mathbf Z}).

The target discriminant (up to a scalar sign) is
\[
 d=-27u^4-144u^2v-4u^2-256v^3-128v^2-16v,
\]
and its pullback is
\[
 d=-\Delta^2c,\qquad
 c=27s^2+40st^3+36st+16t^6+32t^4+20t^2+4.
\]
The restriction (c|_E=4(2t^2+1)(6t^2+1)^2) gives an ordinary node at
\(t^2=-1/2\) and cusp points at (t^2=-1/6\); these multiplicities are retained.
Since \(\gcd(\Delta,c)=1\), for \(J_k=S\cap d^kB\),
\[
 J_k=(c^k).
\]
For (k\ge1), (a_k=d^kx=\Delta^{2k-1}c^k) and
\(b_k=d^ky=-\Delta^{2k+3}c^kt) lie in (J_k), generate
\(B=S[a_k/d^k,b_k/d^k]), and satisfy
\[
 d\,da_k\wedge db_k-kb_k\,da_k\wedge dd+ka_k\,db_k\wedge dd
 =d^{2k+1}dP\wedge dQ.
\]
The retained Rees algebra is (S[cT]), and the two-section graph ideal is
\((a_1,b_1,d)=(\Delta c)); its blowup is trivial although the node and
missing divisor remain.

**What this proves.** Rees finite generation, two-section generation, the
logarithmic volume identity, and a retained/missing node do not by themselves
produce a branch selector or contradiction.

**Exact nonclaim / first unsupported bridge.** The construction is a Laurent
cylinder with a nonconstant unit and rational target coordinates, not
\(\mathbf C[x,y]\) with polynomial (P,Q\).  The missing bridge is
\[
 \text{complete two-section data}+B\simeq\mathbf C[x,y]
 \Longrightarrow B=S_h\text{ for a principal open of the finite normalizer}.
\]
No JC2 counterexample or polynomial Keller conclusion follows.

## Luna replay

Fresh Luna checks agree on the finite-normalizer presentation, discriminant
factorization, node/cusp strata, \(J_k=(c^k)\), section generation and the
two-form identity.  The only invalid reading was replacing \(\Delta^{-1}\) by
\(s^{-1}\); after correction the localized falsifier is exact.  The
polynomial-plane unit restriction remains the untested global bridge.
