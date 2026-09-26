# Independent audit: pointwise source-Jacobian ramification identity

24 September 2026. **VERDICT: PASS WITH SCOPE**
(`INDEPENDENT-PASS-WITH-SCOPE`).

## Freeze and scope

I audited `../result.md`, SHA-256
`c60f3eec09edbdf906c9e1948a9960e11456ba3587b09ae2c57ad632c7b27213`.
The candidate patch hash and all 15 frozen input digests match
`../freeze.json`.

Reviewed: the local identity
\[
e_b(q_B)(m_i(\alpha)-k_i(\alpha))=\rho_b+1-\beta_b,
\]
its divisorial coefficient consequence, the complete total-transform
accounting, smooth and singular branch scopes, the simple-root incidence
at the two coefficient-three primes, and the degree-three curve control.

## Local identity

Put $h=f_\alpha\circ\bar F=t^aU$ and $G=g_i\circ\bar F$. Along $B$,
$G|_B=\varphi_i\circ q_B$, so it is nonconstant and has order
$e m_i(\alpha)$ at $b$. The bracket is nonzero generically on the reduced
branch: at its smooth generic point, its Hamiltonian tangent derivation is
nonzero, and in characteristic zero it cannot annihilate the nonconstant
restriction of $g_i$. Thus its order along $B$ is zero. In the wedge
identity, the leading coefficient on the left is
$aU(0,v)\partial_vG(0,v)t^{a-1}$; comparison with $\Omega$ gives
$a-1=r_B$. After dividing by $t^{r_B}$ and restricting to $B$, the two
coefficient orders are $\beta_b+e m_i-1$ and $\rho_b+e k_i$.
Equating them proves (1), including for a singular selected branch. The
proof uses the actual-source restriction $G|_B=\varphi_i\circ q_B$.

The total-transform accounting is sound: $\beta_b$ is the intersection
of $B$ with the residual Cartier divisor after removing its $B$ coefficient,
so it includes every other component with its full coefficient. Equation
(4) likewise follows by restricting the complete zero divisor of
$g_i\circ\bar F$. Any later boundary blowups must retain their exceptional
components and coefficients; the local calculation remains valid on that
common refinement.

For a smooth branch, a transverse local coordinate gives
$k_i=m_i-1$. For a singular branch, (1) is proved with explicit polar
order $k_i$. The result does not identify $k_i-(m_i-1)$ with a branch
conductor; that would require a separate polar/conductor argument.

## Incidence consequence and control

At a simple root on $M_i$, SNC gives $I_b(B,M_i)=1$ and $\rho_b=2$.
Thus $e=3-\beta_b\le3$, while (4) gives $e=3+T_b\ge3$. Hence
$e=3$, $\beta_b=T_b=0$. No additional components in the residual
$f_\alpha$ or $g_i$ pullbacks contribute there. If
$3\nmid(m_i-k_i)$, (1) determines $e\bmod 3$ after multiplying by the
inverse of $m_i-k_i$; at the stated $M_i$ corner, $e\equiv0\pmod3$.

The degree-three curve control is compatible: its two index-three simple
root fibers can have $(\rho,\beta)=(2,0)$, while its unramified roots can
have $(0,0)$. Its total ramification is $4=2\cdot3-2$. It supplies no
actual source map $F$, Jacobian form $\Omega=dx\wedge dy$, completed
boundary prime $B$ from the finite normalizer, or actual boundary and
pullback-divisor incidences. It therefore gives no actual source values
of $\rho_b$ or $\beta_b$ and does not test realization of (1).

**CONDITIONAL SUFFIX THAT SURVIVES:** the pointwise identity and exact
simple-root $M_i$ incidence conclusion under the actual-source hypotheses.

**LIMIT:** no all-root incidence table, global triplicity, $m=9$ exclusion,
or JC2 conclusion follows.
