# R9-03 repair: a slid exposed vertex need not be the top spectral row

Status: **OMITTED CASE RECORDED AND REPAIRED** on the worker branch.

## Omission

After the strict face

```
Q=delta^k t^l psi(delta^b t^a),
W=l+aR,
E=k+bR,
R>=1,
```

is crossed toward smaller slope, the successor `(W_new,E_new)=(l,k)` is an exposed endpoint but `l<W`. The old endpoint and possibly other rows with spectral index `j>l` remain in the complete pair. Therefore local finiteness cannot be justified by looking only at rows `j<W_new`.

## Repair

At every current state the exact complete pair has a **finite upper spectral degree**, even if its lower Laurent tail is infinite. Fix an exposed vertex `(W,E)` and a positive threshold `epsilon` (in the termination proof, `epsilon=w_c>0`). Split competitors into two sets.

### Higher rows: j>W

There are only finitely many such integer indices because the complete pair has a finite upper spectral degree. All of them are retained and tested for their actual tie slopes.

### Lower rows: j<W

Coefficient regularity gives `eta_j>=0`. A lower row that can tie `(W,E)` at a positive slope at least `epsilon` satisfies

```
(E-eta_j)/(W-j) >= epsilon,
```

hence

```
j >= W-E/epsilon.
```

Only finitely many integer indices satisfy this bound.

The same argument applies separately to both coordinates. Thus the union of all higher-row competitors and all lower-row competitors capable of a tie at or above `epsilon` is finite.

Consequently the first break at or above the positive contact threshold `w_c` is attained even after lower-endpoint slides. No row is deleted; the infinite tail is retained below the irrelevant slope threshold.

## Exposing interval after a slide

At the crossed face slope `w_old`, both endpoints tie. Immediately on the smaller-slope side, the lower-`t` endpoint `(l,k)` strictly dominates the old endpoint `(W,E)`. Because the set of competing tie slopes in a compact positive interval below `w_old` is locally finite by the argument above, there is a nonempty interval on which `(l,k)` is the exposed singleton vertex. This is the interval from which the next contact-slope sweep starts.

## Source-order budget is not rederived from top spectral degree

The initial H6 state has `B0=LW-p-1>0` from the global top-row source-order bound. After a slide, we do **not** reuse that top-row argument. Positivity is inherited from the crossed strict gap:

```
Delta=b(Ll-p-1)-a(Lk-1)>0,
Z0>0 => k>=1 => Lk-1>0,
```

so

```
Ll-p-1>0.
```

Thus the contact-slope denominator remains positive without falsely treating `l` as the global maximum spectral degree.

## Persistence decision

**FOLLOW THROUGH.** The slide state now has a complete local-finiteness proof including all higher rows. Continue the audit of exact source transformation and marked pullback; then publish the consolidated delivery with both repairs incorporated.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
