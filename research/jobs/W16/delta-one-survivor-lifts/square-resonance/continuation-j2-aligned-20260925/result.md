# Aligned square profiles through the corrected J2 row

25 September 2026. **FINITE-LAYER EXTENSION; full arrays remain unresolved.**
This note corrects one J2 indexing error in the frozen full-array handoff and
gives exact same-pair arrays through `R2`, the corrected `J2`, and the top
three membership rows in an aligned sample. The calculation has `kappa != 0`
and allows every resonance constant `C`. It is not a full polynomial pair.

## Scope and corrected coefficient

Keep the selected `q_chart=1,n=3,beta=s` carrier, with the marked repeated
root at `s=0`, and use the source-relevant sample `(d,h,k)=(3,2,3)`. Thus
`p=6,q=9,w=5,D=13`. Normalize `alpha=beta=gamma=sigma=1` and let
`kappa` be any nonzero complex number. The two aligned profiles are
`S_ode=s^4` (`e=2`) and `S_ode=s^6` (`e=3`). No claim is made for arbitrary
`d>=3`; that whole degree range remains in the capsule scope.

For `A=sum A_i z^i`, `G=sum G_j z^j`, the frozen full Jacobian identity is

```text
A_s*(w*G-z*G_z) - (p*A-z*A_z)*G_s = h*kappa*z*B^(h-1).
```

Direct coefficient extraction gives

```text
J2(correct): (w-2)A0'*G2 - p*A0*G2'
 +(w-1)A1'*G1 -(p-1)A1*G1'
 +w*A2'*G0 -(p-2)A2*G0'
 = h*(h-1)*kappa*B0^(h-2)*B1.
```

The prior frozen continuation at
`continuation-full-array-20260925/result.md` (SHA256
`a89a27918ef6b9e576b020a7e1eba6ab4353903bb1853aadde8a426132b3e2cd`)
interchanged the weights on `A0'*G2` and `A2'*G0`. This is a formula defect
in that displayed J2 row; its independently recorded review therefore needs
reopening for that claim. The coefficient above follows directly from the
full identity, and `reproduce.py` checks it by extracting coefficients from
that identity itself.

## Dependency audit

The same old J2 weights occur in the parent capsule `result.md` (SHA256
`5ab559b475f32e88b3527ca7358498d050ee0eee04a4a856de6e505b0f70fc60`), its
frozen `candidate.patch` (`5fa222a948603ad895fc9458fe0dd2d294e403f88a3e34ece790e06429e1935f`),
and the quartic/sextic child results (hashes recorded in the capsule freeze).
The constant-profile child also prints a substituted J2 with the same
incorrect `A2'` weight. Both the initial capsule review
`review-independent-luna-low/review.md` and continuation review
`continuation-full-array-20260925/review-independent-luna-low/review.md`
contain a J2 audit claim; the latter says the displayed J2 agrees with the
parent system. Those particular J2 claims and their PASS dispositions are
invalid pending fresh independent Luna review. The frozen continuation result
itself is SHA256
`a89a27918ef6b9e576b020a7e1eba6ab4353903bb1853aadde8a426132b3e2cd`. This
addendum leaves all frozen source and review files untouched.

Affected review records are
`research/jobs/W16/delta-one-survivor-lifts/review-independent-luna-low/review.md`
(SHA256 `8f3d8001a02927d5b232112c61e0ba85681d93dba9161bfd3c757e573f48853a`)
and
`continuation-full-array-20260925/review-independent-luna-low/review.md`
(SHA256 `8978f687c608eb2d4b36132c9785afaf3c37abc9155eda2e9b8c17ec9213a8ce`).
The queue capsule is `docs/queue/w16.yaml`, entry `square-resonance`; it says
only that the next rows are R2/J2 and the full membership/endpoints remain
open. The graph node `W16_DELTA_ONE_SQUARE_RESONANCE_FIRST_LAYER_NOGO` says
only that first-layer assignments do not solve the full array. Those queue
and graph claims remain accurate; their review reference must be treated as
stale specifically for the J2 formula audit.

The defect is localized to the `m=2` Jacobian coefficient. The full J
identity, the general `J_m` formula, and its `m=1` coefficient use the right
weights. The power expansion `R2`, the ODE solution, the first-row assignment,
the first membership compatibility, and the endpoint-index formulas do not
depend on the bad `J2` display and remain intact. The queue note in
`docs/queue/w16.yaml` and graph `next_test` only direct the worker to impose
`R2/J2` with later rows; they do not encode the faulty weights. The graph's
first-layer claim and the queue's statement that the assignments are not full
arrays remain correctly scoped. Their evidence pointer to the old continuation
review is stale specifically for J2 pending re-review. No queue or graph file
was edited.

## Exact same-pair finite prefixes

Choose

```text
A1=(p/s^2)A0, B1=(q/s^2)B0,
A2=binom(p,2)A0/s^4, B2=binom(q,2)B0/s^4.
```

Then `R0,R1,R2` vanish since the degree-two truncations of `A/A0` and
`B/B0` are the first terms of `(1+z/s^2)^p` and `(1+z/s^2)^q`, and
`hq=kp`. The literal membership expressions for `j=p,p-1,p-2` and
`j=q,q-1,q-2` are polynomials; at the last row the three coefficients
cancel exactly. These use the same arrays as the Jacobian rows.

For the quartic profile, the arrays are

```text
A0=s^12, A1=6s^10, A2=15s^8;
B0=s^18, B1=9s^16, B2=36s^14;
G0=s^10, G1=(kappa/3)s^7 +(C+5)s^8,
G2=(4kappa/3)s^5 + T*s^6.
```

For the sextic profile, they are

```text
A0=s^18, A1=6s^16, A2=15s^14;
B0=s^27, B1=9s^25, B2=36s^23;
G0=s^15, G1=(kappa/6)s^10 + C*s^12 + 5s^13,
G2=(2kappa/3)s^8 + 4C*s^10 + 10s^11 + T*s^9.
```

Here `T` is the homogeneous solution of corrected `J2`; the verifier sets
`T=0`. Direct substitution gives `J0,J1,J2` exactly for every `C` and every
`kappa != 0`. Thus the corrected next layer also does not select or exclude
the resonance constant in these aligned degree-three samples.

## What remains coupled

These are finite coefficient prefixes, not complete arrays. Since `D=13`,
the full common-power identity still has the untested zero rows `z^3` through
`z^12`, followed by its coupled rows defining every `G_j` and its upper
support cutoff. All later `J_m` rows, all literal membership rows
`H^P_j,H^Q_j`, and both actual endpoints remain imposed on this same pair.
In particular, the low ordinary-`t` Jacobian endpoint and the high endpoint
`A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1)` have not been solved here.
The full `R/J/H` system on the marked same pair for arbitrary `d>=3` remains
the first gap. No zero-J family, endpoint surrogate, or full-array existence
claim is used.

## Reproduction and provenance

Run `python3 reproduce.py` in this directory. It uses exact SymPy arithmetic
and independently extracts `R0..R2` and `J0..J2` from the full identities,
then checks the literal top three P and Q membership rows for each profile.
It also confirms that the old weighted J2 expression is nonzero on these
corrected samples. The output is a finite-layer behavioral check only. Base
commit, file hashes, and scope are recorded in `freeze.json`; no shared state
was edited.
