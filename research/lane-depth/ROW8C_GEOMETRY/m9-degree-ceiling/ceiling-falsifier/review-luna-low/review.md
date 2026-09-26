# Independent review: m=9 equation-ledger falsifier

25 September 2026. **PASS at equation-ledger scope; no actual-source conclusion.**

## Verdict and exact scope

The frozen numerical assignment satisfies the displayed pointwise Jacobian,
complete contact, per-row RH, union RH, and DVR equations. It therefore
refutes the implication that these equations together with the reviewed
no-crossing condition force `mu < 24`. It is not an actual-source example and
does not refute an actual-source ceiling. The first missing restriction is as
stated in the candidate: realization of the assigned residue map and all
retained contacts by one source satisfying the full normalizer and boundary
hypotheses (and the resulting source-wide DVR sum).

## Independent arithmetic and incidence check

The two frozen polynomials have disjoint root sets: `phi_0` has roots
`0` (multiplicity 2) and `±i/sqrt(8)` (simple), while `phi_1` has four
simple roots. The shift is nonzero. At `z=2`, `phi_0(2)=231/4` and
`phi_1(2)=925/16`, so 2 is outside both root sets. Thus for
`q(s)=s^6+2`, each selected root has six distinct preimages of index 1.
The only critical points are 0 and infinity, each of index 6, over values
2 and infinity. The full RH sum is `5+5=10=2*6-2`; no selected-root
ramification or point over a finite value is omitted.

For every point over a root, `e=1`, `k=m-1`, and `rho=beta=0`; hence
`e(m-k)=1=rho+1-beta`. Assigning one retained divisor term with coefficient
1 and intersection multiplicity `m` yields the full local contact `S=m`.
This includes contact 2 at each of the six preimages of the double root.
The totals are 18 for row 0 and 24 for row 1, equal to `delta*d_i`.
There is no marked divisor incidence in these rows, so the separation/no-crossing
condition is respected. This verifies numerical divisor bookkeeping only; it
does not construct the divisors or prove their simultaneous source realization.

For row 0, `(n,d,K,nu)=(3,4,1,18)`, so `delta(d-K)=18=rho+nu-beta`
and `R=delta(n-d+K)+rho-beta=0`. For row 1,
`(n,d,K,nu)=(4,4,0,24)`, giving `24=24` and `R=0`. In the union,
`delta(n-d_0-d_1+K)=6(7-4-4+1)=0`; the finite nonroot value 2 contributes
5 and infinity contributes 5, totaling 10. The same partition gives 10 in
each separate row. With `r_B=3`, `epsilon_B=4` and the formal single DVR row
contributes `epsilon_B*delta=24`.

I found no incompatible root multiplicities, hidden marked crossing, omitted
ramification, or arithmetic defect. The use of a retained contact term is
permitted by the equation ledger; its existence in an actual source is
precisely outside the claimed scope.

## Verified frozen hashes

All hashes listed in `freeze.json` match the corresponding files, including
the candidate SHA-256
`da3beb0e2e36773690ddb829abebeef933e134d9e5e504be71e2800df498afb5` and
patch SHA-256
`86ccf127403af74a1e193cf51667b05fa651cbc234f5f40855d38c04268ff481`.
The base commit pinned in the freeze is
`3b455ae1cb7dda56aad4e6fce8a3cca7a5420094`.
