# Independent Luna MAX proof audit: arbitrary-frame orbit and fiber amplification

Requested reviewer provenance: **gpt-6-luna, MAX reasoning**. The serving
identity was not independently queried. This is an independent mathematical
audit of the frozen candidates, not promotion of proof-graph status.

## Verdict

**PASS WITH SCOPE** for both frozen claims. The arbitrary-frame theorem gives
necessary orbit, divisibility, and valuation constraints at the stated actual
missing divisor. The supplement validly strengthens those constraints by
amplifying every fiber of the retained source line. Neither result closes JC2,
excludes the residual case, supplies a selector, or bounds the generic degree
from above.

## Frozen-input audit

Both candidates are frozen against base
`823ca5119d402a94952bacf309b588a4a0ddc3b6`, which resolves in the repository.
The main addition patch is SHA-256
`179247b8963b2179a050167e7cf521b7a342b90ab01bdf93fbce259d1ac39b7c`; the
supplemental addition patch is SHA-256
`99512a6f5573061caca1e12695f3f75b711a708349f4bdfa2c68744409e1510d`.
I recomputed every input digest named by both freeze files (12 main and 9
supplemental entries, including the reviewed dependencies and local primary
paper); there were no mismatches. The source freeze digests are recorded in
`freeze.json`.

## Main theorem: cyclic orbit over the retained source line

I reconstruct the finite-group step as follows. In the extension
`E=C(c)(u)` over `K(c)=C(c)(A,B)`, the reviewed monomial result supplies
`h=[E:K(c)]`, `h|e`, and `A,B in C[u^h,c]`. The actual source formulas lie in
`C(u^s,c)`, where the reviewed primitive-inertia premise gives
`s=gcd(q,e,{j: beta_j != 0})` and `e=s e_M`; hence the tower gives `s|h`.
This `s` is the normal-cover index. It is distinct from the admission
stabilizer `g_stab=gcd(q,{q+e-j: beta_j != 0})`; the relevant relation is
` s=gcd(g_stab,q+e)=gcd(q,e,{j: beta_j != 0})`, not an identification of the
two indices.

The deck group of `E/L` and the roots-of-unity group `H` acting by
`u -> eta*u, c -> c` both fix the target field. They lie in the finite group
`Aut_K(E)`. Their commutator fixes `u` and is a translation in `c`; in
characteristic zero a nonzero translation has infinite order, so the groups
commute. Thus `H` preserves `L`. Its restriction kernel is exactly `mu_s`:
fixing `x=u^-q` requires `eta^q=1`, and then fixing `y` is precisely the
remaining support conditions `eta^e=eta^j=1`. A generator on `L` has order
`t=h/s`. This uses the restricted action on `L`; it does not identify the
complete monomial invariant field `C(u^h,c)` with `L` or claim that it contains
all of `L`. The displayed action has `sigma(x)=a*x` and
`sigma(y)=a^-1*y+r(x)` with Laurent `r`; a finite-order rational translation
with x-multiplier one must be zero. Thus `a` has order `t`, giving
`gcd(h,q)=s`. Artin's theorem yields `t|mu`, and `h|e`, `e=s e_M` yield
`t|e_M`.

For each nonidentity power, if its Laurent translation had no pole at `x=0`,
it would be polynomial and the finite-order triangular automorphism would fix
a point of that actual source line. Differentiating `F o sigma^j=F` at that
point and using the invertible Keller differential forces `D sigma^j=I`,
contradicting its nontrivial x-multiplier. Transporting the normalized
valuation of `x=0` by these powers therefore gives `t-1` distinct valuations
with `v(x)=1`, `v(y)<0`; they are actual missing height-one primes in `N`
because the automorphism fixes `K` and preserves its integral closure. Their
restrictions to `K` agree, so they lie over the same target divisor and have
the same intrinsic `e,f`. Distinctness follows because the retained
valuation has `v_0(y)=0`, unlike every transported one.

