# Residue degree modulo three: exact descent and the actual-source gap

24 September 2026. **AUTHOR-PROOF; no independent review.** The actual
marked residue degrees are not classified modulo three by the reviewed
source results. A precise conditional descent lemma is available, but the
known order-three branch at a marked root is not enough to invoke it.

## Frozen carrier and notation

Keep the one actual Keller source and its unchanged finite normalizer
\(X=\mathbb A^2_{x,y}\hookrightarrow Y\xrightarrow{\pi}
\mathbb A^2_{P,Q}\), with \(J(P,Q)=1\). For every actual prime
\(B\mid\Gamma_3\), write
\[
 \epsilon_B=\operatorname{ord}_B(\pi^*f_{\Gamma_3}),\qquad
 \delta_B=\deg(q_B:\widetilde B\to\widetilde\Gamma_3),\qquad
 e_b=e_b(q_B),\qquad s_B=\operatorname{ord}_B(xy)\in\mathbb Z.
\]
Here \(s_B\) is the queue's signed \(a_B=v_B(xy)\) source exponent; it is
not the generic coefficient \(\epsilon_B\), residue degree \(\delta_B\),
or pointwise ramification \(e_b\). The generic DVR identity is
\(\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B\). The two marked simple-root
points \(\alpha_i\in Z_i\) lie on actual primes \(B_i\) which the reviewed
adapter proves are **retained**: \(\epsilon_{B_i}=1\). Their signed
\(s_{B_i}\) values are not computed here and are not inserted into the DVR
sum. At their specified points
\(b_i\mapsto\alpha_i\), it gives
\[
 (m_i(\alpha_i),\ e_{b_i},\ I(B_i,M_i),\rho,\beta,T)=(1,3,1,2,0,0),
 \qquad \delta_{B_i}\ge3.
\]
The two primes may coincide or differ. The missing-prime marked-crossing
exclusion applies to its stated missing/boundary profile; it does not turn
these retained primes into missing ones. Exceptional divisors are not
generic primes in the \(\mu\)-sum, but their complete contact terms remain
in the local divisor sums below. Every other actual prime keeps its own
retained/missing status, signed \(s_B\), \(\epsilon_B\), and \(\delta_B\);
no sign is assigned, canceled, or transferred between primes.

## Exact prime-to-three transfer lemma

Let \(q:C\to\mathbb P^1\) be a finite map of smooth projective curves over
\(\mathbb C\), of degree \(\delta\). For a target point \(\alpha\), let
\(m\ge1\), and let \(e_b\) be the ramification indices at all points
\(b\in q^{-1}(\alpha)\). Then
\[
 q^*(m[\alpha])=\sum_{b\mapsto\alpha}m e_b[b],\qquad
 \sum_{b\mapsto\alpha}e_b=\delta.
\]
If every coefficient of \(q^*(m[\alpha])\) is divisible by three and
\(3\nmid\delta\), then \(3\mid m\). Indeed,
\(q_*q^*(m[\alpha])=\delta m[\alpha]\); pushforward preserves divisibility
by three, and \(\delta\) is a unit modulo three.

The exact fiberwise condition is slightly sharper: it suffices that some
\(b\mapsto\alpha\) has \(3\nmid e_b\). Thus coprimality of \(\delta\) is a
sufficient condition at **every** target point, since otherwise all the
\(e_b\) would be divisible by three and their sum \(\delta\) would be too.
If \(3\mid\delta\), transfer can still work when a fiber has such a unit
index; divisibility of \(\delta\) alone decides nothing about its individual
fibers.

For the actual normalizer, the reviewed complete divisor restriction says
that at every root \(\alpha\in Z_i\) and every \(b\in q_B^{-1}(\alpha)\),
\[
 S_{i,B,b}:=\sum_{D\ni b}c_{i,D}I_b(C_B,D)
       =e_b m_i(\alpha),\qquad
 \sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}=4\delta_B.
\]
Here every retained, missing, and exceptional divisor term \(D\), with its
full coefficient \(c_{i,D}\), remains in the sum. Applying the lemma: if
\(3\nmid\delta_B\) and **all** the \(S_{i,B,b}\) over a fixed root are
divisible by three, then \(3\mid m_i(\alpha)\). The same conclusion holds
when \(3\mid\delta_B\) but that root fiber has at least one index not
divisible by three.

## What this implies—and does not imply—for the marked source

The actual data give only the one distinguished point \(b_i\) in each
marked root fiber, with \(m_i(\alpha_i)=1\), \(e_{b_i}=3\), and
\(S_{i,B_i,b_i}=3\). This single divisible coefficient does **not** satisfy
the lemma's all-points hypothesis. It does not imply that the downstairs
root multiplicity is divisible by three: it is known to be one.

