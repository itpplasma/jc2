# Independent review of external-intake Theorem 34

Date: 21 September 2026. Review mode: clean-room proof audit. This file and
`independent_oracle.py` are isolated evidence only; no author file, PLAN,
proof graph, or route ledger was edited.

## Freeze and scope

The exact base is
`e7d79aaddf7507e4dc7a875f01980348182a70d0` (`main`). I ran

```text
python3 scripts/proof_context.py --graph docs/proof-graph.yaml \
  --node A_20260921_CHART_RETAINED_RECIPROCAL_EXCLUSION --all-deps --list-files
```

The relevant frozen inputs are the following Git blobs and SHA-256 digests.

| input | Git blob | SHA-256 |
|---|---|---|
| Theorem 34 author proof | `2e36c209a76bd2e8dd46d74a3c3cb8de039e2a02` | `aba9ecb03e708f0a4a9d4c884b914d8eda07547781eb40ac6dcc5a033cceb0bc` |
| author checker | `aac6b42391e407e7d230420d6aa86e25f0e1f7d2` | `6b626b20ea8b536ba3d9660dcd4c5729cdff2004a40d386c286c29dfdd66f957` |
| author receipt | `f0198d7bdffc39d623d38c986674c26cb6902145` | `dfbf9efc365d5d0a6d3c57460373a8863650fca90b2baf6502f8680eadc027a9` |
| CI/Theorem RL source | `8440220cc91ab131ff88349acad814d18cb38f63` | `486e04b83cd47c35c6952b87411b2bab36ada16822a9639a71647d2a7de78049` |
| CI/WH companion | `9e8d974208fc12c9e7c97d4646c83b592f9309f2` | `2fa3fd7dc4c56900544e9587953c2812a5a829c15daf4896af9b18d54b7c5df2` |
| CI legal-descent residual | `c0854fe291e3710bd4e21c18f75c244a92740d30` | `9fb685a5644f8252d0624e1028182dafbd3da775304e00b5e6bb2ace5f817027` |
| reviewed CI/RL audit | `a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d` | `84b2e156d0dd546e9f007d8efe5d76089971a83086fa2f97a99b283a45e38e19` |
| proof graph at the base | `1005f147a454a5aec48f73f8cfce6d23d0d9e48` | `a88e3fe20728f4e59479eb1173085750bcde5d38bba89647883055b8c404317a` |

The reviewed author/dependency paths have empty `git diff --binary` against
that base (digest of the empty patch:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).

Reviewed claim: if `A,B in C[Z,u]`, `deg_Z(A)=3`, `deg_Z(B)=4`, both leading
coefficients are nonzero constants, and

```text
J = A_Z B_u - A_u B_Z is in C[u] and is nonzero,
```

then `u` is integral over `C[A,B]`. The source consequence is narrower: for a
literal retained-line substitution

```text
theta(c,u) = (u^(-q), u^n(c-beta(u^(-1))))
```

whose two pullbacks come from `C[x,y]`, this integrality contradicts the
reviewed retained-reciprocal normality argument. No universal chart producer
or coverage statement is in this scope.

## Verdict

**VERDICT: REPAIR.** The algebraic mechanism and the resultant certificate
pass after two exact wording/bridge repairs. The first unsupported bridge in
the author proof is the normalization assertion that the quartic `Z^3`
coefficient is a constant. The second is the unspoken transfer needed before
applying Theorem RL after a polynomial chart translation. Both repairs are
short and preserve the claimed restricted theorem.

## Reconstruction and evidence

Start with

```text
A0 = a3 c^3 + a2(u)c^2 + ...,
B0 = b4 c^4 + b3(u)c^3 + ...,
```

where `a3,b4` are nonzero constants. Constant target scalings make both
leading coefficients one. Put `c=Z-a2(u)/3`; this is a polynomial triangular
automorphism of `C[c,u]`, fixes `u`, has Jacobian one, and gives

```text
A = Z^3 + f(u)Z + g(u),
B = Z^4 + gamma(u)Z^3 + p(u)Z^2 + q(u)Z + r(u).
```

