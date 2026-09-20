# Independent Luna review: D0-07 parameter onset and all-degree monic obstruction

20 September 2026. **PASS, with the explicit R_n/B_n scope below.** This is
a fresh proof audit of `07-parameter-onset-and-all-degree-monic-obstruction.md`,
the literal R_n decoder context, and the stated old B_n specialization. It
does not edit `PLAN.md`, `docs/proof-graph.yaml`, or `docs/route-ledger.md`,
and it makes no unrestricted Keller or JC2 claim.

## Frozen inputs

The exact synchronized base is

    origin/main = main@c5ae7ee234081691982b232fa9fae36a1237cb63

The reviewed packet and direct context are frozen by these SHA-256 hashes:

| input | SHA-256 |
|---|---|
| `research/frontier-parallel-20260920/D0/07-parameter-onset-and-all-degree-monic-obstruction.md` | `0153d66e9ee4f7d43ef3fecb03122712764d020732ed87aa8a272a17235aae89` |
| `research/frontier-parallel-20260920/D0/04-maximal-native-ring-and-pseudoplane-lift.md` | `da14d9c7dd9c79e67a54eb7f2514bdd0d6d8524804106244645221822c8a9f61` |
| `research/frontier-parallel-20260920/D0/06-torsion-divisors-and-no-pole-repair.md` (separate context, not used as a theorem) | `944574426405bcc5ca55bce7301b8e9f6a88af2c781291218bb215d3d7f3283c` |
| `research/frontier-parallel-20260920/D0/03-rational-time-and-asymmetric-repair.md` | `d08ef9464d73ce8522ff7cea0bc2e9c111f2a7bc21056f75824d35b0827e26ca` |
| `research/frontier-parallel-20260920/D0/01-two-layer-critical-algebra.md` (decoder context) | `d41beb8a191f20aded136b50f5756bfc48ee2e1e728e5371c7fc36a1976dc5af` |
| `research/general-pq-carry-20260911/r14/c0-terminal-contract/review-late-constructors.md` (decoder review) | `35a7f5bef0df8a9331be682414a506d59e535a3b58ef27480d5a6b4c27e5df83` |
| `docs/proof-graph.yaml` (scope read only) | `6530f070555c9319ec0c6ffa238e9038f3eda89cf83174a7f7628a7c5bd13fb9` |

No executable checker is supplied by D0-07. Ephemeral exact SymPy checks
(Python 3.14.6, SymPy 1.14.0), not persisted as receipts, gave:

    R_n native relation and three minors: PASS for n=2,3,4
    MR-NM native chain-rule samples: PASS for n=2,3,4 and M=1,2,3
    controls (B), (C), (D), (E): PASS after reduction by the displayed rings

These are identity calibrations only. The quantified parameter-onset and
valuation arguments below are the proof evidence, not finite computations.

## Literal R_n hypotheses and decoder boundary

The source is exactly

    R_n=C[u,q,r]/(q^n-u-u^2*r),  n>=2,

with

    {u,q}=u^2,  {u,r}=n*q^(n-1),  {q,r}=1+2*u*r.

The audited first coordinate is the literal reduced normal form

    F=a*r^M + sum_(j<M, e<n) b_(j,e)(u)*q^e*r^j,

where `a!=0`, `M>=1`, and all `b_(j,e)` are arbitrary polynomials. Its
r-leading coefficient is a nonzero constant. D0/04 supplies the native map
`u=x^n`, `q=x(1+x^n y)`, and the finite polynomial `r`; the exact source
map is used only after the surface obstruction is proved. No monic-r
normalization of an arbitrary top coefficient is inferred.

## 1. Parameter-onset lemma

Let `H_0(u,z)` be monic of degree `N>=1` in `z`, let `m>=1`, and take `p`
transcendental over `C`. On a branch over `u=infinity`, choose a uniformizer
`t` with `u=t^(-e)`. After taking a formal e-th root of the unit, this is an
exact local form. The root has a Laurent expansion in `t`, equivalently

    z=sum c_j*u^(j/e),

with a finite upper prefix.

At least one coefficient is outside `C`: otherwise substituting into the
polynomial with coefficients in `C` could not produce the coefficient `p` of
`u^m`. Let `lambda` be the largest exponent with coefficient
`c not in C`, and let `beta` be the finite prefix of larger, C-valued terms:

    z=beta+u^lambda*(c+lower powers),  c not in C.

Because `c` is algebraic over `C(p)` but `C` is algebraically closed, `c` is
transcendental over `C`.

