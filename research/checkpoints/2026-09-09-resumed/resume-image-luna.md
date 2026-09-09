# Resume-image producer audit

Date: 2026-09-09. Base input: `dacbdb9afbfd50d4a3dd06826511346fd42c5131`.
Scope: actual original plane Keller map, with the same finite normalization and
the whole nonproper-value curve. This note is an author-level production audit,
not an independent review and not a JC2 proof.

## Candidate producer

Write the distinct nonproper image curves as $D_i$, with normalizations

\[
 \eta_i:\mathbb A^1_{t_i}\longrightarrow D_i,
\]

and let $E_j\simeq\mathbb A^1_{w_j}$ be every boundary component mapping to
$D_i$, with $t_i=\psi_j(w_j)$, degree $f_j$, and divisorial index $e_j$.
The pointwise conservation formula is

\[
 \#F^{-1}(v)=\mu-\sum_i m_i r_i(v)-B_v,
 \qquad m_i=\sum_{j:D_j=D_i}e_jf_j .
\]

If $D_i$ has a normalization collision, then $r_i(v)\geq2$. Therefore a
collision immediately contradicts the formula only when the complete
contribution of that image is already too large (for example $m_i>\mu/2$).
For all other weights the formula leaves room for retained source points and,
at intersections with another $D_a$, for the other terms
$m_a r_a(v)$. The formula itself gives no all-monodromy contradiction.

The proposed direct finish would therefore need one of the following new
facts, proved for the actual $F$:

1. some $D_i$ is embedded, so $D_i\simeq\mathbb A^1$, contradicting the
   no-affine-line-component theorem; or
2. every allowed self-identification or cross-component collision violates the
   same finite fiber formula after adding a proved lower bound on the retained
   contribution.

Neither implication follows from the currently proved identities.

## Exact retained-component intersection calculation

Let $d=\prod_i d_i$ be the reduced equation of the complete nonproper curve,
let $H_i\in\mathbb C[t_i]$ be the full target conductor on $D_i$, and set

\[
 h_j(w_j)=H_i(\psi_j(w_j))/\psi_j'(w_j).
\]

The actual companion $C\subset X$, obtained from

\[
 \operatorname{div}_X d(P,Q)-\sum_j e_jE_j,
\]

has

\[
 I_C\mathcal O_{E_j}=(h_j),\qquad
 \operatorname{length}(E_j\cap C)=f_j(\deg H_i-1)+1.
\]

For $e_j=1,2$, $f_j=1$, this is the full conductor length on every
repeated component. Since Chau's line-component theorem excludes
$D_i\simeq\mathbb A^1$, one has $\deg H_i\geq1$, so every boundary
component meets the retained companion scheme. This is a genuine same-map
gluing restriction, but it is not a contradiction: the meeting points lie on
the boundary closure of the retained curve, and the retained curve is allowed
to be tangent there.

A prospective sheet-capacity estimate would compare

\[
 \sum_{j:D_j=D_i}\bigl(f_j(\deg H_i-1)+1\bigr)
 \quad\text{with}
 \quad (\mu-m_i)\deg H_i.
\]

No such estimate is valid. The left side is an intersection *length*, not a
count of distinct retained sheets. In the exact smooth fold model

\[
 (z,w)\longmapsto\left(z,zw-w^{m+1}/(m+1)\right),
 \qquad E=(z=w^m),
\]

the index is $e=2$, the sheet correction is only $m-1$, while the retained
companion has $m-1$ branches each with contact $m$, hence total contact
$m(m-1)$. The contact can grow without changing the relevant generic sheet
count. The conductor note records this exact model and its residual-root check.
Thus finite-fiber gluing plus conductor lengths cannot produce the missing
global inequality unless a new transversality or pole bound is proved for the
same original map.

The projective completion does not repair this. For the completed boundary line
the actual logarithmic residue and Hamiltonian satisfy

\[
 \operatorname{div}(\rho_j)=-\operatorname{div}_0(h_j)+(N_j-2)[\infty],
 \qquad
 \operatorname{div}(V_d|_{\widehat E_j})
 =\operatorname{div}_0(h_j)+(2-N_j)[\infty],
\]