The author packet starts its Jacobian table with `gamma in C`, but does not
show why. At fixed `Z`, `A_u` has no `Z^2` term, so the `Z^5` coefficient of
`A_Z B_u-A_u B_Z` is exactly `3 gamma'(u)`. Since the Jacobian lies in
`C[u]`, this coefficient vanishes and `gamma` is constant. A constant target
shear can then set `gamma=0` if desired; retaining a constant `gamma` gives
the displayed formulas. This is the first bad bridge and its replacement
argument.

With `gamma` constant, the five rows are

```text
Z^4: 3p' - 4f'
Z^3: 3q' - 4g' - 3 gamma f'
Z^2: 3r' + f p' - 2p f' - 3 gamma g'
Z^1: f q' - 2p g' - q f'
Z^0: f r' - q g'.
```

The first three rows integrate, with constants `kappa,mu,nu in C`, to

```text
p = (4f+kappa)/3,
q = (4g+3 gamma f+mu)/3,
r = gamma*g + (2/9)f^2 + (2 kappa/9)f + nu.
```

Substitution gives

```text
Z^1 row = -(2/3) d/du(2fg + kappa*g + (mu/2)f).
```

Hence

```text
g(2f+kappa) = delta - (mu/2)f.                 (†)
```

The author receipt prints `c1 - derivative claim`, which is not the residual
for the stated formula: the correct zero check is `c1 + (2/3)D`, where
`D=(2fg+kappa*g+(mu/2)f)'`. The printed expression is therefore not an
independent assertion. The clean-room oracle below checks the correct signed
identity exactly.

There are exactly two branches.

1. If `f` is constant, (†) says either `2f+kappa=0`, or `g` is constant. In
   the latter case every coefficient of both `A` and `B` is constant and
   `J=0`, contrary to the hypothesis. In the former case
   `A=(Z^3+fZ)+g(u)` satisfies CI's exact affine-deformation identity with
   `alpha=beta=0` and `gamma_AD=g'`; the nonzero-Jacobian hypothesis forces
   `g` nonconstant. The reviewed CI theorem therefore makes `u` integral.

2. If `f` is nonconstant, the left side of (†) has degree
   `deg(g)+deg(f)` unless `g=0`, while the right side has degree at most
   `deg(f)`. Thus `g=g0` is constant. Comparing the nonconstant and constant
   parts gives `mu=-4g0` and `delta=g0*kappa`. The legal constant target
   shear `B -> B-gamma A` yields

   ```text
   A = Z^3 + sZ + g0,
   B = Z^4 + ((4s+kappa)/3)Z^2
       + (2/9)s^2 + (2kappa/9)s + nu,
   ```

   with `s=f(u)` nonconstant. Direct differentiation gives

   ```text
   J = s'(u) * 2s(2s+kappa)/9,
   ```

   which is nonzero in `C[u]`. Conversely, a nonconstant `2f+kappa` dividing
   the right side of (†) must have constant quotient, so this exhausts the
   polynomial solutions.

For the second branch, independently form

```text
R(X,Y,s) = Res_Z(A-X, B-Y).
```

The exact determinant has degree six in `s` and leading coefficient
`2/729`, independent of `X,Y,kappa,nu,g0`. A quick hand check of the leading
constant is to set `s=t^2`, `Z=tw`: the leading cubic is `w^3+w`, whose roots
are `0,i,-i`, while the leading quartic is
`w^4+(4/3)w^2+2/9`; its values are `2/9,-1/9,-1/9`, whose product is
`2/729`. The exact oracle also checks that no higher `s` term occurs.

At `X=A,Y=B`, the common root `Z` gives `R(A,B,s)=0`. Scaling by `729/2`
makes this a monic equation for `s` over `C[A,B]`. Since `s=f(u)` is a
nonconstant polynomial, `f(u)-s=0`, divided by the constant leading
coefficient of `f`, is monic in `u` over `C[s]`. Transitivity gives `u`
integral over `C[A,B]`.

## Theorem RL applicability and source boundary

The reviewed RL argument is valid at its literal scope. For original
pullbacks `A0=P∘theta`, `B0=Q∘theta`, let `B_source=theta(C[x,y])`. This is
normal and injectively isomorphic to `C[x,y]`, and its fraction field contains
`u^q=theta(1/x)`. If `u` is integral over `C[A0,B0]`, then `u^q` is integral
over `B_source`; normality puts `u^q` in `B_source`, which would put
`1/x` in `C[x,y]`, impossible. The reviewed audit explicitly covers `q>1`
and contracted charts.

