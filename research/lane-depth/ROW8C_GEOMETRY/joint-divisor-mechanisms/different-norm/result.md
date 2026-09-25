# Norm of the different on the two row-8c carriers

**Disposition: NARROWED; no new source bound.** The generic surface norm of
the different gives an exact discriminant coefficient, and the normalized
curve different gives the already reviewed Riemann–Hurwitz budget. On the
Gorenstein–Cartier locus, adjunction relates them only after all fiber
intersections and conductor corrections are retained. The actual carriers do
not supply bounds for those terms, so this does not improve the complete
principal-divisor ledgers or close `NORMALIZER_DIVISOR_BRIDGE`.

**Exact claim:** (1) is the full codimension-one norm/discriminant identity;
(2)–(3) are the full normalized curve different and principal-divisor
identities; and (5)–(7) give the component comparison only on the reviewed
good locus, with its signed completion correction left explicit. No
component formula is asserted globally and no upper bound for \(T_{i,B}\),
\(\delta_B\), or \(\mu\) follows.

## Frozen source and scope

Fix the same hypothetical polynomial Keller pair
\(F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2_{P,Q}\), \(J(P,Q)=1\),
\(R=\mathbb C[P,Q]\), \(K=\operatorname{Frac}R\),
\(L=\mathbb C(x,y)\), \(\mu=[L:K]\), and the actual finite normalizer
\(\pi:Y=\operatorname{Spec}A\to T=\operatorname{Spec}R\), with the same
retained open \(X=\mathbb A^2_{x,y}\). All actual retained and missing primes
are included below. The exact input files and byte hashes are in `freeze.json`.

For an actual missing prime \(B\to\Gamma_3\), the reviewed source completion
gives \(\widetilde B\simeq\mathbb P^1\) and
\(\widetilde\Gamma_3\simeq\mathbb A^1\), so its induced finite map extends to
\(\bar q_B:\mathbb P^1\to\mathbb P^1\) of degree \(\delta_B\). Keep
separate the target-generic transverse index \(\epsilon_D\), residue degree
\(\delta_D=[\mathbb C(D):\mathbb C(\Gamma)]\), and pointwise curve index
\(e_b(\bar q_B)\).

## The two norm identities

Localize at the generic point of any target curve \(\Gamma\). The finite flat
normal algebra is semilocal of dimension one, and each local factor is a DVR.
In characteristic zero its residue extension is separable, so the different
exponent at \(D\mid\Gamma\) is \(\epsilon_D-1\). The codimension-one
valuation of the discriminant (equivalently the norm of this DVR different)
is therefore
\[
 v_\Gamma(\operatorname{Disc}(A/R))
   =\sum_{D\mid\Gamma}\delta_D(\epsilon_D-1)
   =\mu-\sum_{D\mid\Gamma}\delta_D,                 \tag{1}
\]
using the full generic-fiber rank identity
\(\mu=\sum_{D\mid\Gamma}\epsilon_D\delta_D\). Every prime over
\(\Gamma\), retained or missing, occurs. For each named \(M_i\) over its own
\(\Gamma_i\), the reviewed \((\epsilon,\delta)=(3,1)\) contributes \(2\)
to (1); it does not determine the other summands. The value of \(\mu\) and
the remaining \(\delta_D\) are not bounded here. In particular, the
coefficient in (1) is not the pointwise different of \(q_B\).

For the curve map, let \(R_{q_B}=\sum_b(e_b-1)[b]\) on the full projective
normalization. Riemann–Hurwitz gives
\[
 \deg R_{q_B}=2\delta_B-2,
 \qquad
 \operatorname{Nm}_{q_B}(R_{q_B})
  =\sum_{\alpha\in\mathbb P^1}
       \Bigl(\sum_{b\mapsto\alpha}(e_b-1)\Bigr)[\alpha].       \tag{2}
\]
Thus finite-root ramification, other finite ramification, and ramification
above target infinity sum to exactly \(2\delta_B-2\). For either marked
output \(g_i\), with \(\varphi_i=g_i\circ\nu_3\) and
\(m_i(\alpha)=\operatorname{ord}_\alpha\varphi_i\), the full pullback and
source-divisor correspondence is
\[
 \operatorname{ord}_b((g_i\circ\pi)|_{\widetilde B})
   =m_i(\alpha)e_b
   =S_{i,B,b},\qquad
 S_{i,B,b}:=\sum_{D'\ni b}m_{i,D'}I_b(\widetilde B,D'),
 \qquad
 \sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}
   =\delta_B\deg\varphi_i.                                  \tag{3}
\]
The last sum keeps every retained-source, missing, and exceptional component
with its full coefficient. Equations (2) and (3) are the reviewed
Riemann–Hurwitz and principal-divisor identities, now written with the norm
and infinity term visible.

