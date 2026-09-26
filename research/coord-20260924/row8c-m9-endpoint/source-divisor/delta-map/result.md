# Map degree on the m=9 finite-normalizer divisor

24 September 2026. **Scoped finite-normalizer control; no actual-source
conclusion.** This packet isolates the map degree
\(\delta_B=\deg(\widetilde B\to\widetilde\Gamma_3)\) in the frozen
restriction formula.

## Exact finite-map theorem

Let \(R=\mathbb C[P,Q]\), \(K=\operatorname{Frac}(R)\), and let \(A\) be
the integral closure of \(R\) in a finite separable extension \(L/K\) of
degree \(\mu\). For an irreducible target curve \(\Gamma\), localize at
its generic point. The local ring is a DVR. If its primes in \(A\) are
\(B_j\), with ramification index \(e_j\) and residue degree
\(f_j=[\mathbb C(B_j):\mathbb C(\Gamma)]\), then
\[
\mu=\sum_{B_j\mid\Gamma}e_j f_j. \tag{1}
\]
For a prime mapping dominantly to \(\Gamma\), the induced finite map of
normalized curves has degree \(\delta_{B_j}=f_j\). Indeed, the integral
closure over the target DVR is a finite torsion-free module of rank
\(\mu\); the length of its quotient by a uniformizer is \(\mu\), while
factorization of that uniformizer gives length
\(\sum e_j[\mathbb C(B_j):\mathbb C(\Gamma)]\). This is the only
unconditional restriction on \(\delta_B\) furnished by finite-map degree:
\(1\le\delta_B\le\mu/e_B\) and (1), but no coprimality with three.

## A degree-three control on the frozen m=9 target data

Use the exact m=9 target pencil
\[
H(x,y)=y^2-x(x-3/4)^2,\qquad \kappa=1/16,
\]
with marked cubics \(\Gamma_0=(H=0)\), \(\Gamma_1=(H+\kappa=0)\),
and the same-ray third target curve
\[
\nu_3(z)=(p(z),q(z))=(z^2,z^3+z).
\]
Its coordinate degrees are \((2,3)\), so the same-output projection
threshold \(n_P\ge2\) holds for these three displayed target curves.
Direct substitution gives
\[
\phi=H\circ\nu_3=\tfrac72z^4+\tfrac7{16}z^2,
\qquad
\phi+\kappa=\tfrac72z^4+\tfrac7{16}z^2+\tfrac1{16}.
\]
Form the cyclic finite cover of the target with function field
\[
L=\mathbb C(x,y,w),\qquad w^3=H(H+\kappa),
\]
and let \(Y\) be the normalization of \(\mathbb A^2_{x,y}\) in \(L\).
It is a normal finite cover of degree three. The defining cubic is
irreducible because \(H(H+\kappa)\) has valuation one along \(\Gamma_0\),
so it is not a cube in \(\mathbb C(x,y)\).

At the generic point of either marked cubic, the radicand has valuation
one. The corresponding prime therefore has \((e,f)=(3,1)\), matching
the two named order-three/residue-one patterns. On \(\Gamma_3\), the
restricted radicand is \(\phi(\phi+\kappa)\), a polynomial of degree
eight. It is not a cube in \(\mathbb C(z)\), since a polynomial cube has
degree divisible by three. Thus its cubic Kummer equation remains
irreducible over \(\mathbb C(\Gamma_3)=\mathbb C(z)\): the preimage has
one prime \(B\), with
\[
e_B=1,\qquad \delta_B=f_B=3.
\]
The valuation sum (1) is exact here: \(\mu=3=1\cdot3\) over
\(\Gamma_3\), and \(\mu=3=3\cdot1\) over each marked cubic.

This control also satisfies the divisor-degree arithmetic without a
coprimality shortcut. Since \(\deg\phi=\deg(\phi+\kappa)=4\), pulling
either zero divisor to \(B\) gives degree \(\delta_B d=12\). For \(\phi\),
the zero orders on \(\Gamma_3\) are \(2,1,1\); on the Kummer curve these
points have ramification index three, so the pulled-back orders are
\(6,3,3\). The four zeros of \(\phi+\kappa\) are simple (the polynomial
\(56u^2+7u+1\), \(u=z^2\), has discriminant \(-175\)); each pulls back
with order three. Thus a degree-three restriction can make both complete
pulled-back zero divisors triply divisible while their degrees on
\(\Gamma_3\) are four.

## First missing premise and scope

The exact finite-normalizer identity and the target same-output degrees do
not make \(\delta_B\) coprime to three; the control realizes
\(\delta_B=3\) while retaining the two \((e,f)=(3,1)\) marked-curve
patterns. It explains why the degree factor cannot be dropped from (1) or
from the frozen \(\delta_Bd\) identity.

This is **not** a control for the actual Keller source: it does not supply
an open source plane \(X=\mathbb A^2\hookrightarrow Y\), the frozen
\(t=xy, B=x^3y^2=1+ts\) carrier, or \(J(P,Q)=1\). Consequently it does
not prove that the full actual-source hypotheses fail to constrain
\(\delta_B\). The first missing premise for such a conclusion is a
source-specific restriction on the residue extension
\(\mathbb C(B)/\mathbb C(\Gamma_3)\) (or a theorem deriving one from the
unchanged-plane, full-J carrier). The reviewed chart identities fix two
ramification indices and the image-curve projection degrees, but no such
residue-field bridge is among their conclusions. Full-complement source
topology alone was not used to claim otherwise.

**Disposition:** exact DVR theorem plus a scoped \(\delta_B=3\) control;
actual-source \(\delta_B\) remains OPEN. No triplicity transfer, m=9
exclusion, source realization, or JC2 conclusion is asserted.

## Provenance

Base: `a99d5e72bc0ca305f18965869800ec6827d91f5d`.
Frozen target correspondence candidate SHA-256:
`75b4d3cc7a36d1c10d8195005ac8c796d3e5dad18afb187f4ef7b61b7c17c174`.
See sibling `freeze.json` for hashes of the exact reviewed inputs and this
result.
