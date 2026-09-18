# R27-A packet 00 — the trace-residue identity and where its content sits

18 September 2026. Controller. Status of the identity: **AUTHOR-PROOF** with an
exact checker whose oracle is independent (Groebner shape basis versus branch
residues). Status of everything after section 2: **OPEN**. JC2 is OPEN.

## 1. Statement and proof

Let `F=(P,Q)` be a dominant polynomial map `C^2 -> C^2` of generic degree
`mu`, `f in C[x,y]`, `c` generic, `F_c={P=c}` the fibre, `Fbar_c` the smooth
compactification of its normalization, and `d` generic. `Q` restricts to a
nonconstant rational function on each component of `Fbar_c`. A puncture
`gamma` (a place of `Fbar_c` not in `F_c`) is a *pole branch* if `Q->inf`
there, with pole order `e_gamma>=1`, or an *escaping branch* if `Q->b_gamma`
finite, with `ord_gamma(Q-b_gamma)=m_gamma>=1`.

**Identity.**

```text
Tr(f)(c,d) := sum_{F(p)=(c,d)} f(p) = - sum_{gamma} Res_gamma( f dQ/(Q-d) ).
```

*Proof.* The form `omega=f dQ/(Q-d)` is meromorphic on `Fbar_c`. Its affine
poles are the points `p` with `Q(p)=d`; for generic `d` these are simple zeros
of `Q-d`, and `Res_p(omega)=f(p)`. Its other poles are at punctures. The
residue theorem on each compact component gives the identity. QED.

**Shape of the puncture terms.** Let `A_gamma` be the pole order of `f` along
`gamma` (`A_gamma<=0` if `f` is regular there). At a pole branch,
`dQ/(Q-d) = d log Q - sum_{k>=1} (d^k/k) d(Q^-k)`, so the contribution is a
polynomial in `d` of degree at most `A_gamma/e_gamma`; for `f=1` it is the
constant `-e_gamma`, which recovers `mu = sum_{pole branches} e_gamma`. At an escaping branch,
`dQ/(Q-d) = sum_{j>=0} (-1)^j (Q-b)^j dQ/(b-d)^(j+1)`, so the contribution is a
principal part at `d=b_gamma` of order at most `floor(A_gamma/m_gamma)` with
coefficients `(-1)^j Res_gamma(f (Q-b)^j dQ)`.

**Corollary (trace criterion, standard).** `F` is proper iff every fibre has
no escaping branch iff `Tr(f) in C[c,d]` for all `f`. For a Keller pair this is
JC2 (proper plus etale gives a finite cover of the simply connected plane).

## 2. Checker record

`check_trace_identity_controls.py`, SymPy, 16 identity checks, 0 failures.
Predictions stated in the file header before the run; all held:

| Control | `mu` | escape | witnessed |
|---|---|---|---|
| `P=x+y^3, Q=y` | 1 | none | `Tr(f)` polynomial |
| `P=x+y^2, Q=y+P^2` | 1 | none | `Tr(f)` polynomial |
| `P=xy, Q=x` (not Keller) | 1 | `t->0`, `b=0` | `Tr(y)=c/d`, pole from the escaping branch only |
| `P=x+x^2y, Q=y` (not Keller) | 2 | `t->inf`, `b=0` | `Tr(x)=-1/d`; polynomial part from the `e=2` pole branch |

The oracle bug found on the first run (a constant denominator of `y=S(x)`
dropped) was in the oracle, not in the residue side; both sides now agree.
The common-power control `P=H^3,Q=H^5` is **not** a control for the identity:
`J=0` makes `F` non-dominant and the fibre of `F` empty. The control every
*closer* built on this identity must fail is the rational Kummer pair
`P=C^r, Q=C^s+Z/(rC^(r-1))`: there `Q` has finite poles on the fibre, which
add punctures the identity does not see; a closer must use the absence of
such punctures, i.e. polynomiality of `Q` at finite points.

## 3. What is automatic and what is not

The identity holds for every dominant map, so by itself it constrains nothing.
Its content is what is known about each side *separately*.

Automatic (no content):

- rationality of the puncture sum as a function of `(c,d)`;
- the polar locus of `Tr(f)` lies in `A_f`;
- the count of escaping branches over each component of `A_f` versus Chau's
  `(m r, m s)` parametrization; this is already `R20_HGEN_GAP`.

Not automatic, and the target of step 2:

**(a) Two-sided consistency.** The identity has a twin on fibres `Q=d` with
`f dP/(P-c)`. Both describe the same rational function `Tr(f)`. Along each
component `Gamma` of `A_f`, the pole order of `Tr(f)` and its leading
coefficient (a function on `Gamma`) are therefore computable twice: from the
escaping branches of `P`-fibres (`A_gamma, m_gamma` and the residues
`Res_gamma(f (Q-b)^j dQ)`) and from the escaping branches of `Q`-fibres. For
the RNS survivor both branch systems come from the same Newton data, so the
exponents may agree automatically; the leading coefficients need not.

**(b) The normalization.** With `A` the integral closure of `C[P,Q]` in
`C(x,y)`, `Tr(A) subset C[P,Q]` (`docs/proof.md`, Theorem 3). Hence every
element of `A` has zero principal parts at all escaping branches. Since
`A != S` exactly when escaping branches exist, the principal-part map
`S -> (principal parts along A_f)` has kernel containing `A` and is nonzero on
`S/A`. The Keller condition enters through `R17_LIOUVILLE_RESIDUE_INVARIANT`:
`Res_gamma(x dy)=0` on every branch, which is the `j=0`, `f=x`, `Q`-replaced-
by-`y` instance of the same calculus.

**(c) Kill condition.** If for the RNS survivor the leading coefficients in
(a) are identities in the Puiseux data (equal for every choice of the free
branch coefficients), the bridge is a restatement of
`R17_RESIDUE_METHOD_BOUNDARY` and R27-A is retired.

## 4. Step 2, frozen packet

```text
TERMINAL CLAIM: for the RNS survivor at a multiple nonzero face root, the
  two-sided leading-coefficient consistency of (a) along the component of
  A_f carrying the escape values b_gamma(c) is not automatic.
ESTABLISHED: the identity (section 1); R17 escaping-branch construction;
  R20 branchwise finite limits on split clusters; Chau's (m r, m s).
FIRST GAP: the Q-fibre escaping-branch data of the survivor have never been
  written down; only P-fibre branches were analysed in R17/R20.
FALSIFIER: an exact instance (a rational or polynomial control with a
  multiple face root and escaping branches, e.g. the polynomial non-Keller
  family P=x+x^2 y^k, Q=y) on which the two leading coefficients differ, or
  agree identically; either outcome decides the packet.
FORBIDDEN: identifying source ramification with target degree; using the
  common-power control as a dominance control; promoting a fixed instance.
CHECK: write both branch systems for P=x+x^2 y^k, Q=y (k=1,2,3) and for the
  first RNS survivor shape with a double face root; compute pole orders and
  leading coefficients on both sides; compare.
PREDICTION: exponents agree on every instance; leading coefficients agree on
  the non-Keller family (nothing forces them apart) and the question is open
  on the RNS shape, where kappa enters through Res(x dy)=0.
```

Owner: controller. Expected end of step 2: 20 September.