Let \(\overline{\widetilde\Gamma}_3\simeq\mathbb P^1\) be the target
completion and write \(d_i=\deg\varphi_i\). The complete principal-divisor
identities on the projective target and source are
\[
 \operatorname{div}_{\overline{\widetilde\Gamma}_3}(\varphi_i)
   =\sum_{\alpha\in Z_i}m_i(\alpha)[\alpha]-d_i[\infty],
 \qquad
 \operatorname{div}_{\widetilde B}(\varphi_i\circ\bar q_B)
   =\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}
       m_i(\alpha)e_b[b]-d_i\bar q_B^*[\infty]
   =\operatorname{div}_{\widetilde B}((g_i\circ\pi)|_{\widetilde B}).
\]
The pullback \(\bar q_B^*[\infty]\) includes every source point over target
infinity with its full ramification multiplicity; the finite-root degree sum
in (3) is unchanged.

## Adjunction with every correction retained

On the locus where \(Y\) is Gorenstein, every component of the fiber is
Cartier, and \(\Gamma\) is Gorenstein, write the **whole** fiber as
\(C_\Gamma=\pi^*\Gamma=\sum_j\epsilon_jB_j\) and put
\(D_\pi=K_Y-\pi^*K_T\). Cartier adjunction gives
\[
 K_{B_i}-q_i^*K_\Gamma=(D_\pi+B_i-C_\Gamma)|_{B_i}.             \tag{4}
\]
After normalizing, define the source and target conductor divisors by
\(\nu_i^*\omega_{B_i}=\omega_{\widetilde B_i}(C_i)\) and
\(\nu_\Gamma^*\omega_\Gamma
 =\omega_{\widetilde\Gamma}(C_\Gamma^{\rm cond})\). The established
identity on the good locus \(U_i\) is only
\[
 R_{\bar q_i}|_{U_i}\sim
 \nu_i^*((D_\pi+B_i-C_\Gamma)|_{B_i})|_{U_i}
 -C_i|_{U_i}+\bar q_i^*C_\Gamma^{\rm cond}|_{U_i}.             \tag{5}
\]
It is not asserted at points over the non-Gorenstein or non-Cartier locus,
where the conductor identity is not established, or at unverified infinity
points. On a common smooth resolution, use the full transform
\(\widehat D_\pi=\rho^*D_\pi+(K_{\widehat Y}-\rho^*K_Y)\) where defined,
and \(\widehat C_\Gamma=\rho^*C_\Gamma\). Every exceptional coefficient
and every component of this total fiber remains in (5).

Choose divisorial extensions \(\overline C_B\) and
\(\overline C_\Gamma^{\rm cond}\) of the conductor divisors known on
\(U_i\). For these choices, denote by \(\Xi_B\) the signed correction
supported outside \(U_i\) needed to extend (5) to the completed branches.
It includes the unknown conductor coefficients at omitted points, the
non-Gorenstein/non-Cartier and resolution corrections, and every source or
target-infinity term not represented on \(U_i\). Thus \(\Xi_B\) is a
remainder relative to the chosen extensions, not an additional assumed-zero
divisor. With the full transformed intersection supplied, taking degrees
would give
\[
 R_{\bar q_B}\sim
 \overline{(\widehat D_\pi+\widehat B-\widehat C_\Gamma)|_{\widehat B}}
 -\overline C_B+\bar q_B^*\overline C_\Gamma^{\rm cond}+\Xi_B,
\]
\[
 2\delta_B-2
 =\deg\bigl((\widehat D_\pi+\widehat B-\widehat C_\Gamma)
                   |_{\widehat B}\bigr)
  -\deg\overline C_B+\delta_B\deg\overline C_\Gamma^{\rm cond}
  +\deg\Xi_B.                                                \tag{6}
\]
Here \(\deg\Xi_B\) is signed and unknown; it is not set to zero. On the good
locus the first degree in (6) expands, with all completions understood, as
\[
 -\sum_{E\ne B,\,\pi(E)=\Gamma} I(\widehat B,\widehat E)
 +\sum_{\pi(E)\ne\Gamma}(\epsilon_E-1)I(\widehat B,\widehat E)
 +\sum_{F\ \mathrm{exceptional}} a_F I(\widehat B,F).         \tag{7}
\]
The first sum includes every other retained or missing component of the
same fiber. The selected component's generic coefficient cancels exactly:
\((\epsilon_B-1)+1-\epsilon_B=0\); each other generic component of that
fiber has coefficient \((\epsilon_E-1)-\epsilon_E=-1\), including a
retained component with \(\epsilon_E=1\). The second sum includes all
ramification intersections over other target curves. The signed \(a_F\)
records the full discrepancy minus transformed-fiber coefficient on each
resolution exceptional component. All intersection sums include finite and
infinity points.

Formula (6) exposes the missing data; it does not bound either side. The
source supplies neither the complete \(\Xi_B\) and conductor degrees nor an
upper bound for the positive other-fiber different contacts in (7), and the
negative same-fiber, conductor, and exceptional terms cannot be discarded.
Finite flatness alone gives no global component formula: the finite-flat
normal hostile control has \((\epsilon,\delta)=(3,1)\) and surface different
exponent \(2\), but its reduced normalized curve map is an isomorphism with
curve different zero at a non-Gorenstein, non-Cartier point.

## Carrier-by-carrier check

