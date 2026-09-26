# Target-infinity ledger for the norm of the source coordinate

25 September 2026. Scoped no-go for extracting a target-infinity or
same-source image-curve restriction from the reviewed norm/discriminant
divisor identities alone. The ledger retains the actual source inclusion,
every actual missing prime, and the retained zero component. It is not an
actual Keller source construction.

## Carrier and exact identities retained

Fix the literal carrier
\[
 R=\mathbb C[P,Q]\subset S=\mathbb C[x,y],\quad
 K_{\rm target}=\operatorname{Frac}(R),\quad
 K_{\rm source}=\operatorname{Frac}(S),
\]
and let \(A\) be the integral closure of this \(R\) in \(K_{\rm source}\),
with the reviewed open \(\operatorname{Spec}(S)\subset\operatorname{Spec}(A)\).
Keep the complete actual boundary \(M_i\), its actual \(q_i,e_i,f_i\), and
the retained divisor \(H=\overline{\{x=0\}}\). No Kummer chart field is used
for a norm.

The frozen norm control supplies the following arithmetic ledger. It has
three actual missing primes, including an unramified one, and retains the
coincidence \(M_1\mapsto\Gamma_0=\pi(H)\). To satisfy the common finite-map
rank constraint, take formal rank six: add two retained unramified
degree-one primes \(C_1,C_2\subset X\) over \(\Gamma_0\), each with
\(v_{C_j}(x)=0\). The complete displayed fibers then have \(\sum ef=6\)
over both \(\Gamma_0\) and \(\Gamma_1\). Over other target curves, the
formal ledger has six retained unramified degree-one primes, all with
\(v(x)=0\). This completes the rank bookkeeping without changing any norm
or discriminant coefficient.

| component | target image | \(q\) | \(e\) | \(f\) | norm-divisor contribution | discriminant contribution |
|---|---|---:|---:|---:|---:|---:|
| retained \(H\) | \(\Gamma_0\) | — | 1 | 1 | \(+1[\Gamma_0]\) | 0 |
| actual \(M_1\) | \(\Gamma_0\) | 2 | 3 | 1 | \(-2[\Gamma_0]\) | \(+2[\Gamma_0]\) |
| retained \(C_1,C_2\) | \(\Gamma_0\) | — | 1 | 1 each | 0 | 0 |
| actual \(M_2\) | \(\Gamma_1\) | 1 | 1 | 2 | \(-2[\Gamma_1]\) | 0 |
| actual \(M_3\) | \(\Gamma_1\) | 4 | 4 | 1 | \(-4[\Gamma_1]\) | \(+3[\Gamma_1]\) |

These are the actual-source formulas
\[
 \operatorname{div}_R N_{K_{\rm source}/K_{\rm target}}(x)
   =-[\Gamma_0]-6[\Gamma_1],\qquad
 \Delta_\pi=2[\Gamma_0]+3[\Gamma_1].
\]
Their quotient divisor is
\[
 \operatorname{div}_R(\delta_\pi/N(x))
   =3[\Gamma_0]+9[\Gamma_1].
\]
All terms aggregate at coincident images; \(M_2\) remains in the norm sum
despite being unramified. Exact-J retains the corresponding actual
volume-form orders \(e_i-1=(2,0,3)\) at \(M_1,M_2,M_3\).

The actual source divisor also gives the class relation
\[
 [H]=2[M_1]+[M_2]+4[M_3]\quad\text{in }\operatorname{Cl}(A),
\]
from \(\operatorname{div}_Y(x)=[H]-2[M_1]-[M_2]-4[M_3]\).
This is compatible with the reviewed restriction that no nonzero effective
combination of the \(M_i\) is principal: it identifies that positive
boundary class with the class of a different, retained prime; it does not
make a boundary-only combination principal. The weighted ramification
class \(2[M_1]+3[M_3]\) likewise remains nonzero.

For an explicit formal class ledger, take three independent symbols
\(m_1,m_2,m_3\) in \(\mathbb Z^3\), assign \([M_i]=m_i\) and
\([H]=2m_1+m_2+4m_3\). Then the principal divisor of \(x\) has class zero,
while every nonzero positive boundary combination and the weighted
ramification class remain nonzero. This only checks compatibility of the
listed class constraints; it is not a claim that a normal surface with these
data is realized by a Keller pair.

## Exact target-infinity bookkeeping

For the target-divisor model, choose the two affine image curves to be lines
\(\Gamma_0=(P=0)\) and \(\Gamma_1=(P-1=0)\). This choice supplies an explicit
target compactification \(\mathbb A^2\subset\mathbb P^2\), with line at
infinity \(L_\infty\). These line equations model the listed target divisors;
they do not claim that such curves arise from a Keller pair. The affine
divisor identities are represented by
rational functions
\[
 N(x)=\frac{c}{P(P-1)^6},\qquad
 \delta_\pi=c'P^2(P-1)^3,\qquad
 \frac{\delta_\pi}{N(x)}=c''P^3(P-1)^9,
\]
for nonzero constants \(c,c',c''\). Their projective infinity orders are,
respectively,
\[
 v_{L_\infty}(N(x))=+7,\qquad
 v_{L_\infty}(\delta_\pi)=-5,\qquad
 v_{L_\infty}(\delta_\pi/N(x))=-12.
\]
The last value also balances the affine quotient divisor, whose total degree
is \(3+9=12\). Thus the signed affine divisor, including the retained zero
and all aggregated actual missing primes, extends to a principal divisor on
\(\mathbb P^2\) with its forced infinity coefficient. The pole at infinity
is allowed: the finite normalization map is over the affine target and no
reviewed input asserts a finite extension over \(L_\infty\).

More generally, if \(d_0=\deg\overline{\Gamma_0}\) and
\(d_i=\deg\overline{\Gamma_i}\) in this compactification, the only
coefficient forced by projective divisor balance for the quotient is
\[
 v_{L_\infty}(\delta_\pi/N(x))
   =d_0-\sum_i f_i(q_i+e_i-1)d_i.
\]
When target images coincide, their terms are added before or after taking
degrees and give the same expression. This is a degree identity, not a
bound: the reviewed inputs supply no restriction on these target-curve
degrees or on permitted poles at target infinity.

## Scope and disposition

The ledger satisfies the recorded scalar constraints simultaneously:
\(q_i>0\), the distinct actual \(e_i,f_i\), the exact-J different orders,
the complete norm formula, the complete discriminant formula, the retained
zero with \(f_0=1\), all coincidences/aggregations, and the nonprincipal
boundary-class condition. The target is factorial, so the affine quotient
is a rational function; its infinity pole is the ordinary projective degree
balance above.

This is a formal valuation/divisor compatibility witness, not a finite map
or a realization of \(R\subset A\subset S\) by a Keller pair. The displayed
fibers satisfy the common rank-six \(ef\)-sum, but this does not construct a
finite morphism realizing them. It does not
prove the full actual-source hypotheses mutually realizable. It shows that
the stated norm/discriminant and nonprincipality data, even with the
retained-class relation from \(x\), yield no incompatible target-infinity
condition by themselves. No bound on \(N(x)\) at infinity, no relation
between the image-curve degrees beyond the displayed balance, and no W16
exclusion follow. A stronger result needs an additional same-source theorem
constraining these degrees or the extension of the map over target infinity.
