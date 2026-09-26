# Collision-pencil properness: a separation norm and the exact exceptional set

**AUTHOR-LEVEL — independent review required.** 26 September 2026.
Consumer: `W16_SCOPE_ASSEMBLY`. Worker 3.6, Astra xhigh.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

**Delta.** The reviewed single-line collision criterion extends to a flat,
quasi-finite collision pencil. Away from the zeros of the two leading
source coefficients, properness is equivalent to absence of poles of one
specific field/algebra norm. There can be no cancellation in that norm's
finite boundary divisor on this open set. A polynomial immersion control
shows exactly why the excluded degree-drop fibres must still be checked.
This narrows the source-global gap; it does not exclude a Keller source.

## Fixed source and precise statement

Keep the unchanged pair `P,Q in C[x,y]`, `P_x Q_y-P_y Q_x=kappa != 0`.
Write `c=x`, and let `m=deg_y P`, `n=deg_y Q`. If either degree is zero,
its divided-difference equation and the Jacobian imply that the other
restriction is affine linear on every fibre, so the collision scheme is
empty. Below assume `m,n>=1`, with leading coefficients `a(c),b(c)`.
No coordinate change, covering field, or substitute source is used.

Put

```
p=(P(c,s)-P(c,t))/(s-t), q=(Q(c,s)-Q(c,t))/(s-t), delta=s-t,
B=C[c,s,t]/(p,q), D=Spec B, pi:D -> A1_c,
Sigma=V(a*b), U=A1_c \ Sigma.
```

The following assertions hold, with the empty scheme allowed.

1. `delta` is a unit in B; `(p,q):delta^infinity=(p,q)`.
   Thus D is the full ordered off-diagonal scheme, including multiplicities.
2. D is a complete-intersection curve, flat and quasi-finite over A1.
   More precisely these conclusions apply when D is nonempty; there are
   no vertical components, isolated extra components, or infinite fibres.
3. Let `B_eta=B tensor C(c)`, a finite-dimensional algebra, and set
   `N(c)=det(m_delta:B_eta -> B_eta)` (set N=1 if D is empty).
   This norm is over the pencil field C(c), not the target field or a
   Kummer chart field. Then N is nonzero rational. For every `c0 in U`,

```
pi is not proper over any neighborhood of c0  <=>  ord_c0 N < 0.
```

   In particular N has no zeros on U. Properness over U is equivalent
   to `N in C[c,1/(a*b)]*`. This is an all-degree statement.
4. Globally pi is finite/proper exactly when N has no poles on U AND
   the saturated projective closure of D has no infinity point over Sigma.
   If finite and nonempty, B is finite free over C[c], its positive rank
   is even, every fibre has that length, and `N in C*`.
   Hence properness by itself does not produce a collision-free fibre.

## Proof, including all endpoints

**Diagonal and flatness.** On `s=t`, p and q become `P_y,Q_y`.
The exact Jacobian gives `(p,q,delta)=(1)`, so delta is a unit modulo
(p,q). Explicitly,

```
E=(P_x(c,s)*q-Q_x(c,s)*p-kappa)/(s-t) in C[c,s,t],
delta^(-1)=-E/kappa in B.
```

Each fibre parametrization `y -> (P(c0,y),Q(c0,y))` is immersive.
It is finite onto its image because one nonconstant polynomial makes y
integral over the image coordinate ring. Its normalization has a finite
map from A1, unramified at every finite point: ramification would make
both derivatives zero. Complete the normalization to a smooth curve of
genus g. Its points at infinity have preimages only at infinity of P1,
so there is exactly one, totally ramified of index d, the degree of the
normalization map. Riemann-Hurwitz gives

```
-2=d*(2*g-2)+(d-1), hence -1=d*(2*g-1), hence d=1 and g=0.
```

The parametrization is therefore birational, and its distinct collisions
lie over the finite singular set of its image. Each fibre of D is finite.
Since D is cut out by two equations in A3, every nonempty component has
dimension at least one; finite fibres force dimension one and domination
of A1. The ideal has height two and is a complete intersection, hence
Cohen-Macaulay with no embedded associated primes. Consequently every
nonzero polynomial in c is a non-zero-divisor in B. Torsion-freeness over
the PID C[c] proves flatness. Generic finiteness gives B_eta as claimed.

**Compactification.** Let bar(D) be the scheme-theoretic closure in
`A1_c x P2_[S:T:Z]`. Use the homogenized ideal
`(p^h,q^h):Z^infinity`, not the raw two homogeneous equations.
Its infinity set `E_inf=bar(D) intersect V(Z)` has finite support:
no closure component lies wholly at infinity, and bar(D) is a curve.
Properness holds near c0 iff E_inf has no point over c0. This follows
also from the valuative criterion; it retains every branch, including
`[1:0:0]`, `[0:1:0]`, and `[1:1:0]` when present.
Affine plus proper is finite, so this is also a finiteness criterion.

**No cancellation at stable degrees.** Normalize each reduced horizontal
component of bar(D). At an infinity branch above `c0 in U`, at least
one of s,t has a pole. Equality of the same source P values, with a(c0)
nonzero, forces both to have the same pole order r>0. Their leading
ratio `lambda=lead(t)/lead(s)` satisfies `lambda^m=1`.
But p=0 has leading coefficient