Expanding the finite polynomial
`H_0(u,beta+u^lambda Z)` gives a largest exponent `M` and nonzero
`P_M(Z) in C[Z]`. The coefficient of `Z^N` is exactly `u^(N lambda)`, so
`M>=N lambda`. Substitution of `Z=c+lower powers` cannot raise an exponent.
Thus `M>m` would force `P_M(c)=0`, impossible for a nonzero C-polynomial at
transcendental `c`; `M<m` cannot produce the right-hand term `p*u^m`.
Consequently `M=m` and `P_m(c)=p`. The polynomial `P_m` is nonconstant, and
`P_m'(c)!=0` because a nonzero derivative over the algebraically closed
constant field cannot vanish at a transcendental element.

Differentiating the finite expansion with respect to `z` now gives the
branchwise leading exponent

    E=m-lambda.

Since `M=m>=N lambda`,

    E>=m*(1-1/N).

This handles tied or repeated leading clusters and arbitrarily long
parameter-independent prefixes; it does not use a discriminant average or
assume a terminating Laurent expansion. The uniformizer argument also makes
clear that every branch above infinity is covered by the monic finite map to
the `u`-line.

## 2. Time-form consumer and valuation cases

For `{u,z}=u^h` and `F=H_0(u,z)/u^m`, the generic fiber equation is
`H_0-pu^m=0`. Direct differentiation at fixed `F` gives

    eta=u^(m-h)*du/H_(0,z),
    dG=-kappa*eta  if {F,G}=kappa.

At `u=t^(-e)`, the order is exactly

    ord_t(eta)=e*(E-(m-h)-1)-1
                 >=e*(h-1-m/N)-1.

If `m<=N(h-1)`, this is at least `-1`; if strict, integrality of the
actual order makes it nonnegative. A rational exact differential in
characteristic zero cannot have a genuine simple pole: a pole of order `k`
in its primitive differentiates to order `k+1>=2`. If `eta` is regular at
all finite places of the smooth projective generic-fiber normalization and
has at most simple poles at infinity, a rational primitive has no poles and
is constant on every component, contradicting `eta!=0`. The finite-place
premise is therefore correctly kept separate and load-bearing.

## 3. All-degree monic-r theorem on R_n

After scaling `a` to one, substitute
`r=(q^n-u)/u^2` on `u!=0`. Multiplying by `u^(2M)` gives exactly

    H_0(u,q)=(q^n-u)^M
      +sum_(j<M,e<n) b_(j,e)(u)*u^(2(M-j))*q^e*(q^n-u)^j.

The lower terms have q-degree at most
`n(M-1)+(n-1)=nM-1`, so `H_0` is monic of exact degree `N=nM`. The generic
fiber equation is exactly `H_0-pu^(2M)=0`; no source polynomial was changed
by this field bookkeeping. Here `h=2`, `m=2M`, and `m/N=2/n<=1`.

The generic fiber is smooth: the critical locus of a nonconstant regular
function on the smooth surface has finitely many isolated points and finitely
many positive-dimensional components, each with constant F-value in
characteristic zero. The transcendental `p` avoids all such values.

Every finite-u place belongs to this same affine source fiber. The monic q
equation makes q integral over `k[u]`, and the monic r equation supplied by
`F-p=0` makes r integral over `k[u,q]`, for
`k=overline(C(p))`. Equivalently, a valuation with `v(u)>=0` has
`v(q)>=0` and then `v(r)>=0` by the two monic equations. Thus no branch at
`u=0` is silently replaced by the singular cleared plane model.

The R_n Poisson tensor is everywhere nondegenerate: at `u!=0`,
`{u,q}=u^2` is a unit, while at `u=q=0`, `{q,r}=1`. On the smooth generic
fiber its Hamiltonian vector field is nowhere zero, so its dual unit-time
form is regular at every finite place. On `u!=0` that form is exactly

    eta=u^(2M-2)*du/H_(0,q).

Lemma PO gives `E>=2M-2/n` and
`E-(2M-2)>=2-2/n`. Therefore eta is holomorphic at all infinity branches
for `n>=3`, and has at most simple poles for `n=2`. The time-form consumer
excludes every rational Poisson mate in `Frac(R_n)`, with no bound on M,
coefficient degrees, or mate support.

## 4. Native arbitrary-mate transfer

Let `K=phi_n^*Frac(R_n)` and `L=C(x,y)`. The decoder identities give
`[L:K]=n` finite separable and make `J_xy(P,-)` restrict to the R_n
Hamiltonian derivation for `P=F(phi_n)/n`. If a native rational `Q` satisfied
`J_xy(P,Q)=kappa`, then derivations commute with the finite separable trace:

    G=(1/n)*Tr_(L/K)(Q),
    J_xy(P,G)=kappa.

