# Independent review: bounded `Y_1` reconstruction

19 September 2026. Independent review of
`118-reconstruction-lane/README.md` and
`118-reconstruction-lane/reconstruct_y1_boundary.py`.

## Verdict and exact scope

**VERDICT: PASS WITH SCOPE.** The supplied replay is exact and the displayed
bounded conclusion is correct: the boundary-compatible candidate
`(P,Q)=(q,s)` has generic degree 3 but is not Keller, and no target function
`Q` represented by a coordinate-degree-at-most-two polynomial in
`QQ[q,w,r,s]` can satisfy `J(q,Q)=1`. The rank-9/rank-10 obstruction is a
characteristic-zero linear obstruction, not a timeout or a numerical rank
calculation.

This review does not claim that the surface has no higher-degree regular
extension, that another boundary coordinate cannot work, or that another
finite-normalization surface cannot reconstruct a Keller pair. It makes no
counterexample claim and does not edit `PLAN.md`, the proof graph, route
ledger, frozen registry, or the lane packet.

## Frozen packet

The review was run in the shared worktree at
`HEAD=23ee7f08c977b77a1483676811768c6fb691c851`. The lane was untracked at
review time; these SHA-256 digests freeze the reviewed inputs:

```text
882dee79c0339621a1a794be242c284f938540c5074b26ccbe43de31fca140ed  118-reconstruction-lane/README.md
dfa7a35554e0170e0d17ad9f825140045e593ab903d343e2d0ad936d7b945959  118-reconstruction-lane/reconstruct_y1_boundary.py
8cd6b36d00cd0401b7d520f3661cac2bd99966912e0a0fc9bfc98796b3ee3faa  frontier-native-fiber-trace-20260919/02-finite-normalizer-and-surface-control.md
b55b13286d599feebe38adf8f6d49c2bbd7762062e61673a0a2ffa5474160fdb  keller_pair_certificates.py
```

The replay used SymPy 1.14.0.

## Supplied replay

The command

```text
python3 research/r30-general-polar-rules/118-reconstruction-lane/reconstruct_y1_boundary.py
```

returned

```text
status: BOUNDED_RECONSTRUCTION_OBSTRUCTED
boundary limit_(q,w,r,s): (0,0,1,t)
candidate P: x
candidate Q: y*(y*(x*y + 1) - 1)
candidate Jacobian: 3*x*y**2 + 2*y - 1
candidate_generic_degree: 3
candidate_is_keller: false
full_pair_certifier: REJECTED
full_pair_certifier_message: Not a polynomial Keller pair: constant nonzero Jacobian required
monomial_count: 15
derivative_matrix_shape: [15, 15]
rank_Qy_map: 9
rank_augmented_for_Qy_eq_1: 10
left_null_value_on_target_derivative_1: 30
```

The script also passed `py_compile`. The full-pair rejection occurs from the
exact symbolic Jacobian check before any resource-limited generic-fibre
calculation.

## Boundary geometry and path

For `a=1`, the source note gives

```text
q=x,  w=1+x*y,  r=y*(1+x*y),  s=y*(y*(1+x*y)-1)
```

and the defining equations include

```text
q*r = w*(w-1),
q*s = (w-1)*(r-1),
w*s = r*(r-1).
```

On `q=w=0`, the second equation forces `r=1`, while the third then imposes
no condition on `s`; hence the missing boundary is exactly the line
`E={q=w=0,r=1}` with parameter `s`. This is the relevant `Y_1` boundary
statement, not merely a formal chart.

Substituting

```text
y=T,  x=-T**(-1)+T**(-2)+t*T**(-3)
```

gives the exact identities

```text
(q,w,r,s)=(-T**(-1)+T**(-2)+t*T**(-3),
           T**(-1)+t*T**(-2),
           1+t*T**(-1),
           t).
```

Therefore the image tends to `(0,0,1,t)` as `T` tends to infinity, with
`s=t` identically. The escaping path genuinely realizes the whole boundary
line and establishes the claimed nonproper-value control for this candidate.

## Candidate, Jacobian, and generic degree

The regular candidate is

```text
P=q=x,
Q=s=x*y**3+y**2-y.
```

Since `P_x=1` and `P_y=0`,

```text
J(P,Q)=Q_y=3*x*y**2+2*y-1.
```

This is visibly nonconstant, so the pair is not Keller. The certifier's exact
rejection is consequently correct; it is not a failed or exhausted search.

The generic-degree result can also be checked without trusting the producer's
reported staircase. Over `K=QQ(U,V)`, the generic ideal is

```text
(x-U, U*y**3+y**2-y-V).
```

Eliminating `x` leaves a cubic in `y` whose leading coefficient `U` is a
nonzero element of `K`. Thus the quotient has `K`-basis
`1,y,y**2` and dimension 3. The exact verifier independently displays the
equivalent lex basis

```text
x-U,
y**3 + y**2/U - y/U - V/U,
```

with standard monomials `(1,y,y**2)` and one verified S-pair. Hence generic
degree 3 is an exact field-degree statement even though the Jacobian is not
constant.

## Coordinate-degree-at-most-two obstruction

Fixing `P=q=x`, the Keller equation normalized to one is `J(q,Q)=Q_y=1`.
Every polynomial in `q,w,r,s` of coordinate degree at most two is represented
by the 15 monomials

```text
1, q, w, r, s,
q^2, qw, qr, qs, w^2, wr, ws, r^2, rs, s^2.
```

Pulling these representatives back to `QQ[x,y]` and differentiating in `y`
gives an exact 15-by-15 coefficient matrix. A separate direct SymPy 1.14
calculation (formed from these pullbacks rather than reading the lane's JSON)
returned

```text
rank(d/dy span) = 9
rank([d/dy span | 1]) = 10.
```

The rank result has the following compact left-null certificate. If `c_m`
denotes the coefficient of monomial `m` in a derivative polynomial from this
span, then every such derivative obeys

```text
6*c_(x^2*y^4) - 15*c_(x^2*y^3) + 10*c_(x^2*y^2)
  + 10*c_(x*y^2) - 15*c_(x*y) + 30*c_1 = 0.
```

For the desired derivative `1`, the left side is `30`, so `Q_y=1` has no
solution. Surface-ring relations can only identify two of the 15
representatives; they cannot enlarge their pulled-back derivative span, so
this proves the stated obstruction for every regular coordinate-degree-≤2
class with `P=q`. In fact the same functional rules out every nonzero
constant value of `Q_y` in this ansatz, while the reviewed normalization only
needs the value 1.

## First open implication and non-claims

The first unresolved reconstruction step is exactly the extension beyond this
finite ansatz: either a higher coordinate-degree `Q`, a different boundary
coordinate/choice of `P`, or a different surface must be analyzed. The packet
does not test those cases. In particular, it does not turn the cubic regular
candidate into a Keller pair, does not provide a polynomial inverse, and does
not supply a characteristic-zero noninvertibility certificate for any Keller
map. The appropriate evidence class is therefore the lane's
`EXACT-COMPUTATION-SCOPED` bounded control.
