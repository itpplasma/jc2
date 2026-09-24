# Finite-flat base change for the actual normalizer

**Disposition: NARROWED.** For both reviewed m=7 and m=9 carriers, the actual
finite normalizer is finite flat over the regular target. Its full relative
dualizing module (the module codifferent) therefore commutes with restriction
to every marked target curve, including singular curves and their normalizations.
This does not make the codifferent an invertible different divisor, nor does it
identify its restriction to an individual normalized prime. I give the exact
adjunction/conductor formula on the Gorenstein-Cartier locus and locate the
uncontrolled finite set where it cannot yet be applied.

## Carrier and flatness

Let \(F=(P,Q)\) be the same hypothetical plane Keller pair in either carrier,
\(R=\mathbb C[P,Q]\cong\mathbb C[U,V]\), \(K=\operatorname{Frac}(R)\),
\(L=\mathbb C(x,y)\), and \(A\) the integral closure of \(R\) in \(L\). Since
\(J(P,Q)\in\mathbb C^*\), \(P,Q\) are algebraically independent. Hence \(L/K\)
is finite separable in characteristic zero. The ring \(R\) is excellent, so \(A\)
is finite over \(R\); it is a normal domain of dimension two.

For \(p\in\operatorname{Spec}R\) and \(q\in\operatorname{Spec}A\) over \(p\),
\(R_p\) is regular of dimension at most two. The integral-closure going-down
theorem gives \(\dim A_q=\dim R_p\); the finite fiber has local dimension
zero. The normal local ring \(A_q\) is Cohen--Macaulay: normality gives \(S_2\),
and all local dimensions here are at most two. Thus the exact hypotheses of
miracle flatness hold for \(R_p\to A_q\): regular base, Cohen--Macaulay
source, and
\[
\dim A_q=\dim R_p+\dim(A_q/\mathfrak m_pA_q).
\]
It follows that \(\pi:Y=\operatorname{Spec}A\to T=\operatorname{Spec}R\) is
flat. Since it is finite, it is finite locally free of constant rank
\(\mu=[L:K]\). This proof applies to both m=7 and m=9; no chart-specific
smoothness or Gorenstein hypothesis is used. It is the dimension-two
miracle-flatness argument (Stacks Project, Lemma 10.128.1, tag 00R4).

## What flatness gives on a marked curve

Let \(\Gamma=V(f)\subset T\) be any marked reduced irreducible target curve
in particular \(\Gamma_0,\Gamma_1\), or \(\Gamma_3\). Put
\[
 C_\Gamma=Y\times_T\Gamma=\operatorname{Spec}(A\otimes_R R/(f)).
\]
This is the **whole scheme-theoretic fiber**, with all nilpotents and all
components; it is finite locally free of rank \(\mu\) over \(\Gamma\). If
\(\bar\Gamma\to\Gamma\) is its normalization, then
\(C_{\bar\Gamma}=Y\times_T\bar\Gamma\) is again finite locally free of rank
\(\mu\) over \(\bar\Gamma\). For every actual prime divisor \(B\mid\Gamma\),
write \(\epsilon_B=\operatorname{ord}_B(f\circ\pi)\),
\(\delta_B=[\mathbb C(B):\mathbb C(\Gamma)]\), and let
\(\bar q_B:\bar B\to\bar\Gamma\) be the map on normalizations. The generic
fiber decomposition, including every retained, missing, and other actual
prime, gives
\[
 \mu=\sum_{B\mid\Gamma}\epsilon_B\delta_B.
\]
At each closed point \(b\) of the normalizations, write \(e_b\) for the
ramification index of \(\bar q_B\). These are three different quantities:
\(\epsilon_B\) is transverse multiplicity, \(\delta_B\) is residue-field
degree, and \(e_b\) is pointwise ramification on the curve.

