# Independent Luna Max review: m=7 normalized-fibre incidence

**VERDICT: PASS (independent pass with scope).** The pointwise incidence
trichotomy and coefficientwise paired residual identity follow under the
frozen actual m=7 carrier and the stated common embedded resolution. The
candidate does not evaluate a numerical B/V/E table for a particular Keller
source, and it does not claim that it does.

## Reviewed scope and freeze

The reviewed claim is conditional on an actual original polynomial Keller
pair in the split-chart m=7 carrier, its finite normalizer and retained open
original plane, both actual marked primes, every actual B over the distinct
third component, and the common-frame equations in the result. It covers the
normalized line scheme on each such B and its local residual orders. It does
not admit an arbitrary row-8c carrier.

The freeze pins base 5c9c0c366e59439176a9131c6fcb939174ffd7f8; the observed
worktree HEAD is 8a44db0c56751685010244fb8eb0c421b243ad39. The candidate
result hash matches 34c03b36fc7d7c1ecc646a392741059f1c6a3d1f8cb59ca9b885d99580b9c982,
and the patch hash matches
5a98ce835267546ca5d536d9732372fe4d3d82992a29538fe30da07bec6e856e.
All 26 inputs listed at the frozen base match their SHA-256 hashes. The
separately listed worktree-only actual-incidence review input also matches.
I found no freeze mismatch.

## Audit

1. **Carrier, maps, and m=7 equations.** The result keeps
   R0=C[P,Q] inside S=C[x,y], the function fields K and L, the integral
   closure A, the finite normalizer Y, and the actual Keller lift from the
   retained open plane. It distinguishes the full degree mu=[L:K] from
   delta_B, the degree of the finite map from normalized B to normalized
   Gamma3. The Chau degrees 2n and 3n, common leading ratio, and
   nonconstant P-coordinate make Delta_B and each h_i nonzero. Direct
   expansion of the displayed cubics gives g1-g0=c(P-x*) with
   c=lambda^2 d A_m7; d and A_m7 are nonzero in this stratum. The quadratic
   R retains a possible double root.

2. **Source-valid noncomponents.** Gamma3 differs from the line P=x* and
   both marked curves, so B is not a component of Delta or either cubic
   pullback. Finiteness sends every nonexceptional prime over P=x* onto that
   line; its Q-coordinate is nonconstant, so R(Q) is not identically zero
   there. The retained affine fibre is smooth and reduced because J(P,Q)=1,
   and Q is nonconstant and etale on each of its components. Thus neither a
   retained fibre component nor a vertical prime is a component of either
   cubic pullback. The named marked component M_i has coefficient three in
   div(h_i) and is not a component of Delta. These are the needed source
   hypotheses; the target equations alone would not supply them.

3. **Full-normalizer and normalized-prime ideals.** Polynomial division
   gives h_i=R(Q)+Delta k_i, and h1-h0=c Delta. Since c is a unit,
   (Delta,h_i)=(Delta,R(Q))=(h0,h1) in the full normalizer ring. Restriction
   to B and pullback to its normalization preserve these equalities. The
   local rings on normalized B are DVRs, so ideal colength is the minimum
   of the two orders. This proves min(u0,u1)=ell and u_i>=ell, including
   the double-root case. No full-divisor equality is inferred.

4. **Common resolution and incidence cases.** On the stated common SNC
   resolution, a line point with r>0 has B, a Delta-support component, and
   support from each h_i. SNC forces these latter supports to be the same.
   It cannot be a nonexceptional vertical or affine-fibre component, nor a
   marked M_i, so it is exceptional. A strict fibre label there would give
   three support components with B and the cubic divisor; hence the label
   set is empty. The complete line order is retained as kappa=s, with no
   vertical term and m_i=0. The DVR orders then give (u0,u1)=(r,r) if r<s,
   and min(u0,u1)=s with each u_i>=s if r>=s.

   If r=0, both cubics are units on normalized B and tau_i=0. A strict
   fibre label, if present, is unique; SNC makes its contact transverse and
   its reduced fibre coefficient gives s=1 and kappa=0. If no label is
   present, the full line formula gives kappa=s, retaining vertical-missing
   and exceptional terms. If s=0, h1-h0=c Delta prevents both cubic orders
   from being positive, so min(tau0,tau1)=ell=0. The labels are defined by
   meeting at the same point above Y; equality of target values alone is
   never used as incidence.

