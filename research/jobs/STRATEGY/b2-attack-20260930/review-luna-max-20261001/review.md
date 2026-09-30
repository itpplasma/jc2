# Independent B2 matching/parity audit

**VERDICT: REPAIR** — the original negative-resonance step in Lemma M(c) is false, but `matching-repair.md` supplies a valid polynomial-recursion replacement. The substantive all-degree conclusions of Theorems P, L, and Q1 survive the independent audit, with the scope and wording qualifications below.

## Reviewed scope and freeze

I reviewed `result.md` and the uncommitted `matching-repair.md` at repository base `a5adb2f0a4734b463e9224e7070f88ebe5ed6ab9`. Their SHA256 digests are, respectively, `d91fd8eb21c66cc59455614c460826df1f839d22a80620031f8d9c36034ad84b` and `2eb472410f3bcc2bf5ffeca185864313c835cd5eb90cadff90c9c0b74c0f0d09`. The repair is the only worktree edit. `verify_b2.py` and the applicable mathematical contract were inspected as context; bounded checks are not used as proof of any all-degree assertion. I used the proof-audit workflow.

## First bad bridge and its replacement

The original Lemma M(c) infers that a finite block of vanishing negative Laurent coefficients forces the entire Laurent tail to vanish, on the ground that there is no relevant resonance. This fails at `d=3`, `lambda=1/12`, where

\[
 C(j)=\frac{3}{8\lambda}+\lambda(4j-6)=\frac{j+12}{3}
\]

vanishes at the negative index `j=-12`. In the supplied counterexample, write `A=y^6 Z` and `h(Z)=(Z-1/12)(Z+1/4)^3`. Since `h(1/12)=0` and `h'(1/12)=1/27`, the formal implicit-function theorem gives, for every `t`, a branch

\[
 h(Z)=\frac{t}{27}y^{-18},\qquad
 A=\frac{y^6}{12}+t y^{-12}-9t^2y^{-30}+135t^3y^{-48}+\cdots .
\]

Direct differentiation gives `4yZZ'=-18(Z-1/12)(Z+1/4)`, which after substituting `A=y^6Z` is exactly `4yAA'=3/8(y^6-4A)^2`. For `t != 0`, the six coefficients `a_-1,...,a_-6` vanish while `a_-12=t`; the original uniqueness and termination test is therefore false. This is only a formal Laurent counterexample, not a polynomial solution or a B2/JC2 counterexample.

The replacement is valid for polynomial solutions. First, for monic `q1` of degree `d` and `F=A(4yA'-6A+g''(u))-6g(u)`, `u=-q1/2`, every polynomial solution has `deg A=2d`: if `deg A<2d`, the nonzero leading `-6g(u)` term of degree `4d` cannot cancel; if `deg A=r>2d`, the term `(4r-6) a_r^2 y^{2r}` is uniquely highest and nonzero. At degree `2d`, its leading coefficient `lambda` satisfies `(8d-6)lambda^2+3lambda-3/8=0`.

Now write `A=lambda y^(2d)+sum_{j=0}^{2d-1}a_jy^j`. In row degree `2d+j`, the coefficient of `a_j` in `F` is

\[
 C(j)=\frac{3}{8\lambda}+\lambda(4j-6).
\]

All other contributions depend only on fixed `q1,mu` and already determined `a_i` with `i>j`: in the quadratic `A(4yA'-6A)` a term involving `a_i` with `i<j` would require the other exponent to exceed `2d`; in `A g''(u)` it would require a `g''` exponent above its degree `2d`. The `a_j^2` term has degree below `2d+j`. Thus descending rows `j=2d-1,...,0` give a triangular exact recurrence whenever `C(j) != 0`.

For completeness, `C(j)=0` with integer `j>=0` forces `lambda^2` rational, hence `lambda` rational by the leading equation, so `sqrt(12d)=6r` and `d=3r^2`. The roots are `lambda_-=-1/[4(2r-1)]` and `lambda_+=1/[4(2r+1)]`; their resonant indices are `j=6r-6r^2` and `j=-6r^2-6r`, respectively. The only nonnegative case is `(d,lambda,j)=(3,-1/4,0)`. There the row is a compatibility condition `K_0=0`, independent of `a_0`; impose it and then set `a_0=-mu3^2/4` from the initial condition. In every case, after the degree-`2d` row is satisfied, the remaining polynomial has degree at most `2d-1`, and vanishing of rows `0,...,2d-1` is necessary and sufficient for `F=0` (together with the other initial conditions). This tests the actual polynomial identity and does not use a Laurent-tail assertion. It yields a finite exact residual system for each fixed degree and data, not a uniform exclusion of its solutions.

## Theorem P

The parity argument is correct for every `d>=1`. From the homogeneous equation one obtains

