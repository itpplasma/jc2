# Local mod-three control for the m=9 divisor sum

**Disposition: local no-go only.** The full-J equation, finite normalizer,
source open immersion, and the two known order-three valuations do not yield
a local congruence forcing the complete sum in (2) to vanish modulo three.
A retained component can contribute (1\pmod 3). This is a normalizer-local
control, not an actual Keller source or a refutation of a possible
source-global theorem.

## Exact local control

Use the reviewed frame
\[
H(X,Y)=Y^2-X(X-3/4)^2,\qquad \kappa=1/16,
\]
with \(\Gamma_0=(H=0)\), \(\Gamma_1=(H+\kappa=0)\), and the target-only
rational curve \(\Gamma_3\) parametrized by
\[
\nu_3(z)=(p(z),q(z))=(z^2,z^3+z).
\]
Direct substitution gives
\[
\varphi_0=H\circ\nu_3=\tfrac72z^4+\tfrac7{16}z^2
=\tfrac7{16}z^2(8z^2+1),\qquad
\varphi_1=(H+\kappa)\circ\nu_3
=\tfrac72z^4+\tfrac7{16}z^2+\tfrac1{16}.
\]
Both have degree four. The first finite zero divisor has multiplicities
\(2,1,1\); the second has four simple zeros, since its polynomial in
\(u=z^2\), \(56u^2+7u+1\), has discriminant \(-175\ne0\) and nonzero
constant term. Thus both complete finite divisors have degree
\(4\equiv1\pmod3\).

For the normalizer-local control, set \(Y=\mathbb A^2_{X,Y}\),
\(\pi=\mathrm{id}_Y\), \(B=\Gamma_3\), and
\(X_{\rm loc}=Y\setminus B\). Then \(Y\) is normal, \(\pi\) is finite,
\(X_{\rm loc}\hookrightarrow Y\) is open, and \(\pi|_{X_{\rm loc}}\) is
étale with exact Jacobian one. The normalization map \(\widetilde B\to
\widetilde\Gamma_3\) is the identity, so \(\delta_B=1\). For each \(i=0,1\),
\(D_i=\Gamma_i\) is the retained component of
\(\pi^{-1}(\Gamma_i)\): its generic point lies in \(X_{\rm loc}\), its
coefficient is \(m_{i,D_i}=1\), and its closure meets \(B\) at the zeros
listed above. Hence the complete right-hand sum in (2) is exactly
\[
\sum_{p\in\widetilde B\cap D_i}1\cdot I_p(\widetilde B,D_i)
=\deg\operatorname{div}_0(\varphi_i)=4\equiv1\pmod3.
\]
At any of the simple roots, both image branches are smooth and transverse;
there the individual summand is exactly \(1\cdot1=1\). The order-two
contact at \(z=0\) for \(i=0\) contributes \(1\cdot2\), also not a
multiple of three.

This also gives the general local crossing rule: if \(\pi\) is étale at a
point \(p\in B\cap D\), and the target curves \(\Gamma_3,\Gamma_i\) are
smooth and transverse at \(\pi(p)\), étale local coordinates pull their
equations back to a regular parameter pair. Thus \(m_{i,D}=1\),
\(I_p(B,D)=1\), and (2) has a unit residue from this point. Removing \(B\)
from the open source does not change that local calculation; \(D\setminus B\)
is retained and its generic coefficient remains one.

## Relation to the two known order-three primes

The source calculation fixes only \(m_{0,M_0}=3\) and \(m_{1,M_1}=3\).
Whenever those divisors occur in (2), their terms are \(3I_p\), hence zero
modulo three. They are distinct generic divisors from a retained \(D_i\);
the finite-normalizer restriction formula imposes no local incidence rule
that removes the retained crossing above or groups its intersection number
into triples. Other missing divisors likewise have coefficients not fixed
by those two valuations. The exact local control exhibits a nonzero
coefficient-one remainder, rather than merely repeating that some terms
are unknown.

**Limits.** \(X_{\rm loc}=\mathbb A^2\setminus\Gamma_3\) is not the original
source plane \(\mathbb A^2_{x,y}\), and this control has no actual Keller
pair or marked \(M_0,M_1\). It therefore refutes only a congruence deduction
from the local finite-normalizer/open-source/full-J properties and the
m=9 target equations. It does not show that arbitrary residues occur in an
actual source, nor that a source-global theorem cannot force cancellation
or triplicity. The actual-source bridge remains: control all retained and
missing components meeting each \(B\), their local intersections and
ramification coefficients, and \(\delta_B\), in the same polynomial
source.

**First unsupported bridge:** promoting the allowed local coefficient-one
crossing to, or excluding it from, the complete normalizer of one actual
plane Keller pair. No such source-global statement is supplied here.

## Frozen inputs

- Exact base commit: `a99d5e72bc0ca305f18965869800ec6827d91f5d` (present).
- Frozen correspondence candidate:
  `research/coord-20260924/row8c-m9-endpoint/source-divisor/correspondence-audit.md`,
  SHA-256 `75b4d3cc7a36d1c10d8195005ac8c796d3e5dad18afb187f4ef7b61b7c17c174`.
- Correspondence freeze SHA-256:
  `087914f1ebc1c273f398932ca2afe68cc08dd68ced5b5f642ae0eb70c8ec12c1`.
- Exact frozen dependency hashes checked against `correspondence-freeze.json`:
  - actual-source interface: `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`;
  - actual-source review: `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`;
  - multichart result/review: `5ca58161e61e19c202aecbb45cd9cec80c3d35fe31474d79a9e53c8d9d2387a2`, `eaa7eabd333ec6f9604b68c1203067eaab3d246dd41485db22bd2811896dae94`;
  - third-component result/review: `73759b9fce18d08fe8323535364bd4360ba3afc312473b03803626825785e364`, `0cd88995106692784482d23efaad7dba5d1efd8684bbda6bc20a1b64b9fe6af7`;
  - source-order result/review: `fc3ffa1175f7363766e75290e23c48878352dddd2791330b0450094351c2de8f`, `12592ab0f2eea378dda86015bbd1acf12527c9358f9a307f4ddebdff99b51d09`.