The retained divisor has `e_0=1` by étaleness. It has `f_0=1` independently
of any line-injectivity assertion: the restrictions `P(0,y),Q(0,y)` have
coprime derivatives by the Keller identity; polynomial Lüroth gives a
polynomial generator `ell(y)` for their field, and `ell'` divides both
derivatives, hence `ell` is linear. The same `e=f=1` holds on the orbit by
transport. The selected polar divisor is fixed by `H` (the u-adic valuation
is invariant under `u -> eta*u`) and is distinct from this orbit because its
x-valuation is negative while the orbit x-valuations are `1`. Consequently
there are at least `t` missing primes. The divisor-degree sum gives
`mu >= t+e_M*f_M` only if this selected divisor lies over the same target
divisor; without that incidence, only the separate constraints are justified.
Here `R=C[P,Q]` is a polynomial ring since the Keller pair is algebraically
independent, so the divisor valuation used in that sum is the ordinary
normal target valuation.

Finally, the explicit Laurent difference is
`sum_j beta_j (eta^q-eta^(q+e-j)) u^(q+e-j)`. Terms that can be poles in
`x` have exponent `kq>0`; the `k=1` coefficient vanishes identically. Every
nonzero orbit pole therefore has order at least two, which forces `q<e` if
`t>1`. This supports the stated `q>=e => h=s` and singleton-boundary
consequences without assuming that `x` has poles at all other missing primes.

## Supplement: closed lines and fiber amplification

The finite-immersion argument is valid. A nonconstant component of
`(P(0,y),Q(0,y))` makes `C[y]` finite over its image ring. That image lies in
the image of `N` in `C[y]`, so `C[y]` is finite as an `N`-module. Since the
actual source line is closed in the open source `X` and `X` is open in `Z`,
its map to `Z` is a locally closed immersion; a finite locally closed
immersion is a closed immersion. Thus `D_0` is an entire closed affine line
in `Z`, contained in `X`.

The automorphism over the target carries it to closed affine lines `C_j`.
Etaleness holds along each line because it holds on `D_0` and is preserved by
the automorphism. Every nonidentity line has its generic point outside `X`
by the main theorem. Since `X` is open, such a line cannot meet `X` at any
point; it is disjoint from `D_0`. Applying powers of the automorphism gives
pairwise disjointness of all `t` lines.

For a target point with `nu_p` points on `D_0`, their `t` translates are
`t*nu_p` distinct étale points in one fiber. This count is bounded by the
generic degree `mu`: choose disjoint analytic neighborhoods at these points,
use étaleness to obtain local inverse branches near `p`, and choose a point
in the common target neighborhood in the dense finite étale locus. The
branches give distinct points in its degree-`mu` fiber. This avoids assuming
flatness at the original special fiber.

The cited local primary source, Gwozdziewicz, Theorem 1.1 (1993), states
exactly that a polynomial map of the affine plane over an algebraically
closed characteristic-zero field with nonzero constant Jacobian is an
automorphism if its restriction to an actual affine line is injective. The
candidate's `x=0` is the actual source coordinate line in its contract. Since
the actual missing prime rules out automorphy, the restriction is not
injective and some `nu_p>=2`. Thus `mu>=t*nu_p>=2t`, with `mu/t` integral by
the main theorem; for `t>1`, `mu>=4`. No birationality-to-injectivity
shortcut is used.

## Scope boundary and corroboration

The finite verifiers `verify_orbit.py` and `verify_fiber_orbit.py` pass their
bounded exact controls. They corroborate the displayed formulas but are not
proof of the universal statements above. The main result gives no upper bound
on `mu`; the supplement gives a necessary lower bound, no contradiction when
`mu>=2t`, and no exclusion of `t=1`. Neither identifies the selected polar
divisor with the retained-line target curve absent the stated incidence
hypothesis. No generic source selector, primitive terminal, or JC2 closure
follows.