Define the module codifferent / relative dualizing module by
\[
 \omega_{A/R}=\operatorname{Hom}_R(A,R).
\]
Because (A) is finite projective over (R), for **any** target base change
\(R\to R'\), not just a flat one, the finite-projective Hom identity gives
\[
 \operatorname{Hom}_R(A,R)\otimes_R R'
 \cong
 \operatorname{Hom}_{R'}(A\otimes_R R',R').                 \tag{1}
\]
Thus (1) applies to \(R/(f)\) and to the coordinate ring of \(\bar\Gamma\).
Equivalently, the relative dualizing module of the complete (possibly
nonreduced) curve fiber is the restriction of the surface module codifferent.
This is the usable base-change statement supplied by flatness. It keeps the
entire fiber; it does not select one \(B\).

There is a second exact statement for the Kähler different. For any such base
change,
\[
 \Omega_{(A\otimes_R R')/R'}\cong\Omega_{A/R}\otimes_A(A\otimes_R R'),
 \qquad
 \operatorname{Fitt}_0(\Omega_{A/R})\mathcal O_{C'}
 =\operatorname{Fitt}_0(\Omega_{C'/R'}).                 \tag{2}
\]
This is Stacks Project, Lemma 49.7.2 (tag 0BVX). The Kähler different is, by
definition, this zeroth Fitting ideal (tag 0BVV). Do not identify (2) with the
codifferent different without checking the needed hypothesis: the Stacks
comparison theorem gives equality of the Kähler and duality differents for
flat local-complete-intersection (syntomic) maps (Section 49.12, tag 0BWB).
Finite flatness alone does not supply the lci condition.

## Component formula, with its exact domain

There is a precise divisor comparison wherever adjunction is available. Work
on an open neighborhood \(U\subset Y\) of a point of a marked fiber where:

1. \(Y\) is Gorenstein (regular is sufficient);
2. the relevant fiber components \(B_j\) are Cartier on \(U\);
3. \(\Gamma\) is Gorenstein (automatic for a plane curve Cartier in the smooth
   target), and the component \(B_i\) is then Gorenstein as a curve.

Write on \(U\)
\[
 C_\Gamma=\pi^*\Gamma=\sum_j\epsilon_jB_j,
 \qquad D_\pi=K_Y-\pi^*K_T,
 \qquad q_i=B_i\to\Gamma.
\]
Write \(\omega_{B_i/\Gamma}:=\omega_{B_i}\otimes q_i^*\omega_\Gamma^{-1}\). When \(q_i\) is finite flat this is its relative dualizing line; Cartier adjunction gives
\[
 \boxed{\quad
 \omega_{B_i/\Gamma}
 \cong \omega_{Y/T}|_{B_i}\otimes
 \mathcal O_Y(B_i-C_\Gamma)|_{B_i}.
 \quad}                                                   \tag{3}
\]
Equivalently, using compatible canonical divisors,
\[
 K_{B_i}-q_i^*K_\Gamma=(D_\pi+B_i-C_\Gamma)|_{B_i}.    \tag{4}
\]
If a common smooth resolution \(\rho:\widehat Y\to Y\) is used to compute
source intersections, the corresponding divisor is
\[
 \widehat D_\pi
 =\rho^*D_\pi+(K_{\widehat Y}-\rho^*K_Y),\qquad
 \widehat C_\Gamma=\rho^*C_\Gamma
\]
on the locus where \(K_Y\) is Cartier. Thus the relative discrepancy and every
exceptional component of the full fiber transform enter the restricted
intersection. If \(Y\) is not Gorenstein at a center, this pullback formula
itself needs a separately justified canonical/index correction. These are
among the terms recorded in \(T^{\rm exc}\), and no bound for them is supplied.

The fiber correction in (3)--(4) is the full
\[
 B_i-C_\Gamma=(1-\epsilon_i)B_i-
                  \sum_{j\ne i}\epsilon_jB_j;
\]
it includes the self-multiplicity and every other component of the same
fiber. It cannot be dropped when a surface different is restricted to a
component.

Let \(\nu_i:\bar B_i\to B_i\), \(\nu_\Gamma:\bar\Gamma\to\Gamma\) be
the normalizations and \(\bar q_i:\bar B_i\to\bar\Gamma\) the induced finite
map. Let \(V_i\subset B_i\) be the open locus where the hypotheses for
(3)--(4) hold, and put \(U_i=\nu_i^{-1}(V_i)\). On \(V_i\), define the
normalization/conductor divisor \(C_i\) by
\[
 \nu_i^*\omega_{B_i}|_{U_i}\cong\omega_{\bar B_i}(C_i)|_{U_i}.
\]
For the plane curve \(\Gamma\), which is Gorenstein, define
\(C_\Gamma^{\rm cond}\) by
\[
 \nu_\Gamma^*\omega_\Gamma\cong
 \omega_{\bar\Gamma}(C_\Gamma^{\rm cond}).
\]
These are conductor corrections, not extra generic residue degrees. With
\(R_{\bar q_i}=\sum_{b\in\bar B_i}(e_b-1)[b]\) the full ramification
divisor on chosen smooth completions, pulling (4) through the normalizations
gives only the following restricted equality:
\[
 \boxed{\quad
 R_{\bar q_i}|_{U_i}\ \sim\
 \nu_i^*((D_\pi+B_i-C_\Gamma)|_{B_i})|_{U_i}
       - C_i|_{U_i} + (\bar q_i^*C_\Gamma^{\rm cond})|_{U_i}.
 \quad}                                                   \tag{5}
\]
Here \(\sim\) records compatible canonical-divisor choices. Formula (5) is
asserted only over the good locus \(V_i\): it does not give the correction at
points above the non-Gorenstein or non-Cartier locus, at points where the
normalization/conductor identity for \(B_i\) has not been established, or at
infinity outside a verified compactified good locus. To extend the comparison to a complete normalization, first fix compatible
divisorial representatives. Any extension then requires a boundary correction
supported on the omitted points; neither its coefficients nor the required
compactified conductor data are determined by the current carrier. These terms
must be computed before using global Riemann--Hurwitz. The restricted identity
is a local comparison, not an assertion that the global correction vanishes.

At the generic point of each actual \(B_j\mid\Gamma\), both surfaces are
regular and the residue extension is separable in characteristic zero. The
DVR different exponent is therefore \(\epsilon_j-1\). In (4) its coefficient
cancels against \(B_i-C_\Gamma\) along \(B_i\):
\[
 (\epsilon_i-1)+1-\epsilon_i=0.
\]
So the pointwise curve different is supported in the closed-point residue,
intersection, singularity, and conductor data represented by (5); it is not
the generic surface coefficient read in isolation.

## What is missing for a full m=7/m=9 use

The actual \(Y\) is normal, hence regular and Gorenstein at every codimension-one
point. Its non-Gorenstein locus is a finite set of closed points, but neither
carrier states that it avoids the marked \(B_i\), or that the \(B_i\) remain
Cartier at those points. The fibers can also be nonreduced: the reviewed m=7
marked-prime hypotheses give \(\epsilon_{M_i}=3,\delta_{M_i}=1\). The
coefficient three in \(g_i\circ\pi\) is this transverse pullback
multiplicity; the tame surface different exponent is \(\epsilon_{M_i}-1=2\).
The reviewed m=9 complete-sheet ledger retains all
\(T^{\rm ret},T^{\rm miss},T^{\rm exc}\) contacts but supplies no bounds for
them. Neither reviewed carrier provides the Gorenstein/Cartier local data and
conductor orders at every closed point needed to evaluate (5), nor the
projective infinity corrections for every \(B\).

**First missing condition:** source-specific control of the finite set where
\(Y\) is non-Gorenstein or a fiber component is non-Cartier, together with the
full conductor and infinity divisors for every normalized residue branch.
Without it, the valid unrestricted statement is (1) for the full fiber, not a
divisor identity on an individual normalized \(B\). Even if this missing data
were supplied, (5) is an identity, not an upper bound: the established
m=7 ledger \(\delta_Bd_i=3I_{i,B}+T_{i,B}\) and m=9 ledger
\(4\delta_B=3I_{i,B}+T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}\)
would still need an independent bound on the complete right sides.

## Hostile finite-normalization control

Finite flatness does not imply a Gorenstein finite map. Let
\(A=\mathbb C[s,t]^{\mu_3}\), where \(\mu_3\) acts by scalar
multiplication, and let \(R=\mathbb C[u,v]\) with \(u=s^3,v=t^3\). Then
\(A=R\oplus R a\oplus R b\), where \(a=s^2t,b=st^2\), and
\[
 a^2=ub,\qquad b^2=va,\qquad ab=uv.
\]
Thus \(A\) is a finite free normal domain of rank three over regular \(R\),
and is the integral closure of \(R\) in its fraction field. But the fiber over
\((u,v)=(0,0)\) is the Artin algebra
\(\mathbb C[a,b]/(a,b)^2\), whose socle has dimension two; it is not
Gorenstein. Hence the relative dualizing module is not invertible there.

For the marked line \(\Gamma=(u=0)\), the unique reduced fiber component
\(B\) has \(\epsilon_B=3,\delta_B=1\). On \(v\ne0\), put \(z=s/t\); then
\(A_v\cong\mathbb C[v,v^{-1},z]\), \(u=vz^3\), and the surface different is
\(D_\pi=2B\). The reduced curve map \(B\to\Gamma\) is an isomorphism, so
\(R_{\bar q}=0\), while \(C_\Gamma=3B\). Formula (4) gives
\(D_\pi+B-C_\Gamma=2B+B-3B=0\), exactly. At the origin \(B\) is not Cartier
and the relative dualizing module is not invertible, so the component formula
cannot be extended there by treating the Weil different as a Cartier divisor.
This is an algebraic finite-normalizer control, not a Keller source.

The existing DVR control \(\mathbb C[[s]]\subset\mathbb C[[u]]\),
\(s=u^N\), likewise allows arbitrary transverse index \(N\) and special-fiber\nlength \(N\). It confirms that the rank identity
\(\sum_B\epsilon_B\delta_B=\mu\), or flatness alone, supplies no uniform
capacity bound. Neither control refutes an additional theorem specific to the
original Keller plane.

## Consumer, information gain, and next test

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE` for the remaining m=7 and m=9
residue/contact profiles.

**Information beyond the closest controls:** the reviewed rank/conductor work
establishes the generic DVR sum and says closed-point conductor corrections do
not change δ. This result proves global finite flatness of the actual
normalization, gives base change of the full dualizing module and Kähler
different, and states exactly how surface duality becomes curve duality on the
Gorenstein-Cartier locus, including all fiber, branch, conductor, and infinity
terms. It also identifies the m=7 coefficient three as the transverse index, whose
codimension-one different exponent is two.

**First decisive test:** for each actual \(B\mid\Gamma_3\) in either carrier,
locate all points of \(B\) over the singular/non-Gorenstein locus of \(Y\),
compute whether each neighboring fiber component is Cartier there, and compute
the conductor and infinity divisors of \(\bar B\to\bar\Gamma_3\). Substitute
all terms in (5), retaining every branch. The result must add a bounded source
term beyond the already reviewed complete contact identities to help close the
consumer; reproducing those identities does not suffice.

**Nonclaims:** no Gorenstein assertion for all of \(Y\); no lci assertion for
\(\pi\); no componentwise base-change formula outside the stated locus; no
m=7/m=9 contact bound or exclusion; no row-8c admission and no JC2 conclusion.

**Primary references checked:** Stacks Project, *Commutative Algebra*, Lemma
10.128.1 (miracle flatness), tag [00R4](https://stacks.math.columbia.edu/tag/00R4);
*Dualizing Modules for Quasi-finite Ring Maps*, Lemma 49.2.5, tag
[0BT3](https://stacks.math.columbia.edu/tag/0BT3); *Discriminants and
Differents*, Definition 49.7.1 and Lemma 49.7.2, tags
[0BVV](https://stacks.math.columbia.edu/tag/0BVV) and
[0BVX](https://stacks.math.columbia.edu/tag/0BVX); and Section 49.12, tag
[0BWB](https://stacks.math.columbia.edu/tag/0BWB), for the lci comparison of
differents. Local literature inventory checked first; no matching Stacks
reference was present in `literature/`. Exact scope checked on 24 September
2026. The Hom base-change in (1) for possibly nonflat \(R'\) follows directly
because finite flat \(A\) is finite projective over \(R\).
