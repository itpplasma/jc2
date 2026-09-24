# Marked shear and width: scope audit

24 September 2026. Fresh scope audit; no new theorem or source exclusion.
Base: `de4c2a107186eeec260021c83740fa3a409a2290` (`HEAD=origin/main`).

## Finding

The reviewed shear control refutes a finite upper bound on **raw original-coordinate width across all representatives of a nonempty literal split-source class**, even when the complete polynomial mate, full constant Jacobian, fixed target, two named split primes, their exact restrictions, and any prescribed finite jets in the named charts are retained. It does so conditionally: if one actual split Keller source exists, its images under `sigma_N(x,y)=(x+y^N,y)` are actual sources in that local marked class and both widths tend to infinity. The control constructs no source, so it does not rule out a vacuous bound if the class is empty.

It does **not** refute a bound on the minimum width in a legal source-coordinate orbit, a bound after a proved global normalization, or the reviewed polar implication for a representative satisfying its entire-support hypotheses. Width is not an invariant of the marked orbit. The minimum-width question remains open.

## What the shear preserves, and what it changes

For the fixed literal chart `t=xy`, `B=x^3y^2`, `E: B=1+ts`, `M_i: s=i+tw` (`i=0,1`), the reviewed proof has

```text
epsilon = t^(3N+2)/B^(N+1),
t' = t(1+epsilon),  B' = B(1+epsilon)^3,
s'-s = O(t^(3N+1)),  w'-w = O(t^(3N)).
```

It fixes the selected first-exceptional residue parameters and exact split-prime restrictions. Increasing `N` preserves any fixed finite list of the specified local jets, including the stated pole allowances. Since `sigma_N` is a plane polynomial automorphism of Jacobian one, `F_N=F o sigma_N` is polynomial on the whole affine plane with the same full constant `J`; the target, nonproper divisor, generic degree, and full finite target normalizer are identified over the identity on the fixed target. The two marked primes are transported to these same labelled primes, not replaced by a different pair.

This is a statement on the same abstract affine plane and fixed target. The source-coordinate compactification and its other boundary data are not fixed globally by that identification. Under the induced normalizer identification, the new coordinate `xy` corresponds to old `xy-y^(N+1)`. The two selected primes keep their `xy` valuation because the subtracted term has higher order there; other missing primes can change `xy` sign sector. Accordingly the full target-normalizer profile `(Z,v_Z(P),v_Z(Q),e_Z,f_Z,image(Z))` transports, while the coordinate-dependent valuations of `xy`, axis degrees, polar boundary terms, and width need not. Incidence data compare only on a chosen completion transported through the isomorphism, not intrinsically across unrelated compactifications.

For `T=sum_(i=0)^m x^i p_i(y)`, `p_m!=0`, let `D=deg_y T` and `d_m=deg p_m`. The reviewed all-order expansion gives, for `N>D`,

```text
n_+(T o sigma_N)=n_+(T),
n_-(T o sigma_N)=-Nm-d_m,
W(T o sigma_N)=n_+(T)+Nm+d_m.
```

Both split outputs have a positive `E` pole, so neither is a polynomial in `y` alone and each has `m>0`; both widths are unbounded. Capacity does not grow with width along this tail:

```text
C(T o sigma_N)=n_+(T)-deg T(x,0),
C(T)-C(T o sigma_N)=-n_-(T)-deg T(0,y) >= 0.
```

The split-prime capacity identity keeps `C(P o sigma_N)>=4`; it does not give the strict `>4` required by the reviewed polar consumer. Thus the shear does not invalidate that consumer, and a high-shear representative cannot inherit its strict-capacity premise without recomputing the complete support.

## Normal forms and the exact legal group

The reviewed partial normal form uses only

```text
H_N0 = {(x,y) -> (x+h(y),y) : h in y^N0 C[y]}.
```

For `P=a_d(y)x^d+a_(d-1)(y)x^(d-1)+...`, divide `a_(d-1)=d*a_d*q+r` in `C[y]`, then write `q=q_low+q_high` with `deg q_low<N0` and `q_high in y^N0 C[y]`. Precomposing by `x -> x-q_high(y)` gives a unique representative in that `H_N0` coset. This is an exact one-coefficient coset normal form. It bounds no remaining coefficient, proves no width decrease, does not handle alternating factors, and is not a normal form for the full marked automorphism stabilizer.

