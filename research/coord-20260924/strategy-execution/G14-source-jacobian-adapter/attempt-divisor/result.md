# G14 singleton (4,5): divisorial Jacobian adapter

24 September 2026. **SCOPED NO-GO for the order-only adapter.** For an actual
Keller source with singleton complete nonproper support of normalization
degrees (4,5), the common-model orders of `dP wedge dQ` give the reviewed
missing-prime, target-polar, and completion bookkeeping. Those orders and
their generic-fibre degree sums contain no marked finite critical-value
incidence. They therefore do not distinguish two simple `p`-folds with the
same value from two with distinct values. This does not rule out a stronger
source identity using coefficients, residues, or finite-fibre incidence.

## Exact claim and scope

Let `F=(P,Q): A^2 -> A^2` be an actual Keller pair with
`dP wedge dQ = c dx wedge dy`, `c != 0`. Assume the complete nonproper support
has one component `D`, whose normalization `nu` has
`p=P o nu`, `q=Q o nu` of degrees `(4,5)`. Use one smooth common completion
resolving `P,Q` and retaining the strict transform of the actual missing
prime, every target-polar divisor, and all boundary/completion divisors.
Write `omega=dx wedge dy`, `k_E=ord_E(omega)`, and, for the G08 source
projection `t`, `m_E=-v_E(t)`, `u_E=k_E+m_E+1`.

This package proves only that the cited *divisorial-order adapter* cannot
deduce equality or inequality of the two fold values. It makes no claim that
an actual singleton (4,5) Keller source with distinct fold values exists, and
does not revisit the degree-(4,5) curve calculation or the Chau screen.

## Common-model expansion

On every prime of the common model, the rational-form identity persists:

```text
ord_E(dP wedge dQ) = ord_E(c omega) = k_E.
```

At a generic point of each actual missing prime `Z_j` over `D`, let `e_j` be
the generic normal ramification index of the finite normalizer map. In
characteristic zero, choose local parameters `s` transverse to `Z_j` and `t`
along its normalization, and target parameters normal/tangent to the image
curve. The normal parameter pulls back to a unit times `s^e`; hence

```text
k_Zj = e_j - 1.
```

On a residue-degree-one local chart, write the leading expansion in `P,Q`
coordinates as `P=p(t)+a(t)s^e+O(s^(e+1))`,
`Q=q(t)+b(t)s^e+O(s^(e+1))`, after absorbing units and tangential terms.
It gives

```text
dP wedge dQ = e*(a*q' - b*p')*s^(e-1) ds wedge dt + O(s^e).
```

The displayed leading coefficient is the nonzero normal/tangent determinant
at a generic point. If this chart is unramified along the residue map over a
smooth simple projection fold, `p'(t0)=0` and `q'(t0) != 0`; the target
normal is then the `P` direction, so `a(t0) != 0` and the local order is
still `e-1`. For a higher residue degree, special-point orders can depend on
the local residue map; the generic divisorial order remains `e_j-1`. Neither
order compares `p(t0)` with `p(t1)` at another point of `D^nu`.

For any boundary blowup divisor on this model, the order is still the order
of the same source form. In SNC coordinates, a blowup at a smooth point of
one boundary component has `k_new=k_old+1`; at a crossing it has
`k_new=k_1+k_2+1`. These recurrences add orders; they do not compare finite
values of `p` at separate points.

For target-polar divisors, the reviewed G08 local expansions give, on the
same model,

```text
E in H_P:  k_E = -q_E-1,  u_E=m_E-q_E,
E in H_Q:  k_E = -p_E-1,  u_E=m_E-p_E.
```

Here `q_E=-v_E(Q)>0` on `H_P`, `p_E=-v_E(P)>0` on `H_Q`, and the other
target coordinate varies along the divisor. The complete generic-fibre
identities are

```text
sum_(H_P) q_E*d_P(E) = mu,
sum_(H_Q) p_E*d_Q(E) = mu.
```

Thus the signed target-polar source sums satisfy

```text
sum_(H_P) m_E*d_P(E) = mu + sum_(H_P) u_E*d_P(E),
sum_(H_Q) m_E*d_Q(E) = mu + sum_(H_Q) u_E*d_Q(E).
```

These are signed: `m_E` can be zero or negative, so the equalities give no
unconditional lower bound by `mu`.

All other completion divisors remain in the common model and retain their
signed orders; a component mapping to a target point is not assigned a
target-fibre degree merely from its order.

For the singleton support, G08's full source-coordinate identities reduce
to its displayed formula with `n_P(D)=4`, `n_Q(D)=5`:

```text
deg_z P = 4*sum_j(m_j*f_j) + mu
          + sum_(H_P,m_E>0) u_E*d_P(E)
          - sum_(H_P,m_E<=0) q_E*d_P(E),
deg_z Q = 5*sum_j(m_j*f_j) + mu
          + sum_(H_Q,m_E>0) u_E*d_Q(E)
          - sum_(H_Q,m_E<=0) p_E*d_Q(E).
```

