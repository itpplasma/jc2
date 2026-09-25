# Complete relative divisor and its Abel class

25 September 2026. **SOURCE-VALID NECESSARY CONDITION; no sign obstruction obtained.**
For one actual polynomial Keller pair, the complete marked horizontal divisor of
\(d_{X/P}Q\) represents the relative canonical class on every geometric generic
fibre component. Its Abel-Jacobi defect from that canonical class is zero. In
positive genus this is a genuine marked class condition beyond degree/RH-P; the
current source data do not independently evaluate it or turn it into a
contradiction for positive gradient order.

## Same-source theorem

Let \(F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2\) be one polynomial Keller
pair, \(dP\wedge dQ=dx\wedge dy\), and let
\(f:X\to\mathbb P^1_P\) be one smooth projective resolution of its pencil,
isomorphic over this same \(U=\mathbb A^2\). Use the complete boundary
partition on this \(X\): finite-valued horizontal curves \(D\), horizontal
\(Q\)-poles \(E\), and vertical curves \(V\). Write
\(k_D=\operatorname{ord}_D(dx\wedge dy)\),
\(q_E=-\operatorname{ord}_E(Q)>0\), and let \(c_V\) be the order of the
same rational relative differential \(\eta=d_{X/P}Q\) in
\(\omega_{X/\mathbb P^1}\). Then the reviewed full divisor identity is
\[
 \operatorname{div}_{\omega_{X/\mathbb P^1}}(\eta)
 =\sum_D k_DD-\sum_E(q_E+1)E+\sum_Vc_VV.
\]
For each geometric generic-fibre component \(C_i\), let \(B_{iT}\) retain
every point cut by each horizontal boundary curve \(T\), with its component
incidence. Restriction gives the source-valid equality
\[
 \mathcal O_{C_i}\!\left(\sum_Dk_DB_{iD}-
                \sum_E(q_E+1)B_{iE}\right)\simeq\omega_{C_i}.
 \tag{AJ}
\]
All terms in (AJ) arise from this one Keller pair and this one model; vertical
terms are absent only because vertical curves miss the generic fibre. In a
smooth family after restricting the base if needed, the corresponding relative
Picard section is the zero section: the complete relative divisor is the
divisor of the meromorphic section \(\eta\) of the relative dualizing line.
Equivalently, relative Abel-Jacobi applied to its defect from the canonical
class is zero.

Taking degrees of (AJ) on each component and summing gives
\[
 \sum_D d_P(D)k_D-\sum_E(q_E+1)d_P(E)
       =2\sum_i(g_i-1),
\]
the complete RH-P budget. When \(g_i=0\), \(\operatorname{Pic}^0(C_i)=0\),
so the component class equation is determined by degree. When \(g_i>0\),
(AJ) includes Abel information not contained in the degree equation.

## Exact reach and first missing input

Thus the complete-class proposal does **not** reduce to degree data in general
positive genus: (AJ) is an additional necessary marked condition for an actual
source. But it is an identity already forced by the same relative differential,
not an independently computed obstruction. The cited source results provide
neither an independent value of the marked Abel class nor a source-uniform
restriction on the complete divisor that makes (AJ) incompatible with
\(k_{D_0}>0\). The reviewed rational full-J family tests the weaker generic
identity but is not a polynomial Keller source, so it is not a counterexample
to a stronger source-specific Abel restriction.

The exact conditional suffix is: if another source-derived calculation on the
same \(C_i\) proves that the complete marked line bundle is not \(\omega_{C_i}\),
then that marked configuration cannot come from a polynomial Keller source. A
class for a proper marked sub-divisor is usable only with its full complementary
horizontal divisor and the actual vertical extension data; dropping those
terms does not compute the complete Abel class. On special fibres the reviewed
component equations (VS), contact identity, and RH-p remain valid, but their
fibre-multiplicity-weighted sum cancels vertical corrections and recovers
RH-P. No pointwise sign follows from that cancellation.

**Disposition:** the natural relative normal function is source-valid and
identically zero for the complete divisor. It supplies a non-degree necessary
class equation in positive genus, but no independent marked Abel obstruction,
sign theorem, source exclusion, or JC2 conclusion is established. The first
productive extension is an independent evaluation or specialization law for
the complete marked Abel class on the same actual source, retaining all
horizontal terms and the vertical coefficients \(c_V\).
