# G14 source critical values: finite-slice discriminant route

24 September 2026. **NARROWED.** The complete-source finite-slice length is
exact and branch-value blind. The carrier also gives a `Q`-operator
characteristic-polynomial interface, but no source identity here forces the
two smooth-fold values to coincide.

## Exact claim and source data

Assume an actual Keller pair `F=(P,Q)` has singleton complete nonproper
support `D`, with finite birational polynomial normalization
\(\nu:\mathbb A^1_t\to D\), \(p=P\circ\nu\), \(q=Q\circ\nu\), and
\((\deg p,\deg q)=(4,5)\). Retain every actual missing prime above `D`.
Let

\[
 \mathcal C_F=(A^\vee/A)\oplus A/I_Z,
 \qquad r=\operatorname{length}_{R_{\mathfrak p_D}}
                    (\mathcal C_F)_{\mathfrak p_D}
   =\sum_{Z_i\mapsto D} e_i f_i.
\]

The last equality is the project-local entire-boundary carrier formula; it
keeps both ramified and unramified missing sheets; here
\(\mathfrak p_D\subset R=\mathbb C[P,Q]\) is the prime of `D`. Write
\(\mathcal M=\Gamma(D,\mathcal C_F)\), with its natural
\(\mathbb C[P,Q]\)-module structure. Then:

1. \(D\to\mathbb A^1_P\) is finite of degree four.
2. \(\mathcal M\) is a free \(\mathbb C[P]\)-module of rank \(4r\), so for
   every \(a\in\mathbb C\), including a critical value,
   \[
      \dim_\mathbb C \mathcal M/(P-a)\mathcal M=4r. \tag{1}
   \]
3. If \(G(P,Y)\) is the monic minimal polynomial of \(Q\) over
   \(\mathbb C(P)\), then multiplication by \(Q\) on \(\mathcal M\) has
   characteristic polynomial
   \[
      \det(Y- Q\mid\mathcal M)=G(P,Y)^r. \tag{2}
   \]
   Here \(\deg_Y G=4\), and \(G\in\mathbb C[P,Y]\).

## Derivation

The normalization ring \(\mathbb C[t]\) is finite over \(\mathbb C[P]\),
since \(p(t)\) is a degree-four polynomial. The coordinate ring
\(\mathbb C[D]\subset\mathbb C[t]\) is therefore finite over
\(\mathbb C[P]\), and has generic rank four. The fixed carrier
\(\mathcal C_F\) is finite and pure of dimension one with support exactly
\(D\). If a nonzero polynomial in \(P\) killed a nonzero element of
\(\mathcal M\), the resulting submodule would be supported on finitely
many points because \(D\to\mathbb A^1_P\) is finite. Purity forbids such a
submodule. Thus \(\mathcal M\) is torsion-free over the PID
\(\mathbb C[P]\), hence free. Its generic rank is four times the generic
carrier length \(r\), proving (1).

Over \(\mathbb C(P)\), the carrier has a composition series of length \(r\)
whose factors are the degree-four field \(\mathbb C(D)=\mathbb C(P,Q)\).
Multiplication by `Q` on one such factor has characteristic polynomial
`G`; on the full carrier it has `G^r`. Since \(\mathcal M\) is free,
its characteristic polynomial has coefficients in \(\mathbb C[P]\),
giving (2) globally. This retains the full `Q`-action and all primes
through the single integer \(r\).

At a marked smooth simple fold `v=(a,b)` on `D`, `P-a` has order two
in the local parameter on `D`. The pure carrier has cycle `r[D]`, so
its local intersection length with `P=a` is `r*2=2r`. If two
distinct smooth folds with distinct `Q`-coordinates share `a`, they
contribute `2r+2r=4r`. If the fold values are distinct, each
corresponding slice has one known contribution `2r`, and all remaining
points over that `a` contribute the other `2r` in total. Thus (1) is
compatible with both incidence patterns; it cannot force their equality.

## Discriminant and first gap

For generic `P`, let `t_1,...,t_4` be the roots of
\(p(t)-P\). Birationality gives
\(G(P,Y)=\prod_i(Y-q(t_i))\). Consequently

\[
 \operatorname{Disc}_Y G(P,Y)
 =c\,\operatorname{Disc}_t(p(t)-P)
   \prod_{i<j}\left(\frac{q(t_i)-q(t_j)}{t_i-t_j}\right)^2,
 \qquad c\in\mathbb C^* . \tag{3}
\]

The product is symmetric in the roots and hence a polynomial in `P`.
With the three simple critical points `c_0,c_1,c_2` of `p`,
\[
 \operatorname{Disc}_t(p(t)-P)=c'\prod_{j=0}^2(P-p(c_j)),
 \qquad c'\in\mathbb C^* .
\]
The desired fold equality is the repeated root of the **marked fold
factor** `(P-p(c_1))(P-p(c_2))`. The second factor in (3) also records
equal-`Q` contacts of distinct normalization points, so its zeros can
confound the unlabelled projected discriminant. Equation (2) supplies the
whole-source `Q`-operator, but neither it nor the fixed rank (1) imposes
a repeated root in the marked fold factor.

The first unsupported bridge is a source theorem constraining
\(\operatorname{Disc}_t(p(t)-P)\), or separating its marked fold factor
from the contact factor in (3), using
\(dP\wedge dQ=\kappa\,dx\wedge dy\). The scalar fiber length (1) only
counts intersection multiplicity over `P`; it forgets how those points
are distributed among distinct `Q`-values. This is a scoped no-go for
the total-slice-length route, not a claim that the full source module or
Jacobian has no stronger discriminant constraint.

## Surviving conditional suffix

If a separate actual-source argument proves the two marked smooth folds
have a common `P`-value, the reviewed G14 consumer remains available under
its existing isolated-`A4`, finite-contact, and full source-action
hypotheses. This packet proves none of those admissions and gives no actual
Keller realization of either fold-value pattern. The reviewed distinct-fold
component control remains only a component-level control.

## Sharpness handoff

- `sharpness_before`: L2, an exact source-global critical-value bridge is
  missing.
- `sharpness_after`: L2, now with the missing relation localized to the
  marked normalization discriminant rather than total fiber length.
- `information_removed`: the complete carrier's P-slice length is always
  `4r`, so that scalar conservation law cannot distinguish coincident from
  separate fold values. The carrier's Q-action has the exact characteristic
  polynomial `G^r`.
- `wall`: approaching. Any theorem forcing the marked fold factor to repeat
  would be close to the desired G14 profile admission; equivalence is not
  proved.
- `next_test`: derive the divisor of the Q-multiplication discriminant of
  the actual carrier, retain its local factors at every actual prime and
  contact point, and compare it with the normalization discriminant and
  the complete Jacobian divisor. Determine whether this yields a constraint
  on the marked fold factor after removing the contact factor in (3).