The actual missing-prime Euler term is
`mu=1+sum_j e_j+sum_j sum_(a in Z_j)(d_a-e_j)`.
These exact identities keep actual missing primes separate from polar and
completion divisors. Their entries are generic degrees, residue/ramification
indices, local orders, and signed pole data. None records which finite values
of `p` are attained by its simple critical points.

## Order-only falsifier

The blindness is already visible in two formal local fold charts (these are
not asserted to glue to a global surface or come from a Keller source).
Using a common normal index `e` and separate local coordinates `z_i` at two
candidate marked points, take

```text
D: s=0,
P=c_i+z_i^2+s^e,   Q=d_i+z_i,
dP wedge dQ=e*s^(e-1) ds wedge dz_i.
```

Choose `d_1 != d_2`, so the two image points are distinct. The choices
`c_1=c_2` and `c_1!=c_2` give respectively equal and distinct `P`-fold
values, while the divisor order, local ramification index, and leading
Jacobian coefficient agree in both charts. Thus no implication from this
order data alone can decide the equality. This local falsifier retires only
the proposed divisorial-order inference; it is not an actual-source
counterexample.

## First unsupported bridge and missing invariant

The first unsupported bridge is

```text
actual singleton support of normalization degrees (4,5)
  -> the two simple roots of p' have the same p-value
```

The G08/G10c-style divisor ledger supplies the generic order `e-1`, the
signed completion orders, and the complete pole-degree sums, but none of
these is a finite critical-value relation. A common model can carry the
needed information only if it also retains finite-fibre incidence, beyond
the order list.

The missing source invariant is the source-certified, marked branch-value
map of `p=P|D^nu`: the critical scheme `V(dp)` together with its image under
`p`, retaining which critical points lie over the same value in the original
target frame. For a quartic with three simple critical points, this grouping
is visible as the root multiplicity pattern of `Disc_t(p(t)-X)`: a shared
critical value makes that branch polynomial have a repeated root.
Equivalently, one needs the labeled fiber-incidence data of `p(t)-a` at the
critical values, tied to the actual missing-prime label. The divisor of
`dp` alone gives ramification points and multiplicities, not the
identification of their images. The G14 equal-fold/A4 admission needs still
more profile data (the isolated A4 and other finite contacts).

## Falsifier and next attempt

**Falsifier for this scoped no-go:** a reconstruction of the repeated-root
pattern of `Disc_t(p(t)-X)` from only the listed divisorial orders, blowup
recurrences, and complete generic-fibre sums. The two local charts show that
the local divisor orders alone cannot do this. The reviewed global sums also
contain no branch-value term. A counterexample to an actual-source admission
assertion would require an actual Keller source with the same complete
degree/order ledger and distinct fold values; none is known here.

**Next attempt:** derive the marked critical-value incidence directly from
the actual normalizer map, for example by relating the discriminant of
`p(t)-X` and its labeled critical fibers to the finite target-fiber
decomposition of `(P,Q)`. Keep that coefficient/incidence information
separate from the divisorial-order ledger until a source theorem connects
them.

## Provenance

Current base: `6a6b9e60597db4ed483fd3bdad896c348d8eb0f6`. At the final freeze,
the tracked worktree and index diffs were empty; each patch digest is
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The
hashes below pin the exact inputs read for this attempt.

| Input | SHA-256 |
|---|---|
| G14 source-admission result | `ccfb64c2a0049bd14de012fa2c2258e3286c843850e608f6141872dc0bd5dfe5` |
| G14 source-admission review | `3c694b35bb54caf0a2b764264caac273d2d106584c354b69ffe910f866fecd86` |
| G14 mixed-fold result | `e9baa03879edc3a745c6584d11d40de7ecd32b98531404917eb7934b11d7f58c` |
| G14 mixed-fold review | `fe535170a5419c51b6eddb3d27237c74d68e7c16be491aace4d093a8d0961d16` |
| G08 divisor dictionary | `06aa33c03e73527f52a50f65ae453f7f2daa4c3ecb65ffbfa8855c1a61ac0256` |
| G08 independent review | `33848a5b9f64f568f4532ecd196635ea28c0a25cbaef4bead0d4d7344f0f931a` |
| G10c v2 result | `29b95a0aacc5a3787777d32cfba6a9df44cf455f5cef7c1097c673debfa57a8c` |
| G10c v2 review | `8c88f072c82db469918534a43443722db557a09b2f97fc2d98ac2fcde2b2ab74` |
| Mathematical contract | `45efb4961604999e598643a489f5a5a3975209776f2b0badb5ae7e84cf2482fe` |