**m=7.** The exact full ledger remains
\[
 \delta_Bd_i=3I_{i,B}+T_{i,B},
\]
where \(T_{i,B}\) contains every retained-source, other-missing, and
exceptional contact. On a good crossing with an actual divisor \(D\) over
\(\Gamma_i\), its different contact has coefficient
\((\epsilon_D-1)I(B,D)=\epsilon_DI(B,D)-I(B,D)\). Thus the different
reweights the complete contact by subtracting the unweighted incidence count;
it does not eliminate \(T_{i,B}\). On a resolution the exact discrepancy
and exceptional contributions in (7) must also be retained. The line
identity \(g_1-g_0=c(P-x_*)\) still has degree \(2n\delta_B\), but its
zeros need not lie on either cubic zero divisor. The reviewed two-output
Wronskian adds its stated \(\mu\)-dependent aggregate identities, not a
source-independent bound on these terms.

**m=9.** Both outputs remain degree four in the reviewed frame, so the full
ledger is
\[
 4\delta_B=3I_{i,B}+T^{\rm ret}_{i,B}
                    +T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}.
\]
For an actual missing \(B\to\Gamma_3\), the reviewed actual-prime separation
forces the finite marked incidence \(I_{i,B}=0\). This removes that named
term only; retained-source and contracted-exceptional contacts and all other
root, branch, and infinity contributions remain. The earlier two-distinct-
missing-prime marked-crossing profile and its conditional \(\mu\ge24\) cost
have no actual-source antecedent here and are not used. Equation (1) still
sums all primes over each target curve, including retained ones.

Neither specialization turns (6)–(7) into a bound beyond the displayed
complete contact ledgers and (2). In particular, the norm formula does not
identify \(\epsilon_D\), \(\delta_D\), \(e_b\), branch count, conductor order,
and intersection multiplicity; they remain distinct data.

## Closest hostile controls, gap, and next test

The rational degree-three control
\(q(u)=a+(b-a)u^3/(u^3+1)\) has two selected finite index-three fibers,
other selected simple roots unramified, and full ramification \(4=2\cdot3-2\).
It satisfies the curve norm/Riemann–Hurwitz identity but blocks inferring
all-root triplicity from the norm budget. The m=7 target curve
\((p,q)=(z^2,z^3+z)\) has cubic restrictions of degree four while the
\(P=x_*\) line zeros are not cubic zeros; it blocks substituting the line
divisor for either principal divisor. These are target-only controls, not
actual Keller sources. The finite-flat non-Gorenstein control above blocks
extending (5) over bad points by assumption.

**First missing implication:** use of (5) as a complete global divisor
identity, or omission of any signed/conductor/infinity term in (6)–(7).
Even after the component formula is globally repaired, the first missing
source input is a bound on the complete transformed intersection and
\(\Xi_B\) strong enough to constrain \(T_{i,B}\) or \(\delta_B\). No
such bound follows from the current carrier evidence.

**Falsifier:** a fresh exact same-source computation of every term in
(6)–(7) that implies a source-valid bound beyond (2)–(3) and the m=7/m=9
contact ledgers. Any claim that the bare curve norm gives all-root triplicity
is already falsified by the rational degree-three control above.

**Information removed by the shortcut:** it would collapse \(\epsilon_D\),
\(\delta_D\), and \(e_b\); omit other fiber components and retained
contacts; replace the full resolution by generic DVR coefficients; and set
unknown conductors, discrepancies, finite omitted points, or infinity
corrections to zero.

**Repair:** keep (1)–(7), each residue branch separately, and an explicit
signed correction for every omitted point. A new bound requires source
control of those complete terms.

**Sharpness:** L2 before, L3 after. The exact norm and completed degree
identity now expose a quantitative signed residual condition; they remove no
actual source class. **Wall:** unknown; no equivalence or parent closure is
proved.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE`.

**Next test:** for each actual \(B\to\Gamma_3\), compute the entire pointwise
ramification divisor of \(\bar q_B\), including infinity; the intersections
with every retained, missing, and exceptional component over both \(\Gamma_i\)
and \(\Gamma_3\); the good-locus conductor divisors; and the signed bad-point
and resolution corrections. Then substitute into (6) without pooling primes.
For m=9 keep the separated \(M_i\) incidences zero; for m=7 retain the full
\(3I_{i,B}+T_{i,B}\) ledger. A useful outcome must give a new bound on its
complete residual, not only reproduce the principal-divisor equality.

## Source references

The local literature inventory was checked first; no Stacks Project copy was
present under `literature/`. Primary statements checked at the current Stacks
Project version: [Lemma 49.2.5, tag 0BT3](https://stacks.math.columbia.edu/tag/0BT3)
for flat base change of finite dualizing modules; [Definition 49.7.1, tag
0BVV](https://stacks.math.columbia.edu/tag/0BVV) and [Lemma 49.7.2, tag
0BVX](https://stacks.math.columbia.edu/tag/0BVX) for the Kähler different
and its base change; and [Section 49.12, tag
0BWB](https://stacks.math.columbia.edu/tag/0BWB) for comparison of the Kähler
and duality differents under the stated flat lci hypotheses. None supplies
the missing Gorenstein, Cartier, conductor, or infinity data for these
carriers.
