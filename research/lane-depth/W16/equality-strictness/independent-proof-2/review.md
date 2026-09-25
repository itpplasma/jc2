# Independent review 2: W16 equality strictness

Status: **PASS WITH EXACT SCOPE**

Reviewed the frozen candidate `research/controller-20260925/w16-equality-strictness/candidate.md` at SHA-256 `bc684b0404a95068a39320fdd4724ab635b2dbd1173ad7e97c2109c583c54382`, with base `d8e6952f4591741faedeaf6854de2a6246be9545`. The exact W16 capsule is `docs/queue/w16.yaml`, package `equality-strictness`, job `independent-proof`; the live target is unrestricted JC2 in `docs/target.md`.

## Scope of the accepted argument

For a fixed pair (P,Q\in\mathbb C[s,t]) with (J(P,Q)=\kappa\in\mathbb C^*\), and the candidate's hypotheses

\[
\deg_tP=dh,\quad \deg_tQ=dk,\quad d\ge1,\ h,k\ge2,\ \gcd(h,k)=1,
\]
\[
[t^{dh}]P=\alpha r^h,\quad [t^{dk}]Q=\beta r^k
\]
with nonzero constants \(\alpha,\beta\) and any nonzero \(r\in\mathbb C[s]\), the equality \(\deg_t(Q^h-\lambda P^k)=d(hk-h-k)+1\), where \(\lambda=\beta^h/\alpha^k\), is impossible.

This does not admit any source/chart, establish the candidate's leading-coefficient hypotheses for arbitrary JC pairs, close either W16 graph node, or prove unrestricted JC2.

## Independent reconstruction

Set (z=t^{-1}), (p=dh), (q=dk), (L=hk-h-k), (w=dL+1), and (N=p+q-1). Write (P=t^pA), (Q=t^qB), and (Q^h-\lambda P^k=t^wG). Equality gives (B^h-\lambda A^k=z^NG). With (X=B^h/(\lambda A^k)), the logarithmic derivative is

\[
D:=kA_zB-hAB_z=-AB(\log X)_z.
\]
The first nonzero term is
\(-N a_0\gamma/b_0^{h-1}\,z^{N-1}\), where (a_0=\alpha r^h\), (b_0=\beta r^k\), and \(\gamma=G(s,0)\ne0\). Since \(\deg_zD\le p+q-1=N\), and its (z^N) coefficient is \((kp-hq)a_0b_0=0\), this yields the polynomial identity (D=\Delta z^{N-1}) with
\[
\Delta=-N a_0\gamma/b_0^{h-1}\ne0.
\]
No division by a factor of (r) is needed to establish polynomiality: (D) is polynomial and the equality identifies its coefficient \(\Delta\in\mathbb C[s]\).

For (E=A_s(qB-zB_z)-(pA-zA_z)B_s), the full Jacobian gives (E=\kappa z^N). Also (J(P,Q^h-\lambda P^k)=h\kappa Q^{h-1}). Comparing its top (t)-coefficient gives
\[
w r'\gamma-d r\gamma'=(\kappa\beta^{h-1}/\alpha)r^{L+1}.
\]
Substituting \(\gamma=-\beta^{h-1}\Delta r^L/(N\alpha)\) and using (w-dL=1) gives exactly
\[
d r\Delta'-r'\Delta=N\kappa r.
\]
If \(\Delta\) were constant, this would force a polynomial (r\ne0) to satisfy a nonzero constant-coefficient equation (r'=c r) (or (0=c r)); neither has a nonzero polynomial solution. Thus \(\Delta\) is nonconstant and has a root (s_0\in\mathbb C).

At (s_0), (D=0). If (A_0,B_0\ne0), then (A_0^k/B_0^h) is constant in \(\mathbb C(z)\); coprimality gives (A_0=aR^h), (B_0=bR^k) with (R\in\mathbb C[z]), (a,b\ne0). A nonzero root \(\rho\) of (R) would give (E(s_0,\rho)=0), since both specialized polynomials and both (z)-derivatives vanish there, contrary to (E(s_0,\rho)=\kappa\rho^N\ne0). Hence (R=c z^m), including (m=0), with (0\le m\le d). Consequently (P(s_0,t)) and (Q(s_0,t)) are either both constant ((m=d)) or powers of (t) of exponents at least two. Their (t)-derivatives at zero both vanish, contradicting (J(P,Q)=\kappa\). This directly covers the constant-(r) possibility; it does not presume (r(s_0)=0).

If (A_0=B_0=0), both (P,Q) are divisible by (s-s_0), so their Jacobian vanishes on that fibre.

If (A_0=0), (B_0\ne0), then (P_sQ_t=\kappa) on the fibre. Both are nonzero constants in (t); write (Q(s_0,t)=ct+e), (P_s(s_0,t)=\kappa/c). Thus (A_s=(\kappa/c)z^p), (B_0=z^{q-1}(c+ez)). Differentiating the full identity (D=\Delta z^{N-1}) in (s) gives (D_s(s_0,z)=h\kappa z^{N-1}), hence \(\Delta'(s_0)=h\kappa\). Here (r(s_0)=0); if its multiplicity is (m\ge1), the lowest (s-s_0) coefficient in (3) forces (h(d-m)=N), impossible since (N-h(d-m)=dk+hm-1>0).

If (B_0=0), (A_0\ne0), the same calculation with (P(s_0,t)=ct+e), (Q_s(s_0,t)=-\kappa/c), gives \(\Delta'(s_0)=k\kappa\), and (3) forces (k(d-m)=N), impossible since (N-k(d-m)=dh+km-1>0). The four cases exhaust the special fibre.

The signs and powers above were checked directly from the definitions. I ran `python3 research/controller-20260925/w16-equality-strictness/check_candidate.py`; it reports 48 exact algebra/control checks passed. This is a consistency check, not the basis of the universal proof.