For a width theorem usable downstream, define the mark package before defining its legal group. Let `M` include: (1) the fixed target and actual finite normalizer, all missing primes and their target labels, `(e,f)`, `P,Q` valuations, active/inactive labels, and any incidence on a specifically chosen transported completion; (2) the ordered `D0/E/M0/M1` valuations, residue coordinates, exact split restrictions and all finite jets retained by the source contract; and (3) every additional global source chart, pencil, minimal-degree predicate, Q54/frame datum, or other mark that the proposed consumer actually uses. For intrinsic normalizer marks require the induced isomorphism over the identity target to carry each labelled prime as specified. For coordinate-bound marks require pointwise preservation in the fixed source frame, or explicitly state that they are transported and recompute every dependent quantity.

Then set `G_M(F)` to the polynomial source automorphisms `sigma` for which `F o sigma` remains in that complete marked carrier and satisfies every item of `M` under its stipulated fixed/transport rule. Define widths in the current standard affine coordinates and set

```text
w_M(F) = lex-min { (W(P o sigma), W(Q o sigma)) : sigma in G_M(F) }.
```

If the identity is legal, this minimum exists because the set is a nonempty subset of `N^2` in lexicographic order. This definition alone gives no numerical estimate. The S17 shear proves `sigma_N in G_M(F)` only for the fixed target, the stated two-prime local data, and any specified finite jets. It does not establish legality if `M` also retains unrelated global source marks. Conversely, if `M` asks only that intrinsic normalizer marks be transported, those marks alone do not control the changing `xy` sectors or polar terms.

The exact next width claim that would feed the reviewed negative-sector consumer is stronger than a bare bound on `w_M`: for each actual source in the strict-capacity branch, exhibit a `sigma in G_M(F)` for which the **same full polynomial pair** `F o sigma` satisfies `W(P o sigma)<=11`, `C(P o sigma)>4`, the complete same-coordinate active-projection premise, and every other hypothesis of the polar theorem after its entire support and target-polar data are recomputed. The polar theorem then immediately excludes that source. This is terminal-strength for the `C>4` branch, not a harmless preliminary normal-form lemma. The reviewed split data only force `C>=4`; the `C=4` branch still needs its own treatment. A bound on the width minimizer alone is insufficient unless that same representative also has strict capacity and all global premises.

## What short-word controls establish

The independent local calculations are exact but finite in Jung-word shape:

- G05 excludes nonlinear `U L U` factors with all exponents at least two and nonzero coefficients.
- G05b excludes nonlinear `U L` and `L U` two-factor shapes under the same degree/coefficient restrictions.
- G05c adds `L U L` at the same restricted scope.
- The separate affine calculation gives only the affine stabilizer `(x+b*y,y)`; T06's swap-conjugate lower shear fails the ordered `E` valuation.

Together these are evidence against the displayed short lower-factor words at the literal local marking. They do not classify longer alternating words, affine factors inside nonlinear composites, exponent-one factors, or cancellations across a longer reduced word. The first remaining nonlinear alternating length is four; no monotone D0 invariant or all-word cancellation argument is present. These controls therefore do not justify replacing `G_M` by `H_N0`, do not supply a terminating width descent, and do not make a minimum-width estimate follow. Repeating another isolated short-word scan would add little unless it yields an all-word invariant or a counterword satisfying the complete retained package.

## Global consumer and scope boundaries

The reviewed original-plane polar result assumes an actual whole-plane polynomial Keller pair and the complete current-coordinate support; its split consequence needs, on one pair, `W(P)<=11`, `C(P)>4`, and complete active projection `n_P>=2`. Applying it after a source-coordinate change is legitimate only by recomputing those quantities and all output-polar/missing-prime contributions for the changed pair. The selected-prime jets do not determine the other primes. G08's reviewed divisor dictionary reinforces this boundary: the generic source-projection ledger includes completion and target-polar components, and its sign floor is not available for an arbitrary projection without an extra sign/admission theorem. It is not a way to transfer the special `t=xy` polar floor while ignoring changed boundary components.

Evidence labels reused here: S17 conditional shear theorem and width-orbit result are `INDEPENDENT-PASS-WITH-SCOPE`; the subgroup normal form has a separate `PASS-WITH-SCOPE` review; G05/G05b/G05c and G08 each retain their own `PASS-WITH-SCOPE` reviews. None constructs an actual split Keller source, classifies the full legal group, establishes a reduced-orbit numerical bound, or proves/refutes unrestricted JC2. No new computation was needed; no checker was rerun.
