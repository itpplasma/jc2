# Target-pullback divisor and norm matrix

20 September 2026. **INDEPENDENT-PASS WITH SCOPE.** This records exact
necessary identities for one actual target pullback. It does not exclude the
mixed retained/missing configuration and does not prove JC2.

## Frozen source

Use the Zariski–Main factorization from note 168:

\[
X=\operatorname{Spec}B=\mathbf A^2\hookrightarrow
\bar X=\operatorname{Spec}\bar B\xrightarrow{g}Y=\operatorname{Spec}A,
\]

with \(A=\mathbf C[P,Q]\), \(B=\mathbf C[x,y]\), (J(P,Q)=1), and normal
finite \(\bar X\). Let (E_i) exhaust the codimension-one components of
\(\bar X\setminus X\). Fix an irreducible target equation (h\in A) and
write, with multiplicities,

\[
 h(P,Q)=c\prod_j\rho_j^{a_j},\qquad \rho_j\in B.
\]

For the Keller/quasi-finite pullback, squarefreeness at generic source
components gives (a_j=1); retain the weighted form for scope.

## Divisor matrix

Set (m_{ij}=\operatorname{ord}_{E_i}(\rho_j)), allowing either sign. Since
\(\rho_j\) is regular on (X\), its rational divisor on \(\bar X\) is

\[
 \operatorname{div}_{\bar X}(\rho_j)=\overline{C_j}
 +\sum_i m_{ij}E_i,
 \qquad C_j=V(\rho_j)\subset X.
\tag{N1}
\]

Because the divisor of (h(P,Q)) is principal, at a boundary component
over (D=(h=0)),

\[
 \sum_j a_jm_{ij}=e_i,
\tag{N2}
\]

where (e_i=\operatorname{ord}_{E_i}(g^*h)). For a boundary component over a
different target divisor, the weighted sum is zero. In the class group of
\(\bar X\), (N1) gives

\[
 [\overline{C_j}]=-\sum_i m_{ij}[E_i].
\tag{N3}
\]

The signs matter: a polynomial on (X) may have a pole along a removed
boundary divisor.

## Norm equations

Let (K=\operatorname{Frac}A), (L=\operatorname{Frac}B), (N=[L:K]), and
let (D'\) be any target height-one prime. For the full normalization, the
valuation formula is

\[
 \operatorname{ord}_{D'}N_{L/K}(\rho_j)
 =\sum_{q\mid D'} f(q/D')\operatorname{ord}_{q}(\rho_j),
\tag{N4}
\]

with residue-degree weights (f(q/D')). Multiplicativity gives

\[
 \prod_jN_{L/K}(\rho_j)=c^{-N}h^N.
\tag{N5}
\]

After normalizing (c=1), this is (h^N). Individual norms need not be
polynomials: missing-boundary poles can make them rational functions.

## Volume/residue record

For \(\omega=dx\wedge dy=dP\wedge dQ\) and \(f=h(P,Q)),

\[
 \operatorname{div}_{\bar X}(\omega/f)=R_g-\operatorname{div}_{\bar X}(f),
\tag{N6}
\]

as a reflexive Weil-divisor identity. A squarefree pullback contributes
coefficient (-1) on each retained \(C_j\) and (r_i-e_i) on (E_i), where
\(r_i=\operatorname{ord}_{E_i}R_g\). Any projective completion adds signed
conductor and infinity terms; none may be discarded.

## Exact status and controls

Equations (N1)–(N6) couple all factors of one irreducible target pullback,
all retained/missing valuations, divisor classes, residue degrees and every
target height-one prime. The HK signed records satisfy source-only row sums
but are not known target pullbacks. The localized (B_*) control realizes
negative boundary orders through nonconstant units. Formal lifts have no
global norm record. (F_m,G_N,P_c) are outside the Keller scope; nodes,
cusps and unibranch curves require their normalization/conductor entries;
automorphisms have no missing boundary.

## FIRST UNSUPPORTED IMPLICATION

\[
\boxed{
\text{class support plus (N1)--(N6)}
\Longrightarrow
\text{no class/norm-compatible matrix can occur for }B=\mathbf C[x,y].
}
\]

No sign inequality or individual effective-norm theorem has been proved.
The exact survivor class is the set of signed matrices satisfying (N1)–(N6)
with all conductor, branch, singular and infinity corrections.