```
a(c0)*lead(s)^(m-1)*(1+lambda+...+lambda^(m-1)).
```

Thus lambda cannot equal 1 in characteristic zero. Applying q=0 gives
`lambda^n=1` as well. In particular

```
lambda in mu_gcd(m,n) \ {1},    ord_branch(delta)=-r<0.      (*)
```

Both endpoints escape, and both target coordinates have poles of orders
mr and nr. These are target-infinity branches, not points of the finite
normalizer over the affine target. If m or n is one, (*) rules out such
branches automatically.

On affine branches delta is a unit, so has order zero. The valuation of
the determinant norm N is the sum of the orders of delta over all
branches of the generic collision algebra, weighted by their positive
generic local lengths. This remains true for nonreduced generic
components: filter their Artin local algebras by the maximal ideal; the
determinant is the residue-field norm to the power of the local length.
Over C all closed residue degrees are one. Thus at c0 in U,

```
ord_c0 N = -sum_(infinity branches over c0) length_j*r_j.
```

There is no compensating positive term. This proves the exact norm test.
At Sigma the leading-term argument fails, so the full infinity scheme
must be retained. Finally, in the finite case both delta and its inverse
act on the finite free C[c]-module B; their determinants are inverse
polynomials, hence constants. Swapping s,t acts freely on every finite
fibre, proving that the common length is even. A nonzero finite flat
algebra has a nonempty fibre everywhere.

## Hostile controls and reproducible evidence

`verify.py` uses exact rational polynomial arithmetic. These are controls,
not asserted actual missing-prime Keller sources.

* **Actual Keller positive control:** `P=c+y^2, Q=y`, J=1; q=1, D empty.
* **Stable-degree escaping immersion:** `P=y^2, Q=y^4+c*y^3-y`.
  Every fibre is immersive. Its entire collision scheme is
  `t=-s, c*s^2=1`; N=`-4/c`. Both leading coefficients are 1, so
  Sigma is empty. The two collision points escape at c=0, exactly detected by
  the pole. The full Jacobian is `-2*y^4`, not a Keller constant.
* **Degree-drop control defeating a global scalar-norm shortcut:**
  `P=c*y^2-2*y`, `Q=c^2*y^3-3*c*y^2+(3-c^2)*y`.
  All fibres are immersive. The complete ordered collision scheme is
  `c!=0, s=1/c+1, t=1/c-1` and its swap. Thus N=`-4` although
  pi is not proper at c=0. The two points coalesce in direction at
  infinity while their separation stays constant. Precisely here
  `a=c,b=c^2` vanish. No affine collision survives at c=0. J is
  nonconstant; this does not refute a full Keller-source implication.
* **Proper positive-length control:** `P=y^2-1,Q=y^3-y`, independent
  of c, gives two constant collisions, N=-4, J=0. Thus properness,
  immersion and constant norm are compatible with positive length.
* **Mutation:** delete `-y` from the stable-degree control. At c=0
  `P=y^2,Q=y^4` has infinitely many distinct collisions; its derivative
  vanishes at y=0. The immersion premise, and hence quasi-finiteness,
  fails. Diagonal saturation must not be silently omitted here.

The reviewed formal exact-J control is also preserved: with
`h+3*h^2/4=c`, its collision algebra over C[[c]] is
`s+t=0, s^2=1+3*h/2`. This is finite etale of rank two and still has
collisions. Its separation norm is `-4*sqrt(1+3*c)`, a formal unit.
The passage from formal units to constants is specific to a *global*
finite free algebra over C[c]; formal exact-J properness does not give
an empty fibre. The reviewed rational secant control likewise permits
collisions escaping to infinity and warns against scalar residue traces;
our determinant norm is not that sign-cancelling residue trace.

## First gap, surviving suffix, and next action

The assigned single-line reduction was already reviewed. The new
implication pursued here is the all-fibre properness test above, not
another proof that immersion differs from injectivity.

**First gap:** no current complete same-source membership/Jacobian result
forces N to have no poles on U, or eliminates the saturated infinity
branches over Sigma. Even proving those would leave the possible
positive constant collision rank; an independently proved empty fibre
or rank-zero conclusion is still required. Nothing here supplies it.

**Surviving conditional suffix:** a genuinely empty fibre is an injective
restriction on an actual affine source line. The already reviewed
Gwozdziewicz consumer then applies to the unchanged polynomial Keller
map. If properness is established, one empty fibre makes every fibre
empty, by flatness.

**Strongest next discriminator / cross-profile transfer:** for each full
source profile, use its actual leading coefficients to identify Sigma;
compute or constrain the *generic separation determinant* and the exact
saturated endpoints over Sigma. Common leading forms `r(c)^h,r(c)^k`
put Sigma precisely at the roots of r. On their complement all escape
is simultaneous source/target infinity with the nontrivial root-of-unity
condition (*). At roots of r retain every cancellation and branch; the
constant-norm degree-drop control is the mandatory hostile test.
This replaces unbounded collision searches by one generic norm plus the
exact exceptional boundary, and prevents properness being mistaken for
an injective-line producer. The actual affine missing-prime charts alone
do not describe the target-infinity branches in (*).

All input/result hashes are in `freeze.json`. No shared state, commit,
push, source transport, or mathematical promotion was performed.
