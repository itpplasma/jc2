# Independent review: q=2 weight-degree family

**Verdict: PASS WITH SCOPE.** The all-row weight divisibility argument correctly excludes the stated terminal profiles conditional on an actual admitted chart with exactly `q=2,e=1,beta(w)=w^2`. It does not establish chart admission or a source-wide exclusion.

## Freeze and provenance check

Reviewed the exact result and patch named by `freeze.json`, with base `117ed60745402fe6964669866bd2287c9da192d9` (also current `HEAD`). SHA-256 checks match:

- result: `1ce4a975161b08eb80bb2569e1c3866236609b20357930b5b9d2f019cea4d297`
- patch: `93f8c8bd28bdef54907dde91cad8c55257b03287dd21bb46fd00461a973a3398`
- prior all-row result: `edacaacb6ede5f3c98411825a2b0579794eff5c9371cc2721e3a8cbe6db277c2`
- prior all-row review: `205e4437c2532196200f5068d7179512f46c22329954a2f9be952852ce986026`

The two prior packet hashes match the entries in this result's freeze. The exact patch is a new-file patch for the supplied result and contains no other changes. I treated the prior packet only as an input and independently rederived the family argument.

## Independent derivation

For `X=w^2`, `Y=w^-3(c-w^2)`, a monomial expands as

`X^aY^j = sum_(ell=0)^j binom(j,ell)(-1)^(j-ell)c^ell w^(2a-j-2ell)`.

Group terms by `nu=2a-j` and define `C_(nu,F)(z)=sum_(2a-j=nu)c_(a,j)z^j`. At fixed `ell`, distinct `nu` have distinct powers `w^(nu-2ell)`, so they cannot cancel. Membership in `C[w^-1,c]` therefore requires, for each `nu>0`, the coefficients of `z^ell` in `C_(nu,F)(z-1)` to vanish for `ell=0,...,ceil(nu/2)-1`. This is exactly `(z+1)^M | C_(nu,F)(z)`, `M=ceil(nu/2)`, and accounts for every row.

Since `j=2a-nu`, every term in this weight polynomial has parity `j == nu (mod 2)`, so `C(-z)=(-1)^nu C(z)`. Divisibility at `-1` with multiplicity `M` consequently gives the same multiplicity at `+1`. A nonzero weight polynomial must have degree at least `2M=2ceil(nu/2)`.

For `P`, the leading term in `Y` is `alpha*rho(X)^h Y^(dh)`. Its nonzero `X^(hR)Y^(dh)` coefficient ensures that the weight `nu_P=h(2R-d)` polynomial has degree exactly `D_P=dh` (no other monomial contributes to its `z^D` term). Likewise `nu_Q=k(2R-d)` and `deg C_(nu_Q,Q)=D_Q=dk`. If `R>d`, each `nu>D`, contradicting the lower degree bound. If `R=d`, then `nu=D`; whenever `D` is odd, `2ceil(D/2)=D+1`, again a contradiction. For odd `d`, coprimality of `h,k` means they cannot both be even, so at least one of `dh,dk` is odd and the profile is excluded. For even `d`, both are even and this leading-weight argument does not exclude the diagonal.

The top source row is `2R<=3d`; thus the `R>d` cases compatible with that filter have `d<R<=floor(3d/2)`, also subject to `gcd(d,R)>=3`. At `R=d`, all odd `d` (necessarily `d>=3` under `G>=3`) are excluded. The cases left by this test are `R<d`, and `R=d` with even `d`, subject to the stated source filters. In particular, at `d=R=3`, every coprime `h,k>=2` is excluded, including `(m,m+1)` for all `m>=2`.

## Scope boundary

The proof uses pullbacks of source polynomials into the cover chart and preserves `K_source=C(w^2,y) subsetneq K_cover=C(w,y)`; it does not identify `u` as a source coordinate. The profile `beta=w^2` is conditional: compatibility with necessary admission conditions is not construction of an actual source/chart. Additional beta terms, other `(q,e)`, and the surviving degree regimes are not excluded by this theorem. No graph, queue, PLAN, or proof status is changed.
