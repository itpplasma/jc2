# Rootwise-to-global image: termination block

**Result: precise block with one endpoint identity and the exact degree-3d fiber.**
This is a continuation of the author-level J2 parameterization in
`astra-xhigh-20260926T013522Z/result.md`. It does not provide fresh independent
review, a full-array contradiction, or a source pair.

## Degree-3d specialization

Retain the unchanged source pair and the complete finite arrays in
`research/jobs/W16/strict-delta-one/strict-membership/result.md`. In the
notation of the parameterization, let `deg(r)=3d` and
`m*=min(p,q,w)`. The hatted leading term `Ahat0(0)` is nonzero, so its local
modulus `u^(2 ord_0(Ahat0))` is 1. The infinity congruence is therefore empty:
infinity solvability is automatic in this stratum.

The finite correction modulus and infinity degree cap specialize to

```
deg(U2)=3(p-m*),       Ninf=3p-6.
```
Since `m*>=2`, the CRT correction has degree at most `3(p-m*)<=Ninf`; thus
all compatible saturated finite-root congruences glue with the marked
infinity condition, exactly as the parent theorem states. The resulting
second-layer fiber remains

```
X=Xstar+U2*T,
Y=Ystar+(k/h)(B0/A0)U2*T,
F=Fstar+(w/p)(G0/A0)U2*T+C2*K2,
deg(T)<=3m*-6, C2 in C.
```
Its dimension is `3m*-4`. These calculations close the local-to-global
question at layer two. They impose no later power row and no terminal array
coefficient.

## Exact relation of the retained low endpoint to the full Jacobian row

Write the ordinary coefficients of the *same* pair as
`P=sum a_i(s)t^i`, `Q=sum b_i(s)t^i`, and
`W=Q^h-lambda*P^k=sum g_i(s)t^i`. The R identity gives

```
g0=b0^h-lambda*a0^k,
g1=h*b0^(h-1)*b1-lambda*k*a0^(k-1)*a1.
```
The coefficient of `t^0` in `J(P,W)=P_s W_t-P_t W_s` is

```
a0'*g1-a1*g0'
 = h*b0^(h-1)*(a0'*b1-a1*b0'),
```
where the two terms containing `lambda*k*a0^(k-1)*a0'*a1` cancel. Thus
`a0'*b1-a1*b0'=kappa` is precisely the low ordinary-t coefficient of the
full Jacobian identity, once the full R identity is imposed. This is an exact
coupling, but not an additional obstruction beyond R and J. Usually the
endpoint uses lower ordinary coefficients distinct from `A2,B2`. There is an
important overlap when `p=2`: then `A2=a0`, and if also `q=3`, `B2=b1`, so
the low Jacobian row directly cuts the J2 affine fiber. The exact
specialization and scalar discriminator are recorded in
`endpoint-overlap.md`. Thus the endpoint cannot be treated as disjoint from
J2 in that minimal stratum.

The other low endpoint identity is also just coefficient extraction from R,
namely `g0=b0^h-lambda*a0^k`. The chain identity stated in the source packet
propagates this row to the high endpoint, but does not eliminate any coefficient
without the intervening full rows.

## Precise unresolved bridge

For general `(p,q,w)` the J2 local congruences, including infinity, yield the
nonempty affine fiber above whenever their finite saturated tests pass. They
do not prove polynomial termination at the exact array lengths `(p,q,w)`.
The endpoint is one full-system coefficient identity and usually involves
coefficients outside the J2 fiber. In the overlapping `p=2,q=3` case it
couples the scalar fiber parameter to the remaining lower coefficient `B3`;
conditional on fixing that coefficient it selects at most one scalar, as
detailed in `endpoint-overlap.md`. Whether any such choice extends through all
remaining R/J/H rows is unresolved. Establishing a termination restriction requires
eliminating or solving the remaining full rows together with every literal
membership row on the same P,Q arrays.

**Block:** no full-power/termination restriction on the degree-3d affine
fibers has been established. In the exceptional `p=2,q=3` stratum the exact
low-endpoint coupling to `B3` is known but its compatibility with later rows
is unresolved.
A purported
rootwise/global or J2-residue obstruction in this stratum would be false; the
next valid discriminator must use actual finite-array termination and the
full system. No q-chart or source-to-cover transfer is made.

## Evidence paths

- Exact J2 parameterization and degree formulas:
  `research/jobs/W16_REFILL/d1-obstruction-operator/rootwise-to-global-image/astra-xhigh-20260926T013522Z/result.md`.
- Complete strict arrays, literal membership conditions, and endpoint equations:
  `research/jobs/W16/strict-delta-one/strict-membership/result.md`.
- Full-array status of the known square-resonance profile:
  `research/jobs/W16/delta-one-survivor-lifts/square-resonance/continuation-full-array-20260925/result.md`.

No files outside this worker output directory were changed.