5. **Residual identity and length bound.** In the root case tau_i=u_i;
   the nonroot line case has both tau_i zero. Together with s=0 this proves
   coefficientwise min(tau0,tau1)=ell at every point. Summing
   nonnegative coefficients proves T_i,B>=L_B and
   T_0,B+T_1,B>=2L_B. The degree L_B is a length on normalized B and is
   bounded by deg div_0(Delta_B)=2n delta_B. No upper bound on T_i,B or
   source-uniform bound follows.

6. **Ledger distinctions and signs.** The result keeps the marked
   coefficient 3, every other retained-source, missing, and exceptional
   component in tau, every vertical-missing and exceptional coefficient
   in kappa, and every sign of a_B. It keeps delta_B separate from mu,
   root multiplicity m_omega separate from B-branch order e_b, fibre
   boundary order e_j,gamma separate from both R(Q_B)'s order and B/fibre
   contact, and normalized-branch length separate from singular-curve
   quotient length. The conductor correction is explicitly left in place.
   Projective infinity contributions are not relabelled as finite points.

7. **Controls.** The identity-normalizer control with
   p=z^2, q=z^3+z has line roots z^2=-1/3 and R(q)=g0=g1=-1/9 there,
   giving the nonroot placement. In the second control, omega^2=-1/27,
   a=1/(6 omega), p=-1/3+z+z^2, q=omega+a z+z^3; at z=0 the stated
   expansions give (s,r,ell)=(1,1,1) and (u0,u1)=(2,1). Its normalization
   claim is supported by z being integral over C[p,q] and the two generic
   preimages under p having distinct q-values. The stated blowups retain
   the exceptional line contribution. Both controls have identity
   normalizer but source U=Y minus Gamma3, not the original affine plane;
   the second also lacks the marked-prime roster. They check local
   placements only and are not Keller-source counterexamples.

## First remaining gap and task overlap

**FIRST BAD BRIDGE: none within the stated conditional pointwise theorem.**
The first unresolved source step is an evaluated actual common-resolution
incidence vector: the particular same-point fibre labels and the actual
vertical and exceptional coefficients/contacts for every actual B and line
point. The result gives the forced trichotomy, but not those source-specific
values. At root-valued line points it fixes the whole Delta order as
exceptional; it does not bound the corresponding exceptional cubic orders
when r>=s, nor off-line cubic residuals. Those inputs are still needed for
any source-level upper bound.

This is not the same target as the Wronskian-divisor task. That task seeks a
bound on the complete first nonzero transverse coefficient and its different,
conductor, exceptional, finite-branch, and infinity corrections, then asks
whether it controls the full residual ledger. The root-point exceptional
contact vector here may overlap with those correction terms, but it is a
separate local incidence datum and cannot be replaced by a Wronskian bound
without a proved map. The closer existing overlap is the open actual
B/V/E branch-table work: this continuation should be treated as a sharper
root-point follow-up to that incidence table, not as a duplicate broad
Wronskian attack.

## Conditional suffix and nonclaims

The full ideal identities, normalized local-length formulas, root/nonroot
incidence trichotomy, complete line correction formula, coefficientwise
residual identity, and lower bounds all survive on the frozen carrier.
No evaluated incidence table for a particular source, uniform residual
upper bound, m=7 exclusion, arbitrary row-8c conclusion, or JC2 conclusion
follows.

**REOPENING CONDITION:** evaluate the common-resolution incidence for every
actual B and line point with all fibre labels, vertical terms, exceptional
terms, both cubic divisors, and signed source-ledger entries retained; then
prove an actual-source bound for the root-point exceptional residual and
the off-line terms. Keep singular normalization corrections and infinity
terms in the ledgers.
