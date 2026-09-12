# Keller-kernel vertical-pole criterion

12 September 2026. REPAIR / AUTHOR-PROOF exact conditional statement; this
note is deliberately disjoint from the complete-tail obstruction note. The
original unrestricted JC2 remains OPEN. No Magnus branch or plane Keller
counterexample is constructed here.

## 1. Audited bridge

Let

\[
 R=\mathbb C[x,y],\qquad L=\operatorname{Frac}(R),
\]

and let \(P,Q\in R\) satisfy

\[
 J(P,Q)=P_xQ_y-P_yQ_x=\kappa\in\mathbb C^*.
\]

For \(T\in L\), suppose only that

\[
 J(P,T)=\lambda\in\mathbb C.                                      \tag{1}
\]

The current Keller-kernel note uses the special case
\(\lambda=\kappa\) and then invokes affine regularity. The valid stronger
statement below identifies the entire affine polar divisor, and shows that
global affine regularity is more than is needed.

## 2. Exact kernel and pole theorem

Define

\[
 \delta_P=P_x\partial_y-P_y\partial_x.
\]

Then

\[
 \boxed{T=\frac{\lambda}{\kappa}Q+h(P)\quad\text{for a unique }h\in\mathbb C(P).} \tag{2}
\]

Moreover, write \(h=a/b\) with \(a,b\in\mathbb C[t]\) coprime and take
\(b\) monic. If \(c\) is a root of \(b\) of multiplicity \(m_c\), then for
every irreducible \(F\in R\) dividing \(P-c\),

\[
 v_F(T)=-m_c.                                                     \tag{3}
\]

For every irreducible \(F\) not dividing \(b(P)\), \(v_F(T)\geq0\). Hence
the complete affine polar divisor is exactly

\[
 \operatorname{Pole}_{\mathbb A^2}(T)
   =\sum_{c\,:\,b(c)=0}m_c\,\operatorname{div}(P-c).             \tag{4}
\]

There is no horizontal affine pole. In particular, the following are
equivalent:

\[
 T\in R
 \iff h\in\mathbb C[t]
 \iff \operatorname{Pole}_{\mathbb A^2}(T)=0.                    \tag{5}
\]

The exact weaker hypothesis needed for the polynomial conclusion is just

\[
 v_F(T)\geq0\quad\text{for every }F\mid P-c
 \text{ and every }c\in\mathbb C,                               \tag{6}
\]

or, equivalently, regularity at one point on each irreducible component of
each nonempty fibre \(P=c\). For the latter formulation, a pole along \(F\)
is present at every point of that irreducible component, so componentwise
regularity rules out every denominator root \(c\).

## 3. Proof, including the first premise

The relative algebraic closure of \(\mathbb C(P)\) in \(L\) is
\(\mathbb C(P)\). This is the noncompositeness lemma for a plane Keller
coordinate. One detail matters in its proof: although the containment of the
integral closure in \(R\) is valid, its justification is the Krull
height-one valuation criterion, not merely the definition of normality,
since the integrality is initially only over \(\mathbb C[P]\). If \(K'\) were
a strict finite relative algebraic
extension and \(g\in K'\) were integral over \(\mathbb C[P]\), then a monic
equation for \(g\), at any height-one valuation \(v_F\) of \(R\), rules out
\(v_F(g)<0\): the term \(g^n\) would have strictly smaller valuation than
every lower power with coefficient in \(\mathbb C[P]\). Since \(R\) is
normal, \(g\in R\). Thus the integral closure of \(\mathbb C[P]\) in \(K'\)
is contained in \(R\). Its affine curve is unirational, hence an affine line
by Lüroth and the unit calculation; thus

\[
 P=p(P')
\]

with \(\deg p=[K':\mathbb C(P)]>1\). But then

\[
 \kappa=J(P,Q)=p'(P')J(P',Q),                                    \tag{7}
\]

so the nonconstant factor \(p'(P')\) would be a unit of \(R\), impossible.
Therefore the relative algebraic closure is the base field.

On the generic curve of \(P\), \(\delta_P\) is a nonzero
\(\mathbb C(P)\)-derivation because \(\delta_P(Q)=\kappa\). In a
characteristic-zero one-variable function field, the kernel of a nonzero
base-field derivation is algebraic over the base field. The preceding
relative-closure result gives

\[
 \ker_L(\delta_P)=\mathbb C(P).                                  \tag{8}
\]

Equation (1) and \(\delta_P(Q)=\kappa\) now give

\[
 \delta_P\!\left(T-\frac{\lambda}{\kappa}Q\right)=0,
\]

which proves (2), including uniqueness. This argument uses only the
Keller-specific relative-closure input; it does not assume the Jacobian
conjecture or polynomiality of \(T\).

It remains to compute poles. Since \(J(P,Q)=\kappa\), \(dP\) has no
zero on \(\mathbb A^2\); consequently every \(P-c\) is reduced. If \(F\mid
P-c\), then \(v_F(P-c)=1\). For \(c\) a root of \(b\) of multiplicity
\(m_c\), the reduced fraction \(a/b\) has

\[
 v_F(h(P))=-m_c.

\]

The numerator of

\[
 \frac{\lambda}{\kappa}Q+\frac{a(P)}{b(P)}
\]

is congruent to \(a(c)\ne0\) modulo \(F\), so no cancellation with \(F\)
occurs. This proves (3) and (4). Away from \(b(P)=0\), both summands are
regular, proving the remaining assertions.

## 4. What this repairs and what it does not

The first invalid shortcut is not the denominator calculation. It is the
unqualified transfer from a selected formal/Kummer tail to an element of
\(L\). Once \(T\in L\) is established, the Keller identity with any constant
Jacobian has the exact form (2), and only the vertical pole test (6) is
needed. Calling the premise merely “affine regularity” obscures that it can
be checked on the \(P\)-fibres and that the polar divisor is forced to be
vertical.

This repair still leaves the real frontier gap:

\[
 B+S_-\in\operatorname{Frac}(\mathbb C[x,y])
 \quad\text{and its }P\text{-vertical pole tests}.                \tag{9}
\]

Endpoint Laurent regularity on one Kummer sheet, source covariance, or
finite polynomial-part data does not establish (9). The auxiliary Kummer
controls in the companion obstruction note remain valid and are not
silently promoted to this theorem.

## 5. Scope, falsifier, and non-claims

**Scope.** This is a conditional theorem for a genuine polynomial Keller
pair and a rational \(T\) in the original plane fraction field. It includes
\(\lambda=0\) and does not require \(T\) itself to be polynomial.

**Falsifier.** An actual \(P,Q,T\in L\) satisfying (1) for which either the
kernel representation (2) fails or a reduced denominator of \(h(P)\) does
not produce exactly the valuations (3) would falsify the statement. A
formal/Kummer element outside \(L\) is not a falsifier because \(T\in L\) is
an explicit hypothesis.

**Non-claims.** The theorem does not prove that a Magnus complete tail lies
in \(L\), does not annihilate source or Kummer characters, does not handle
singular auxiliary curves by smooth Picard rigidity, and does not produce a
polynomial inverse or settle unrestricted JC2.
