# Generic cubic-fiber end budget for the actual source

## Source-level setup

Use the unchanged Keller map \(F:\mathbb A^2\to\mathbb A^2\), its complete
nonproper-value set \(D\), and the target pencil \(H=c\) from the frozen
\(m=9\) frame. For generic \(c\notin\{0,-\kappa\}\), the projective closure
\(\bar E_c\) of \(E_c=(H=c)\) is a smooth elliptic cubic with one point at
infinity. Write \(s_c=|D\cap E_c|\), taking \(c\) generic so these are
ordinary distinct intersections and avoiding constant-\(H\) components of
\(D\).

The actual source restriction
\[
 X_c=F^{-1}(E_c\setminus D)\longrightarrow E_c\setminus D
\]
is finite étale of degree \(\mu\). By definition of the complete nonproper
set \(D\), the restriction over \(\mathbb A^2\setminus D\) is proper;
the Keller condition makes it quasi-finite and étale, hence finite étale.
Its restriction to \(E_c\setminus D\) therefore has the same degree \(\mu\).
Let
\(\bar C_{c,j}\to\bar E_c\) be the normalized projective completions of
all components of this cover, and put
\[
 G_c=\sum_j g(\bar C_{c,j}),\quad n_c=\#\{j\},\quad
 r_c=\sum_j\#(\bar C_{c,j}\setminus X_c).
\]
The ends counted by \(r_c\) include every point over \(D\cap E_c\) and over
target infinity, including retained points removed in forming \(X_c\) and
all missing or exceptional branches in the full source completion.

Since \(\chi(E_c\setminus D)=-(1+s_c)\), multiplicativity for the finite
étale cover gives the exact end identity
\[
 \boxed{\mu(1+s_c)=2G_c+r_c-2n_c.} \tag{1}
\]
This is an actual-source projective-fiber identity. It does not assume a
single connected source fiber or discard any ends.

## The complete \(\Gamma_3\) contribution

In this frame \(H|_{\Gamma_3}\) has degree four:
\(H\circ\nu_3=(7/16)z^2(8z^2+1)\). Thus a generic \(E_c\) meets
\(\Gamma_3\) in four points. For each such point \(p\), let \(n_p\) count
all points in the normalized source fiber above it. Choose generic \(c\) so
each of its four intersection points \(p\) avoids the finite branch-value
set of every induced residue map \(q_w:\widetilde w\to\widetilde\Gamma_3\).
There are finitely many primes \(w\mid v_3\), so this is a generic choice.
Every prime
\(w\) of the finite normalizer above \(\Gamma_3\), retained or missing,
then contributes \(\delta_w\) distinct points; transverse curve ramification
at each is \(\epsilon_w\). Hence, with the complete prime list,
\[
 \sum_{\xi\mapsto p}e_\xi
   =\sum_{w\mid v_3}\epsilon_w\delta_w=\mu,
 \qquad n_p=\sum_{w\mid v_3}\delta_w.
\]
The four \(\Gamma_3\)-points contribute exactly
\[
 \sum_{p\in E_c\cap\Gamma_3}(\mu-n_p)
 =4\sum_{w\mid v_3}(\epsilon_w-1)\delta_w
 =4\bigl(\mu-\sum_{w\mid v_3}\delta_w\bigr)             \tag{2}
\]
to the ramification sum for the compactified curve cover. This keeps every
residue degree and every prime. If both distinct conditional marked
degree-three primes are admitted, they contribute at least
\(4\cdot 2\cdot 3\cdot(4-1)=72\) to (2);
this is a lower cost and supplies no upper bound.

## Why the end budget does not give a ceiling

Equation (1) has no bounded right side in the frozen data. The projective
genera \(G_c\), all other punctures over the remaining components of \(D\),
and the ends over target infinity are not bounded by the local \(m=9\) chart.
The number \(s_c\) also includes intersections with every other nonvertical
component of the complete \(D\), whose restrictions to the pencil are not
listed. Formula (2) alone only identifies one summand in this full end
accounting; it cannot replace the other horizontal components or infinity
terms.

Equivalently, if \(A=\phi^*\mathcal O_{\mathbb P^2}(1)\) for the actual
resolved projective map \(\phi:S\to\mathbb P^2\), the global projection
formula is
\[
 A^2=\mu,\qquad
 A\cdot\phi^*\bar\Gamma_3=3\mu
 =\sum_{w\mid v_3}\epsilon_w(A\cdot C_w)
   +\sum_{V\mapsto p}m_V(A\cdot V)
 =3\sum_{w\mid v_3}\epsilon_w\delta_w.
\]
Here \(C_w\) are all horizontal prime components and \(V\) are components
contracted to points; \(A\cdot V=0\), so their terms are retained and vanish
by projection formula. This is the projective intersection form of the same
DVR equality, not an independent capacity estimate. The \(m=9\) chart does
not bound \(A^2\) or the class of the generic source fiber.

A bounded ceiling would therefore require an independent source-wide bound
on the genus/end combination in (1), or equivalently a bound on the global
intersection class \(A^2\) together with the complete horizontal and
infinity divisor data. None is supplied by the pinned inputs. No
source-valid \(\mu<24\) inequality follows here; no source realization or
refutation is asserted.