\[
 4yAA'=\frac38(q_1^2-4A)^2.
\]
The square on the right is nonzero: if it vanished identically, the equation would force `A'=0`, hence `q1^2=4A` constant, contradicting `deg q1>=1`. At any nonzero root of `A` of multiplicity `k`, the left side has order `2k-1`, while the nonzero square has even order. Therefore `A` has no nonzero root. Since `A` is a nonzero polynomial and `A'` cannot vanish identically, `A=c y^m` with `m>=1`. Substitution makes `(q1^2-4c y^m)^2` a nonzero scalar times `y^(2m)`, so its polynomial square root is a scalar times `y^m`; monicity and degree then force `m=2d` and `q1=y^d`. The remaining scalar equation is precisely the leading-coefficient equation for `c=lambda`.

This does not assert a unique `lambda`; both roots are permitted. For `d=2` both are irrational and the polynomial recursion has no resonance. For `d=3` the roots are `-1/4` and `1/12`; the parity proof is unaffected by the formal negative resonance at the latter root, while the polynomial `j=0` resonance at `-1/4` is handled by the compatibility condition above.

## Theorems L and Q1

Direct linearization of `F=0` at `q1=y^d`, `A=lambda y^(2d)`, `mu=0` gives the displayed row formula in `result.md`. Its leading equation is the one above. The resonance calculation just given proves that `C(j)` has no nonnegative zero except `j=0` for `(d,lambda)=(3,-1/4)`. The linearized initial conditions also matter: monicity fixes the top `q` coefficient, `q1'(0)=0` kills `dot q_1`, `q1(0)=mu3` ties `dot q_0=dot mu3`, `A(0)=-mu3^2/4` gives `dot a_0=0`, and `A'(0)=mu2` ties `dot a_1=dot mu2`. The third condition `mu3 A''(0)=-6mu1` gives `dot mu1=0` at this base as well (the F-row with coefficient 3 is consistent and forces it, including the `d=2` overlap after `dot a_0=0`). Here `dot` denotes variation, not multiplication by the integer degree.

With these constraints, weights `1,...,d-2` each have the stated one-dimensional `q`/`A` kernel; weight `d-1` has only the `A` variable because `dot q_1=0`; weight `d` has the allowed one-dimensional `mu3`/`a_d` pairing. Above this, the `A`-only rows have nonzero `C(j)`, except `a_0`, already fixed by the initial condition. At weight `2d-1`, the `a_1`/`mu2` row and initial tie have combined coefficient

\[
 C(1)+2\lambda-\frac32=\frac{3-12\lambda}{8\lambda}\ne0,
\]

since `lambda=1/4` is not a leading root for positive `d`. The `mu1` and `mu0` rows have nonzero coefficients `3` and `-6`; when `d=2`, the `mu1` row also contains `a_0`, but `dot a_0=0` handles this overlap. These checks cover the small-degree coincidences rather than assuming the generic block layout. They establish the stated linearized block claim for all `d>=2`.

The nonlinear minimum-weight step is valid: all assigned weights are positive, so if `w` is the smallest weight of any nonzero deviation, every nonlinear monomial in deviations has weight at least `2w`; the weight-`w` equations are exactly the linearized block. Under `q1=y^d+mu3`, all intermediate `q` coefficients vanish, and injectivity of their blocks forces their `A` partners to vanish. The allowed weight-`d` pairing can remain. At weights `d+1,...,2d-1`, products of deviations have weight at least `2d`, so those equations are linear; they force the `A` coefficients in those blocks to vanish and, at weight `2d-1`, force `mu2=0`. The exact `y^3` row identity `2(a_2 mu2-3mu0)=0` then gives `mu0=0`.

One phrase should be read/narrowed accordingly: “Hence `alpha=0`” cannot mean every `A` coefficient or the whole deviation vector. The `d=3` family `A=-(y^3+mu3)^2/4` has nonzero `a_3=-mu3/2` and `a_0=-mu3^2/4`. The proof only forces the `A` coefficients in weights `d+1,...,2d-1` to vanish; it does not need to eliminate the allowed weight-`d` tangent or the weight-`2d` constant. With that precise reading, Theorem Q1's claimed conclusions `mu2=mu0=0` follow for all `d>=2`, including `d=2` and `d=3`.

## Conditional suffix, non-claims, and reopening condition

The homogeneous `mu=0` rigidity, the all-degree first-order block analysis, and the restricted `q1=y^d+mu3` implication survive. The polynomial recurrence repairs only the matching/termination bridge; its residual rows remain to be solved in the unrestricted system. The open q-rigidity statement, B2, `(Res_j)`, and JC2 remain open. No finite computation through bounded degree or finite linearization checks changes those quantifiers.

The route can be reopened for the unrestricted B2 goal only by proving a uniform consequence of the full polynomial residual and initial conditions that eliminates the intermediate `q1` coefficients (or otherwise proves the needed B2 conclusion). No Laurent-tail uniqueness, finite-degree evidence, or the `mu=0` parity slice supplies that consequence.