This `G` is a rational element of `K`, contradicting the surface theorem.
No polynomiality of the trace is assumed. Hence the native conclusion really
does cover mates not descending from R_n.

## 5. Old B_n specialization

For `B_n` and `H_0(q,w)=q^nF` monic in `w` of degree `d>=2`, with
`H_0(0,w)` squarefree, the generic equation is `H_0-pq^n=0` and

    eta=dq/H_(0,w).

At `q=0`, squarefreeness makes every point of the cleared plane curve smooth,
including points not represented by the original `q=0` components of B_n;
this is useful because a rational primitive on the actual open curve extends
to the same normalization, and eta is regular at those added points. At
`q!=0` the equation is the actual fiber, and the generic p avoids its
critical values. Taking `m=h=n,N=d`,
`n<=d(n-1)` for all `n,d>=2` (equality only at `n=d=2`) gives at-most-simple
infinity poles. The same trace argument transfers the obstruction to
arbitrary native rational mates. The squarefree and monic hypotheses are
therefore essential, not cosmetic.

## 6. Exact controls and scope boundaries

The packet's controls are consistent with the proof:

- `n=2,M=1,F=r` is the equality case. Its generic equation is
  `q^2=u+p*u^2`, and `eta=du/(2q)` has nonzero opposite residues on the two
  infinity branches; holomorphicity at equality must not be claimed.
- `q-u=p*u^2` has `H_(0,q)=1`, `eta=du`, and a primitive; its `N=1` data
  violate `m<=N(h-1)`.
- `z^N-u=p*u` gives `u=z^N/(p+1)` and
  `du/(N*z^(N-1))=dz/(p+1)`, correctly showing that parameter exponent one
  is outside the all-degree R_n application.
- `F=q^2-1/u` has `{F,q}=1`, but its cleared q-leading coefficient is
  `u^2`; the exact differential `-dq` occurs at the finite-u places omitted
  by a nonmonic model. It is not regular on X_n or a Keller example.
- In B_3, `F=w*r`, `G=-q/w` has rational bracket one, while
  `q^3F=w^2(w-1)` has a repeated q=0 root; this violates the BM squarefree
  premise and does not contradict the new theorem.

The remaining first source gap is not in the valuation proof. It is a legal
adapter from an arbitrary RNS/polynomial Keller source to a constant-leading
monic-r normal form in R_n (or to the old B_n monic chart). A general reduced
coordinate has top r-coefficient `sum_e b_(M,e)(u)q^e`; dividing by it is not
a legal polynomial normalization and can create precisely the missing finite
places. Normalization alone does not supply monicity.

## Verdict and proof boundary

`VERDICT: PASS` **for the stated constant-leading monic-r family in R_n and
the separately guarded monic B_n specialization.** The parameter-onset
lemma, time-form pole argument, finite-place valuation check, trace transfer,
and decoder scope are all supported under their literal hypotheses.

`REVIEWED SCOPE:` Lemma PO branchwise; the exact-time consumer including the
equality/simple-pole case; MR-NM for arbitrary `M,n`, coefficient degrees,
and mate support; finite places at `u=0`; native trace transfer; BM-NM with
constant leading coefficient and squarefree `H_0(0,w)`; and controls (A)--(F).

`FIRST BAD BRIDGE:` arbitrary Keller/RNS source => constant-leading monic-r
normal form in R_n (or the guarded B_n chart). No universal source adapter,
monic-key existence, or polynomial coordinate descent is proved.

`CONDITIONAL SUFFIX THAT SURVIVES:` every literal MR-NM first coordinate has
no rational surface mate and no arbitrary native rational mate; every literal
BM-NM coordinate has the same conclusion under its squarefree finite-q
guard. These results do not require a polynomial mate to descend.

`UNNECESSARY DEPENDENCIES:` the D0/06 divisor proof, the earlier reflection-
odd packet, and literature/novelty records are not needed for MR-NM. D0/04's
literal ring and decoder identities are the relevant adapter context; no
claim from the larger ring is silently transferred to an arbitrary source.

`NON-CLAIMS:` no arbitrary R_n first-coordinate coverage; no monic-key
normalization theorem; no exclusion of nonconstant top r-coefficients; no
coverage of r-degree zero; no rational-mate conclusion without the finite-
place hypotheses; no polynomial inverse, Keller counterexample, or JC2
closure; and no novelty claim.

`REOPENING CONDITION:` prove a source-preserving monic-r adapter retaining
all top-coefficient zeros and finite places, or establish a separate
time-form obstruction for the nonmonic class. Any such result must preserve
the native trace/decoder hypotheses rather than divide by a nonunit.

No PLAN, proof-graph, or route-ledger file was edited.
