# Independent audit: equal-pole degree gap

VERDICT: REPAIR

REVIEWED SCOPE: The frozen whole-plane polynomial degree claim and the controller's proposed counterexample and correction, under precisely the stated assumptions: a divisorial valuation with equal pole orders `v_E(x)=v_E(y)=-M`, the stated center in the `x` chart, `1 <= rho < M`, and a polynomial whose residue on `E` is finite and nonconstant. No Keller mate is assumed.

FROZEN INPUTS: Base `fbdf5ceb1eb433c25ffc07ddd5ba2d556bee3154`; candidate SHA-256 `7275ae44b980203a9ada98deec515c6eeaf2c491f96eb0227ba0b1d810f47df9` (also recorded in `freeze.json`); frozen add-file patch SHA-256 `6c44776b28a98474d7df7e4bb73aacf7a6131de9443c97f5820dcf49cdff5c7b`; controller proposal SHA-256 `f718c8fa98d1887a613d16627c3f41d45001f7ee5e9062a53ef983db2450a8ef`.

FIRST BAD BRIDGE: From `(d1-d2)M=(m1-m2)rho`, the candidate says `d1-d2` is a positive multiple of `M/gcd(M,rho)`. The divisibility is reversed: `d1-d2` is a multiple of `rho/gcd(M,rho)`, while `m1-m2` is a multiple of `M/gcd(M,rho)`. The candidate's extra assertion about the gap between minimizing degrees is false.

EVIDENCE: The proposed chart is genuinely birational. With `z=y-x`, it gives `z/x=u`, `x=u^-3(1+u^6t)`, and the rational inverse is `u=z/x`, `t=(u^3x-1)/u^6`. Thus it identifies the function field `C(x,y)` with `C(u,t)`. The order along `u=0` is a normalized (value group `Z`, since `v(u)=1`) divisorial valuation; its residue field is `C(t)`. Directly,

```text
v(x)=-3,  v(z)=-2,  v(y)=v(x+z)=-3,
v(y/x-1)=v(z/x)=v(u)=1.
```

So `M=3`, `rho=1`, and the chart center is `(u,v)=(0,1)`. The polynomial `P=z^3-x^2` has total degree 3 and

```text
P = u^-6(1+u^6t)^3 - u^-6(1+u^6t)^2
  = t(1+u^6t)^2,
```

so its residue is the finite nonconstant function `t`. In the required homogeneous chart expansion its degree-3 term is `x^3(v-1)^3` (root order 3, valuation `-9+3=-6`), and its degree-2 term is `-x^2` (root order 0, valuation `-6`). Both attain the minimum; their degree gap is 1, not a multiple of 3. This refutes the candidate's degree-gap clause with an actual polynomial and an actual divisorial valuation under the exact hypotheses. It is not a Keller counterexample.

REPLACEMENT ARGUMENT: The total-degree bound does survive, with no added hypotheses. For each nonzero `p_d`, let `m_d=ord_c(p_d)`. Since `deg p_d<=d`, `0<=m_d<=d`; because the remaining factor is a unit at the center, `v_E(x^dp_d(v))=-dM+m_d rho`. Every nonzero contribution with `d>0` has value at most `-d(M-rho)<0`; a degree-zero contribution, if present, has value zero. Nonconstant residue of `P` means `v_E(P)=0`. Consequently the minimum contribution value is negative and cannot be attained uniquely, since a unique minimum would also be the value of the sum. Choose minimizing degrees `d1>d2` and their root orders `m1,m2`. Equality of the two contribution values gives

```text
(d1-d2)M=(m1-m2)rho.
```

Since `M,rho>0`, this implies `m1>m2`. Put `g=gcd(M,rho)`. The equality implies `m1-m2` is a positive multiple of `M/g`, and `d1-d2` is a positive multiple of `rho/g`. Also `d1>=m1>=m1-m2>=M/g`. Since `D>=d1`, `deg(P)=D>=M/g`. This proves the exact lower bound and gives the corrected gap statement: minimizing degrees differ by a positive multiple of `rho/g`, and their root orders differ by a positive multiple of `M/g`.

CONDITIONAL SUFFIX THAT SURVIVES: The minimum-cancellation argument, existence of two distinct minimizing degrees, and the lower bound `deg(P)>=M/gcd(M,rho)` are valid as shown. The special `(M,rho)=(3,1)` degree lower bound is therefore valid (and sharp, as the example attains it). The original stronger degree-gap conclusion is false.

UNNECESSARY DEPENDENCIES: No Keller equation, second polynomial, pole order `q`, Jacobian condition, or UFC sign input enters this argument. The bound is only a necessary whole-plane extension condition for this valuation and residue.

NON-CLAIMS: This is not a Keller counterexample, a sign theorem, a JC2 proof, a source exclusion, or evidence that a source-valid profile is realized by a Keller map. The example verifies only the stated polynomial/valuation hypotheses. It yields no bound on further cancellations, on a mate `Q`, on `q`, or on `A_E`.

REOPENING CONDITION: Reopen the degree-gap route only with an additional explicitly stated hypothesis that rules out the exhibited degree-3/degree-2 cancellation or otherwise constrains minimizing-degree differences. The repaired lower-bound statement itself needs no reopening. Any inference toward UFC sign or source exclusion requires a separate source-valid producer or exclusion and its own review.
