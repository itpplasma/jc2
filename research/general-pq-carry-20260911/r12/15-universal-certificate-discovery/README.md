# R12-15 universal certificate discovery

Status: **response-block mission delivered at AUTHOR-PROOF scope; independent review pending.** Universal H9/H10 and unrestricted JC2 remain open.

Base/main rechecked at `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Branch: `worker/r12-15-universal-certificate-discovery-20260916`.
Controller scope read at `worker/r12-ctl-synthesis-20260916@d77dd5c4638d062010febbe115fa059e395c4d66`.

## Read order

1. `REPORT.md` — original universal response-block proof, cyclic Fitting certificate, all-depth determinant, and exact source-free calibration.
2. `02-critical-filtration-and-contact-source-coordinate.md` — continuation: leading-center filtration, first-escape common-power cancellation, and the universal fractional-power `kappa` source coordinate.
3. `03-controller-handoff.md` — exact cap semantics and the interfaces delivered to R12-10 and R12-03.
4. `00-working-packet.md` and `01-escape-row-attack.md` — frozen predictions/provenance, including the strict escape conjecture that was repaired rather than silently retained.

## Primary exact results

For

```text
H_theta(U)=U'-(theta/d)*quo(B'U,B)
```

on the degree-`<d` response domain modulo constants, the packet proves an explicit unipotent Toeplitz diagonalization

```text
H_theta P = P diag(1-theta,...,d-1-theta)
```

with no nonprescribed denominators. Hence

```text
coker H_theta ~= A/(prod_{k=1}^{d-1}(theta-k))
```

with explicit quotient-valued separator, Fitting generator and cofactor identity. The actual canonical-source response has `theta_j=d(S-j)/M`, giving the complete resonance list and the all-depth determinant recurrence.

The capped resonance is essential: at `d=2`, `B=z^2+1`, `theta=1`, the capped response kills `U=z`, while the unrestricted source section uses a defect outside the cap. This is retained as a mandatory regression/control.

The continuation also proves:

- exact leading-center exponent transport through every radial adapter;
- additive contact excess and the theorem that a first nonnegative angular escape is a common-power tangent whose top binomial-defect coefficient cancels;
- the terminal fractional-power identities, with `c=(m+n)E-1`,

```text
[x^c] Hbar^(n/m) = -C/(m D h0 k0 c),
[x^c] Kbar^(m/n) =  C/(n D h0 k0 c),
```

so for `C=-H*kappa` these are literal all-degree coefficient recurrences equal to prescribed-unit multiples of `kappa`.

These statements are response/contact certificates. They are **not** renamed as a separator of the complete raw H10 matrix. R12-10 must transport caps and every mark through the coordinate isomorphism; R12-03 needs an explicit chain-map/block identification before consuming the block as part of raw H10.

## Reproduce

The original checker uses Python + SymPy:

```sh
python3 check.py --json results.json
```

Expected result:

```text
PASS: 719 exact assertion groups; no float arithmetic
```

The continuation checker uses only the Python standard library (`fractions`):

```sh
python3 check_critical_filtration.py
```

Expected result:

```text
PASS 1400
```

`results.json` and `critical-filtration-results.json` record the respective executed scopes. Finite checks regress the written all-degree proofs; they are not extrapolated into H9/H10.

## Evidence boundary

No repository-wide gate, independent referee promotion, or Gate-F promotion is claimed. The controller's requested R12-15 deliverable is complete at author-proof/discovery-worker scope: exact all-degree response identities, literal certificates, cap-resonance control, all-depth recurrence, countercontrols and explicit handoffs. The remaining universal producer is outside this block: a complete-mark nilpotence/Fitting/incidence witness that R12-10/R12-03 can use to prove H9/H10.