where $N_j=\deg h_j$. The positive finite zero divisor is exactly balanced by
the allowed pole at infinity. Canonical degree, class-group relations, and the
finite Frobenius algebra therefore repeat an identity already accounted for;
they do not force $N_j=0$.

## Affine-line collision calibration

Any two distinct source points $p\ne q$ with $F(p)=F(q)$ lie on an affine
source line $L\simeq\mathbb A^1$. The restriction $F|_L$ is a polynomial
immersion because $JF$ is invertible, but an immersion need not be an
embedding. The explicit curve

\[
 \gamma(s)=(s^2-1,s^3-s)
\]

has $\gamma(1)=\gamma(-1)=(0,0)$ and

\[
 \gamma'(s)=(2s,3s^2-1),
\]

whose two coordinates have no common zero. Thus first-order Bézout gives a
polynomial transverse normal with determinant one along the line; injectivity
cannot be inferred from the Keller tangent condition.

There is also no finite-jet obstruction to extending this collision. In source
coordinates $(t,s)$, put

\[
 P=s^2-1-t,
 \qquad Q=s^3-s-\tfrac32st.
\]

Then

\[
 \det\frac{\partial(P,Q)}{\partial(t,s)}=1+\tfrac32t,
 \qquad (P,Q)|_{t=0}=\gamma(s).
\]

After the formal reparameterization $t=h(T)$ defined by

\[
 h+\tfrac34h^2=T,
 \qquad
 h(T)=\frac{-2+2\sqrt{1+3T}}3,
\]

one has $h'(T)(1+\tfrac32h(T))=1$, so the resulting formal map has
Jacobian one and retains the collision on $T=0$. The series $h$ is not a
polynomial, so this is not a Keller counterexample; it proves that finite-jet
or first-order normal-completion arguments cannot exclude such a collision.
The unresolved issue is exact polynomial termination of the full transverse
extension, which is a materially stronger global-algebra problem.

## Literature adapters and precise status

* Chau, *Plane Jacobian conjecture for simple polynomials*, arXiv:0711.3894v2,
  Theorem 4, https://arxiv.org/abs/0711.3894 . Its hypotheses are a polynomial
  map $\mathbb C^2\to\mathbb C^2$ with nonzero constant Jacobian; it says an
  irreducible nonproper component isomorphic to a line forces singularities of
  the map. Applied here, $JF\in\mathbb C^*$, it excludes every embedded
  $D_i\simeq\mathbb A^1$. It does not force one such component to occur.
* Chau, *Non-proper value set and the Jacobian condition*, arXiv:math/0305088v1,
  https://arxiv.org/abs/math/0305088 . Under its displayed monic/degree-ratio
  adapter, the nonproper components have polynomial parametrizations and one
  point at infinity. This supports the $D_i^\nu=\mathbb A^1$ geometry but does
  not give embeddedness or a collision contradiction for arbitrary components.
* Jelonek, *A note on the Jacobian Conjecture*, arXiv:2011.03472v6,
  https://arxiv.org/abs/2011.03472 . Versions 4 and 5 are explicitly marked
  incorrect; only v6 is relevant. Its plane conclusion that the whole
  nonproper set cannot be a curve without self-intersections does not imply
  that each individual $D_i$ self-identifies, nor does it rule out smooth
  crossings between distinct components. No stronger adapter is available.

## Escalation

The first failed bridge is exact: from the actual conductor scheme and the
pointwise finite-fiber formula to a lower bound on *distinct retained sheets*
at all conductor/collision values. Scheme lengths can be concentrated by
tangency, and the missing degree is carried by the rational pole at infinity.
The affine-line route fails at the exact-polynomial-extension step: immersion,
Bézout normal completion, and every finite jet are compatible with a
self-intersecting image. A complete producer now requires a new global
algebraic or infinity inequality; asserting embeddedness or transverse gluing
would be an unsupported gap.