There is a useful converse consequence if an actual marked \(\delta_{B_i}\)
were coprime to three. Since \(e_{b_i}=3\), the rest of that same fiber has
ramification-index sum \(\delta_{B_i}-3\), which is positive and not
divisible by three. Hence it contains a point \(b'\ne b_i\) with
\(3\nmid e_{b'}\). At this simple root,
\(S_{i,B_i,b'}=e_{b'}\not\equiv0\pmod3\). Thus a prime-to-three degree
would force an additional nontriply weighted contact over each marked root;
it would not erase the marked index-three branch. The center and divisor
category of \(b'\) are not determined: if it lies in \(X\), étaleness gives
\(e_{b'}=1\); if it lies on the boundary, its missing and exceptional
contact terms must still be counted.

Because the m=9 root multiplicities are \((2,1,1)\) for \(Z_0\) and
\((1,1,1,1)\) for \(Z_1\), every \(m_i(\alpha)\) is a unit modulo three.
Consequently, for any actual \(B\mid\Gamma_3\) with \(3\nmid\delta_B\),
each root fiber has at least one nondivisible contact \(S_{i,B,b}\). The
complete per-prime sum is still exactly \(4\delta_B\equiv\delta_B\pmod3\);
the named \(M_0,M_1\) terms contribute zero modulo three, and all remaining
retained, missing, and exceptional terms must account for the nonzero
residue. This is a necessary incidence constraint, not a contradiction.

No reviewed actual-source input determines whether any \(\delta_{B_i}\) is
coprime to three. The only degree conclusions are \(\delta_{B_i}\ge3\),
the retained generic coefficients \(\epsilon_{B_i}=1\), and the full sum
\(\mu=\sum_B\epsilon_B\delta_B\). If \(B_0=B_1\), one actual degree appears
once in this sum and has the two marked fibers; if they differ, both
degrees appear as separate retained terms. There is no supplied value or
congruence for \(\mu\) that fixes either residue degree modulo three.
The resulting lower bounds are only bookkeeping: in the same-prime case,
\(\mu\ge\delta_{B_0}\ge3\) (and \(\mu\ge4\) if that degree is coprime
to three); in the distinct-prime case, \(\mu\ge\delta_{B_0}+\delta_{B_1}\ge6\),
increasing to at least seven if one degree is coprime and eight if both are.
Other actual primes retain their own signed \(s_B\), generic coefficient
\(\epsilon_B\), and \(\delta_B\); every exceptional contact remains in
\(S\). Do not use the missing-prime \(\epsilon_B\ge4\) boundary estimate
for these retained \(\epsilon_B=1\) terms. The signed \(s_B\) data are
outside this transfer lemma and remain untouched.

## Sharp curve-level controls and scope

The local ramification data permit coprime degrees. For distinct marked
values \(\alpha_0,\alpha_1\), put \(\kappa=\alpha_1-\alpha_0\ne0\) and
\[
 q(u)=\alpha_0+\kappa(6u^5-15u^4+10u^3).
\]
This polynomial has degree \(5\), and
\[
 q-\alpha_0=\kappa u^3(6u^2-15u+10),\quad
 q-\alpha_1=\kappa(u-1)^3(6u^2+3u+1),\quad
 q'=30\kappa u^2(u-1)^2.
\]
Both quadratics have discriminant \(-15\). Thus the two marked fibers each
have indices \((3,1,1)\), while \(\delta=5\) is coprime to three. Riemann--
Hurwitz is exact: the finite indices at 0 and 1 contribute \(2+2\), the
point at infinity contributes \(4\), and \(8=2\delta-2\). This shows that
even the same-residue-map, two-mark local/RH data do not force
\(3\mid\delta_B\). It is only a curve cover, not the residue map of the
actual finite normalizer.

Conversely, \(q(u)=\alpha+u^3\) has \(\delta=3\) and a single marked index
three, so \(m=1\) pulls back to \(3[b]\). This shows why the descent lemma
needs coprimality or a unit ramification index in each fiber. Neither curve
example supplies the actual open plane source, same normalizer, full
Jacobian, all prime placements, or complete source divisor ledger.

**First missing adapter:** determine the actual \(\delta_{B_i}\) and the
full ramification/contact partition of every marked root fiber in the same
\((F,Y,\pi)\), preserving retained/missing/exceptional status and every
coefficient. A positive result must show either a unit ramification index
plus divisibility of all contacts in a fiber, or another source-global
restriction that constrains \(\delta_B\) and the residual contact. A
degree congruence alone does not prove the conditional cube factorization.

**Consumer:** refine the m=9 all-root incidence ledger. The useful test is
not “is one known contact 3?” but “where are the required nonzero modulo-three
contacts on each actual root fiber?”

**Next test and return condition:** on the fixed \((F,Y,\pi)\), compute or
constrain each marked \(\delta_{B_i}\), then list every point and index above
each root and split its \(S_{i,B_i,b}\) into retained, missing, and
exceptional terms with the signed \(s_B\) ledger kept separate. In the
coprime case, identify the forced additional unit-index point on each marked
fiber and its actual center. In the noncoprime case, test whether a unit
index still exists in the specific fiber. Return only an actual-source
restriction, complete same-normalizer incidence table, or exact obstruction;
another abstract cover does not advance this capsule.

**Falsifier for a proposed transfer:** a fiber with \(m=1\), all pullback
coefficients divisible by three, and every ramification index divisible by
three; then \(3\mid\delta\), and downstairs divisibility need not follow.
For the local marked profile, the degree-three map above is such a control.
For a proposed prime-to-three conclusion, a same-normalizer source with
\(3\nmid\delta_B\) and a marked e=3 point must exhibit another
nondivisible contact in that fiber; failure to account for it falsifies the
incidence table.

**Sharpness:** before this packet, the order-three marked pullback could be
mistaken for a downstairs triplicity conclusion or for \(3\mid\delta_B\).
After it, descent is exact under the all-branches/fiberwise hypothesis, but
neither actual degree residues nor the required full-fiber divisibility is
known. The m=9 node remains open.
