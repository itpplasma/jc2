# M7 two-output continuation: componentwise capacity and residual

**Disposition: NARROWED.** The full source Jacobian and the finite-normalizer degree give source-valid componentwise capacities. They depend on the actual normalizer degree and signed source valuations, and they do not connect the transverse coefficient divisor to the complete cubic residual. The focused different, polar, and adversarial tests leave the same source-incidence gap. No actual Keller source is constructed or refuted.

## Frozen scope

This continues `ROW8C_GEOMETRY/m7-global-incidence/two-output-coupling` on the exact base `c4ad863afae3fafd483e8d34ec5c6bfae6e714dc`. Input digests and exclusions are in `freeze.json`. In particular, the reviewed actual-incidence audit is pinned by result SHA-256 `65324ee5fd32e5014bc2481264f85788e6078d603b387bba94a7a21d744ecf1b`; it is an independently checked degree-nine Kummer finite-cover control, not an original-plane Keller source.

Fix the hypothetical m=7 Keller pair, its full finite normalizer over the target, the active curve \(\Gamma_3\), and every actual height-one prime \(Z\) over \(\Gamma_3\). Write \(f_Z=\delta_Z\) for its residue degree, \(\rho_Z\) for its normal ramification index, and \(a_Z=v_Z(xy)\), retaining every sign. A retained prime has \(\rho_Z=1\) by etaleness on the retained open; missing primes are the \(B\)'s in the cubic ledger. Put \(\mu=[\mathbb C(x,y):\mathbb C(P,Q)]\).

## Componentwise bounds from the exact identities

For every actual prime, the first nonzero transverse Wronskian index is exactly
\[
r_Z=\rho_Z-a_Z\ge0.
\]
The generic degree formula counts all retained and missing primes,
\[
\mu=\sum_{Z\mid\Gamma_3}\rho_Z\delta_Z,
\]
so each summand is at most \(\mu\). Thus the source-valid componentwise bound is
\[
0\le r_Z\le \left\lfloor\frac{\mu}{\delta_Z}-a_Z\right\rfloor.
\]
In the three signed sectors this reads \(r_Z\le\mu/\delta_Z-a_Z\) for \(a_Z>0\), \(r_Z\le\mu/\delta_Z\) for \(a_Z=0\), and \(r_Z\le\mu/\delta_Z+|a_Z|\) for \(a_Z<0\). For retained primes it specializes to \(r_Z=1-a_Z\). This keeps every actual prime and sign, but does not give a source-uniform bound: the frozen evidence bounds neither \(\mu\) nor the negative valuations \(|a_Z|\).

For every missing \(B\) and each \(i=0,1\), the complete ledger gives
\[
0\le T_{iB}\le\min\{d_i\delta_B,(6n-1)\delta_B-3I_{iB}\},\qquad
\rho_BT_{iB}\le d_i\rho_B\delta_B\le d_i\mu.
\]
This is a componentwise source capacity with every \(T_{iB}\) residual retained. It remains \(\mu\)-dependent, and no frozen identity transfers the Wronskian bound to the individual cubic-zero allocation in \(T_{iB}\). CAP remains restricted to the positive-sign sector:
\[
C(P)\ge4+2n\sum_{B:a_B>0}a_B\delta_B.
\]
It gives no bound on \(a_B\le0\) primes.

The all-prime residual balance is
\[
\sum_{B\,\mathrm{missing}}T_{iB}+3\sum_{B\,\mathrm{missing}}I_{iB}
+d_i\sum_{Z\,\mathrm{retained}}\rho_Z\delta_Z
+d_i\sum_{B\,\mathrm{missing}}(\rho_B-1)\delta_B=d_i\mu.
\]
It preserves the retained/missing split and every exceptional contribution already included in \(T_{iB}\), but its total mass is also controlled only by \(\mu\).

## Tests of the proposed divisor bridge

The dualizing/different calculation gives, at every finite resolved point,
\[
\operatorname{ord}_b\Lambda_B
=\chi_{B,b}^{\Gamma_3}+s_b-1+s_b\nu_{\xi_b}.
\]
Riemann–Hurwitz bounds the complete curve-ramification sum by \(2\delta_B-2\), including infinity. On the finite part this yields only
\[
\sum_{b\,\mathrm{finite}}\operatorname{ord}_b\Lambda_B
\le 2\delta_B-2+\delta_B\deg(\nu|_{\widetilde\Gamma_3})
+\sum_{b\,\mathrm{finite}}\chi_{B,b}^{\Gamma_3}.
\]
The component-intersection sum \(\chi\) has no source-derived upper bound in the frozen inputs. The global comparison also needs the actual conductor/non-Gorenstein corrections and all infinity terms. Good-locus dualizing adjunction cancels the generic normal different \((\rho_B-1)+1-\rho_B=0\); it supplies no positive global estimate. None of these divisors is identified with a term of \(T_{iB}\).

The polar test gives the independent exact identity for the restricted coordinate:
\[
\deg(dQ_B)_0=3n\delta_B+k_B-2\le(3n+1)\delta_B-2,
\]
where \(k_B\le\delta_B\) is the number of points above the unique target infinity. This bounds each finite zero of \(dQ_B\) by a degree that grows with \(\delta_B\). The resolved Jacobian coefficient still contains \(\chi\), target-resolution order, and conductor/bad-locus/infinity terms. A bound on \(dQ_B\) does not bound that complete coefficient or assign off-line zeros of \(g_i\circ\pi\) to \(M_i\), retained primes, other missing primes, or exceptionals.

The adversarial ledger family takes \(\rho_B=1,\delta_B=N,a_B=0,I_{iB}=0,T_{iB}=Nd_i\) for arbitrary \(N\), with \(\mu\ge N\) and \(C(P)=4\); it satisfies the displayed scalar degree, CAP, and normal-order constraints. A separate local full-J control in the frozen residual audit has \(x=t^{-1}\), \(y=t^{1-\ell}+t^2u\), so \(dx\wedge dy=-dt\wedge du\), \(a_B=-\ell\), and with normal order \(\rho_B=1\) the index is \(r_B=1+\ell\). Both controls show information loss in the identities they realize; neither is a global normalizer/Keller source, and neither is promoted to a source counterexample.

The newer actual-incidence audit supplies an exact branch-labelled line relation and checks a degree-nine Kummer finite-cover example, including its marked-prime intersections and \(T_{iB}=0\). Its independent review confirms that it is not a Keller source. It adds no actual-source incidence vector or source-uniform estimate for the off-line residual.

## Exact remaining source datum

The missing bridge is one same-source, componentwise restriction of the relative different/incidence divisor on every actual \(B\), with an upper estimate for its complete degree. It must retain all actual primes and their retained/missing status, \(a_B\), \(\delta_B\), conductor and non-Gorenstein/bad-locus defects, target and source resolution exceptionals, and compactification-at-infinity terms. To bound \(T_{iB}\), it must also allocate every zero of each cubic, on and off \(P=x_*\), among \(M_i\), all retained primes, all other missing primes, and every exceptional divisor. The frozen identities provide neither this divisor estimate nor this incidence map.

**Falsifier of this narrowed result:** an actual m=7 polynomial Keller source calculation on its full normalizer that supplies the complete componentwise divisor and proves the term-by-term cubic incidence bound for every actual \(B\), including every sign and infinity correction. Until such input is supplied, the bounds above remain source-dependent capacities; they do not close the m=7 residual or any parent claim.
