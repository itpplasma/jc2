# JC2 vertical common-zero recursion: Luna checkpoint

Date: 2026-09-09. Frozen JC2 input: `dacbdb9afbfd50d4a3dd06826511346fd42c5131`.
This is a read-only research record. It does not modify `jc2/PLAN.md` and
does not claim an unrestricted solution.

## Scope

Keep the actual Keller pair in source coordinates (t,s), with (u=t-c):

\[
 P=\sum_{i=0}^{m}p_i(u)s^i,
 \qquad Q=\sum_{j=0}^{n}q_j(u)s^j,
 \qquad P_uQ_s-P_sQ_u=\kappa\in\mathbb C^*.
\]

The proposed producer assumes that the leading coefficients
\(a=p_m\) and \(b=q_n\) have a common zero (u=0), as occurs at a
candidate vertical boundary value. The goal was either to derive a
contradiction from all lower coefficient equations or to obtain a source
coordinate integral over the target ring. No source-coordinate integrality
was obtained in this checkpoint.

## Exact coefficient recursion

Equating the coefficient of (s^r) gives, for every (r\geq0),

\[
 C_r(u):=
 \sum_{i+j=r+1}\bigl(jp_i'(u)q_j(u)-i p_i(u)q_j'(u)\bigr)
 =\begin{cases}\kappa,&r=0,\\0,&r>0.\end{cases}
 \tag{VR}
\]

The top equation is

\[
 n a'b-mab'=0. \tag{VR-top}
\]

Let (d=(m,n)), (m=dm_0), and (n=dn_0). In the UFD
\(\mathbb C[u]\), valuation comparison in (VR-top) gives

\[
 a=\alpha h^{m_0},\qquad b=\beta h^{n_0},
 \qquad \alpha,\beta\in\mathbb C^*,\ h\in\mathbb C[u].
 \tag{VR-factor}
\]

Indeed, for every irreducible \(\pi\),
\(n_0v_\pi(a)=m_0v_\pi(b)\), and coprimality of (m_0,n_0) halves the
exponents as displayed. Thus a common zero is equivalent to (h(c)=0),
with
\(v_c(a)=m_0v_c(h)>0\) and \(v_c(b)=n_0v_c(h)>0\).

The next diagonal, which is the first lower-coefficient test, is

\[
 n p_{m-1}'b-(m-1)p_{m-1}b'
 +(n-1)a'q_{n-1}-ma q_{n-1}'=0. \tag{VR-1}
\]

More generally, the diagonal (r=m+n-1-k) couples all pairs
\((p_{m-i},q_{n-j})\) with (i+j=k). There is no triangular scalar
recurrence in one coefficient: already (VR-1) is one differential equation
for the two lower coefficients, and later diagonals add new unknown pairs.

## What restriction to (u=0) really proves

Set (P_0(s)=P(0,s)), (Q_0(s)=Q(0,s)),
\(P_1(s)=P_u(0,s)\), and \(Q_1(s)=Q_u(0,s)\). The (r=0) equation is

\[
 P_1Q_0'-P_0'Q_1=\kappa. \tag{VR-res}
\]

Hence \(\gcd(P_0',Q_0')=1\): the restricted polynomial curve is an
immersion. This does not imply that it is an embedded affine line. The
explicit curve

\[
 (P_0,Q_0)=(s^2-1,s^3-s)
\]

has \(\gcd(2s,3s^2-1)=1\) but identifies (s=1) and (s=-1). It also
passes the complete first transverse-jet test: taking
\(P_1=-1\), \(Q_1=-3s/2\) gives

\[
 P_1Q_0'-P_0'Q_1=1.
\]

This is only compatible first-order data, not a Keller pair. It proves that
the residue equation at the special fiber cannot supply embeddedness by
itself. Any argument using embeddedness must use the higher (u)-recursion
and the fact that the transverse extension is a finite polynomial in (u).

## Newton/valuation attempt and exact first gap

At a common zero, write locally
\(a=\alpha u^{m_0r}\,a_0(u)\) and
\(b=\beta u^{n_0r}\,b_0(u)\), with (a_0(0)b_0(0)\ne0). Substitution into
(VR-1) gives a valuation comparison between the two unknown lower
coefficients. If one term has strictly smaller valuation, its coefficient is
forced to satisfy a first-order proportionality equation; if the valuations
tie, the two lower coefficients can cancel. The next diagonal introduces
\(p_{m-2},q_{n-2}\), and so on. I found no invariant residue whose value is
forced to be nonzero at a finite diagonal. The common factor (h) in
(VR-factor) therefore remains compatible with every checked finite layer of
the Newton recursion.

The precise missing implication is:

\[
\boxed{\text{(VR) for a finite polynomial pair with }\kappa\ne0
\ \Longrightarrow\ h\in\mathbb C^*.}
\]

No proof of this implication was obtained for arbitrary (m,n). It is
strong enough to exclude the proposed common-zero vertical boundary, but
the present equations do not establish it. The alternate route

\[
\boxed{\exists\text{ a source coordinate }t\in A\text{ for every Keller pair}}
\]

was not produced either; it is logically prior to the verticality
localization (A[1/p(t)]=S[1/p(t)]) already proved in
`meta-audit-evidence/attack-jc2-defect-sol.md`.

## Scope control from the quadratic case

There is a genuine special-degree closure when one component is quadratic in
the fiber variable. For
\(Q=a(u)s^2+g(u)s+f(u)\), the coefficient of the highest power of (s)
in the Jacobian is
\(2a p_m'-m a'p_m=0\). A parity reduction followed by a valuation argument
and the final constant coefficient equation forces (a\in\mathbb C^*).
This proves that common leading zeros are impossible in that restricted
case; it does not generalize to arbitrary (m,n), where no quadratic parity
decomposition is available.

The external antecedent checked for this scope statement is Vered Moskowicz,
“A variation on Magnus' theorem and its generalizations,” arXiv:1810.08202v2
(24 October 2018), Theorem 2.7:
<https://arxiv.org/abs/1810.08202v2>. Its characteristic-zero hypotheses and
quadratic-leading adapter are the restricted ones just described. The
theorem was not used as an input to the unrestricted recursion, and no claim
is made that it resolves the present arbitrary-degree gap.

The local immersion and finite-normalization premises used here are the
project-local results in `jc2/docs/target.md` and
`meta-audit-evidence/attack-jc2-defect-sol.md`, both read at the frozen
commit above. No additional external theorem is used in the failed general
Newton step.

## Cycle output

**MODE / RESULT:** DISCOVER; lower-coefficient recursion derived, no
unrestricted closure.

**ESTABLISHED:** (VR), the UFD factorization (VR-factor), and the immersion
identity (VR-res).

**FIRST GAP:** proving that the finite recurrence forces (h) to be a unit;
equivalently, excluding a common zero of the two leading coefficients for
arbitrary (m,n). Restriction to (t=c) gives immersion only.

**SURVIVING SUFFIX:** if (h\in\mathbb C^*), the common-zero vertical
boundary candidate is removed; the earlier localization argument and its
conditional finite-etale consumer remain valid. The quadratic case is a
separate checked special class.

**NON-CLAIMS:** the immersed nonembedded curve above is not a Keller map; no
formal infinite solution or plane counterexample is asserted; no source
coordinate integral over (R) has been constructed.

**NEXT DISTINCT ACTION:** attack the coupled diagonal system (VR) with a
global termination invariant that uses finite (u)-support, or prove a new
source-coordinate-integrality theorem. A one-fiber residue or generic
embeddedness assertion is insufficient.