The normalized pair itself need not remain a literal theta-pullback: a shift
by a positive-power polynomial in `u` generally changes the displayed beta
form. This is why the source transfer must be written. If `sigma` is the
triangular chart automorphism used above, `sigma(u)=u`; applying
`sigma^{-1}` to the monic equation proving integrality of the normalized pair
proves integrality of the original pair. Constant target scalings/shears are
ring automorphisms (the `B-gamma A` shear even leaves the target subring
unchanged). The RL normality argument can therefore be applied to the
original pullbacks. This is the second repair; it is not a new chart-coverage
theorem.

Thus the repaired source consequence is valid for an already supplied literal
retained-line chart in the constant-leading `(3,4)` class. It does not prove
that every Route-A chart has such a normalization or that every packet-03
residual has constant leading coefficients.

## Independent exact oracle

The independently written script is
`independent_oracle.py` (SHA-256
`a451ccb9e3e17b5c0dde1b7977bda0cbb92012f5e45c1abfdc0917f21895d6c1`). Two
fresh-process runs were:

```text
python3 research/external-intake/grok-20260921/review-theorem34-20260921/independent_oracle.py
PASS: independent exact Theorem 34 controls
assertions=26
python=3.14.6 sympy=1.14.0
implementation=3.14.6
```

The exact checks include the omitted `Z^5` normalization row, all five
Jacobian rows, integrated constants, both `(†)` branches, the
non-monomial control `s=u^2+u`, the resultant degree/leading coefficient and
common-root identity for several parameter specializations, and monic
transitivity. Deliberate negative mutations are `gamma=u` (row `3Z^5`),
`p -> p+u` (a nonzero `Z^4` row), the wrong constant-`f` branch (a nonzero
`Z` row), and a nonconstant quartic leading coefficient. The author checker
was also run for comparison, but is not counted as independent evidence.

## First bad bridge and surviving suffix

**FIRST BAD BRIDGE:** the author proof passes from the depressed cubic/quartic
normalization to `gamma in C` without checking the `Z^5` Jacobian coefficient.
The exact replacement is `[Z^5]J=3gamma'`, so `gamma'=0`. The source
application additionally needs the explicit `sigma^{-1}` integrality transfer
described above.

**REPLACEMENT ARGUMENT:** after the triangular depression, retain
`gamma(u)` temporarily. The complete Jacobian has
`[Z^5]J=3gamma'(u)`, hence `gamma in C`; then integrate the first three rows,
split on constant/nonconstant `f`, and use the exact resultant certificate in
the nonconstant branch. For a literal source pullback, apply the inverse
triangular automorphism to the monic equation before invoking RL's normality
argument. This repairs the packet without strengthening its hypotheses.

**CONDITIONAL SUFFIX THAT SURVIVES:** after these repairs, the algebraic
constant-leading `(3,4)` theorem is proved; the exceptional constant-`f`
branch consumes reviewed CI, the nonconstant branch has the monic resultant
certificate, and the literal retained-line application consumes reviewed RL.
Packet 03's divisibility descent remains only a residual organizer.

**NONCONSTANT-LEADING RESIDUAL:** packet 03 permits
`a=alpha*h^3`, `b=beta*h^4` with nonconstant `h in C[u]`. The present proof
does not make `h` constant, does not justify `w=h c` as a polynomial chart
coordinate, and does not cover `(3,5),(3,7),(3,8),(4,5),(4,6)` or arbitrary
terminal charts. This residual is preserved verbatim in scope.

**UNNECESSARY DEPENDENCIES:** WH, the full legal-descent theorem, trace
regularity, global cyclic-cover etaleness, and any universal source-to-chart
adapter are not needed for Theorem 34. Only the scoped CI algebra (for the
constant-`f` branch) and the reviewed RL normality argument are consumed.

**NON-CLAIMS:** no unrestricted JC2 proof, no counterexample, no universal
constant-leading chart coverage, and no result for nonconstant leading
coefficients.

**REOPENING CONDITION:** promote this restricted exclusion only after the two
repairs are incorporated and a fresh review confirms the exact source-transfer
wording. Any attempt to use it on `h(u)`-varying leading coefficients or to
declare packet-03 coverage closed requires a separate source-faithful theorem.
