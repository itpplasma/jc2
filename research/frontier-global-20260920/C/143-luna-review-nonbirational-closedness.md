# Independent audit: fixed-degree nonbirational closedness

VERDICT: PASS (scoped to the stated fixed-degree monic polynomial spaces and
their affine derivative-incidence pullbacks).

REVIEWED SCOPE:

- Repaired packet `/tmp/sol-nonbirational-closedness.md`, frozen at SHA-256
  `b06bd982c42f646fa946c1971ec942130fbc3c0ddf1ebecca2fa5e224de480a2`.
- The claims that each `NB_k` is closed, that their finite union is exactly
  the nonbirational locus, and that these assertions pull back along
  `p'=wa,q'=wb` on a fixed-degree affine chart.
- I did not promote any codimension, fixed-member, fundamental-group, or
  special-infinity consequence. No repository file was changed.

FIRST BAD BRIDGE: none in the reviewed scope.

EVIDENCE:

1. Normalization is valid. If `p=P(h), q=Q(h)` and `deg h=k`, replacing `h`
   by `g=lc(h)^(-1)(h-h(0))` gives a monic, zero-constant `g`; because `p`
   and `q` are monic, the transformed outer polynomials are monic. Writing
   `d=n1/k`, the lower outer terms have degree at most `n1-k`. Thus the
   coefficients of degrees `n1-j`, `1<=j<k`, come only from `g^d`.

2. The coefficient of `x^(kd-j)` in `g^d` is
   `d*c_(k-j)+F_j(c_(k-1),...,c_(k-j+1))`. Since `d` is a nonzero scalar in
   `C`, this recursively defines a polynomial map `G_k(p)` to the unique
   monic zero-constant degree-`k` candidate. The `d=1` edge is covered: the
   lower outer terms are constants and the same top block recovers all
   nonconstant coefficients of `g`.

3. Monic division gives a finite unique expansion
   `f=sum_i a_i(x)g^i`, `deg a_i<k`, with every digit coefficient polynomial
   in the coefficients of `f,g`. Uniqueness proves
   `f in C[g]` iff every digit is constant. Therefore the finitely many
   nonconstant digit coefficients for `p` and `q`, after substituting
   `g=G_k(p)`, are polynomial equations in the coefficients of `(p,q)`.
   Their zero locus is exactly `NB_k`: one direction uses normalized
   decomposition, and the other reconstructs polynomial outer factors from
   the constant digits. Monicity and degree force the outer degrees to be
   `n_i/k`.

4. The distinction from a remainder test is essential and correct. Exact
   checks give, for `g=x^2`,

       p=g^2+u*g+v, q=g^3+A*g^2+B*g+C  -> digits [v,u,1], [C,B,A,1],
       q=x^6+x                         -> [x,0,0,1],
       q=x^6+x^3                       -> [0,x,0,1].

   In the last example the ordinary remainder modulo `g` vanishes although
   the `g` digit is `x`; hence a plain divisibility equation would be a
   genuine false positive. The positive family permits nonzero `v,C`, as
   required.

5. Polynomial Lüroth is applicable here. For
   `K=C(p,q)`, ordinary Lüroth gives `K=C(r)`. Since a nonconstant
   polynomial `p(x)` has only the source pole `x=infinity`, every pole of
   `p` on the intermediate rational curve has only that place above it.
   There is consequently one pole place `P` in `K`, with the unique place
   `infinity` above it. A rational parameter of `K` whose sole pole is `P`
   pulls back to a rational function with no finite poles, hence to a
   polynomial `g`. Thus `K=C(g)`, and
   `[C(x):K]=deg(g)=k`. Degree multiplication gives `k|n1,n2`; the map is
   nonbirational exactly when `k>1`. Conversely any `NB_k`, `k>1`, has
   `C(p,q) subset C(g) proper subset C(x)`. The finite-union identification
   is therefore sound, conditional only on the standard characteristic-zero
   Lüroth theorem explicitly invoked by the packet.

6. The incidence pullback is a morphism: products `wa,wb` and integration
   divide only by fixed nonzero integers, while the two integration constants
   are affine coordinates. Inverse images of the closed `NB_k` are closed,
   and intersections with later open/profile strata are correctly only
   relatively closed.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES:

The fixed-degree closedness and the pullback statement can be used by a
downstream nonprimitive-geometry argument, provided it uses only relative
closedness on the specified affine chart. The exact-gcd/ordinary-profile
qualification does not change that conclusion.

UNNECESSARY DEPENDENCIES:

- No parametrized-image closure or constructibility argument is needed.
- No indecomposability of `g`, genericity, singularity profile, or numerical
  computation is needed for closedness.

NON-CLAIMS:

- This does not give codimension bounds after fixing `p` or taking an
  arbitrary linear slice; the nonbirational locus may become divisorial.
- It does not imply simple-connectedness, member identification, or any
  special-infinity statement.

REOPENING CONDITION:

Reopen only if a downstream use leaves the fixed-degree affine chart, changes
the base field/characteristic, or needs a slice-codimension or topology claim;
those require separate hypotheses and audits.
