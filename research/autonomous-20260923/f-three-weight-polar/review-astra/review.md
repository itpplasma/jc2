# Independent review: three-weight polar obstruction

23 September 2026. Fresh Astra Low reviewer, independent of the author.
Frozen base `c5fa5c94`; final new-file patch SHA-256
`b799e1dc8ff0e0f8c805dce1a74025ef9bad6eef1346747fa390a2eb01dcad9e`
for `../proof.md` using `git diff --no-index --binary /dev/null`. The
reviewer checked the original draft and explicitly reconfirmed this final
patch after the monicity and endpoint-scaling clarifications.

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** On
`x^2w=v(v-1)`, every
`F=w^n+alpha*x+beta*x^2+h(2v-1)` with `n>=2`,
`alpha*beta!=0`, and arbitrary `h in C[z]` has an actual critical point in
`x!=0`. Thus it has no regular mate with nonzero constant Poisson bracket.

The reviewer reconstructed the decisive steps:

1. The polar polynomial `P` has degree `2n+2` in `x` with nonzero leading
   coefficient. Each component dominates the `z`-line, and monicity after
   scaling makes `x` integral over `C[z]`. An omitted place with finite `z`
   therefore has `x=0,z=±1`; at infinity both `z` and `x` have poles.
2. At finite omitted places, equation `P=0` gives
   `(2n+1)ord(x)=n ord(z∓1)`. The second summand of `F_z` has a strictly
   negative order; `h'(z)` is regular, so it cannot cancel.
3. At infinity, `(n+1)(-ord x)=n(-ord z)`. The second summand has pole order
   `((n-1)/(n+1))*(-ord z)`, strictly between zero and the pole order of
   `z`. A nonconstant `h'` has pole order an integer multiple of that of
   `z`; a constant one is regular. Cancellation is impossible.
4. On each projective normalized polar component, `F_z` has a pole and hence
   a zero. Every omitted place is a pole, so a zero gives an actual point
   in `x!=0` with `F_x=F_z=0`. Scaling the nonzero parameter of the actual
   F endpoint preserves this critical-point conclusion.

No first invalid bridge was found. The class has the three nonzero weights
`-2n,1,2`, outside the exact D0 two-layer/balanced-three-layer and
maximum-positive-weight-one reviews. Some members overlap other reviewed
classes: for example, constant `h` belongs to the v-free quadratic theorem.
The example `n=2,h=z^5` fails the variable-leading theorem's `L(0)!=0`
guard and has genuine `v` dependence. Historical novelty and equivalence
under arbitrary surface automorphisms were not settled.

The separate exact checker `../check_ambient.py` forms the surface equation
and all ambient Jacobian minors, independently of the polar valuation proof.
Under `timeout 120` it returned critical loci for three cases (`n=2`
constant and high-degree `h`, `n=3` mixed `h`) and unit ideals for the
coordinate mutations `F=x,w`; exit status zero. Its SHA-256 is
`81b30291a0b13f09a3af06c579ac6afc8bea4d65f2ef5877dc172ccdc8c1e198`.
Finite cases calibrate the statement and are not its universal proof.

This review does not normalize an arbitrary bracket-one pair into the
family, construct a plane source, or prove or refute unrestricted JC2.
