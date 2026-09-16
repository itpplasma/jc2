# R9-03 adversarial audit of the boundary proof

Status: worker self-audit. This is not an independent review and does not promote project status.

Base truth: `main` at `2eee20e8262c66033c8242ba76061f175d71436d`.

## 1. Reviewed inputs versus new claims

### Reviewed input used

The load-bearing existence of a polynomial source solution is exactly Theorem 1 of

`r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md`.

The active proof graph node `direct-h9-source-face-theorem-and-cone-bound` records this source-face theorem at `PROVED-HERE-scoped-independent-review`; its independent Opus audits reconstructed the source-face existence and the radical/polynomial form. Its active boundary explicitly leaves the **universal adapted H9 collapse OPEN**. R9-03 uses only Theorem 1, not the open AS(c;E_-) conclusion.

H6's literal marked Laurent atlas is registered as `direct-h6-marked-laurent-atlas`, and U1's finite marked normal form as `direct-u1-marked-laurent-normal-form`, at their scoped reviewed statuses. No open H6/U1 adapted-collapse assertion is imported.

### Unreviewed R7 claim deliberately not used

The proof graph node `r7-h9-h10-joint-dichotomy-author-proofs` says the R7 positive-defect continuation is review-pending and its checker fails an assertion concerning a positive contact normal. R9-03 independently proves the all-normal gate `Z>0,D>0 => T>0`, the next-choice theorem and termination. The R7 result is provenance/context only.

## 2. Root-switch audit: Z<=0

The initial H6 top is

```
M(u)=u^r0 product_i (u^h-lambda_i)^e_i,
W=rho*r0-h*s0>0,
p=rho-h-1,
0<=s0<r0,
sum e_i=L_face>=1,
lambda_i!=0.
```

Thus `M` has the root `0` and at least one nonzero root, so `deg rad(M)>=2`. The reviewed source theorem applies to `A=M^m`, spectral degree `mW`, source parameter `T=p+1`. With `V=rad(M)R`, it gives

```
W V'-(p+1)(M'/M)V=C0,
C0!=0,
rad(M)|V.
```

Assuming every root has `(p+1)E_alpha<=W`, the rational function `V^W/M^(p+1)` has no finite pole. Since `deg V>=2`, the nonconstant source forces top-degree cancellation `W deg V=(p+1)deg M`, so there is no pole at infinity. It would be constant, contradicting its logarithmic derivative `C0/V`. This proof uses no division by `Z`.

At the toric root, `Z=h(s0-r0)<0`; therefore the positive root is nonzero. H6 deck conjugates of the selected nonzero root have the same multiplicity and positive defect. One representative is selected without quotient or averaging; the whole orbit remains in the mark ledger.

**Gate result:** PASS.

## 3. Slope <=1 and equality audit

For any actual positive face

```
D=bW-aE>0
```

in a positive-defect state,

```
b/a>E/W>1/(p+1),
T=(p+1)b-a>0.
```

At slope one, `a=b=1`, so `D=W-E>0`. If `p=0`, positive defect gives `E-W>0`, contradiction. Hence `p>=1` and `T=p>=1`. No tied coefficient is divided by; the complete face is retained.

**Gate result:** PASS.

## 4. Strict-face common-power audit

At a strict event `Delta=LD-T>0`, the full face bracket lies above the source and vanishes. The dedicated lemma `r9-03-common-power-lift-20260915.md` proves, without assuming squarefreeness, that

```
H=lambda Q^m,
K=mu Q^n
```

for an actual polynomial face

```
Q=delta^k t^l psi(delta^b t^a),
k>=0,l>=1,R=deg psi>=1.
```

The proof uses the angular one-variable relation, UFD in `C[v]`, both `m` and `n` deck characters to force the common root into one residue class modulo `a`, and the extreme monomial to prove nonnegative delta exponent. No effective-root quotient is taken.

After a lower-endpoint slide, a later downward sweep cannot acquire a first face from a higher spectral row; `r9-03-downward-face-monotonicity-20260915.md` proves the weight difference only grows as slope decreases. Hence the maximal-spectral-endpoint hypothesis of the common-power lift persists.

**Gate result:** PASS.

## 5. Complete-source next-choice audit

For

```
h(v)=v^l psi(v^a)
```

the reviewed source theorem gives

```
D V'-T(h'/h)V=C v^p,
C!=0,
rad(h)|V.
```

The next-choice proof assumes for contradiction

```
Z0=(p+1)k-l<=0,
Tr-D<=0 for every nonzero r-fold root.
```

For `Psi=V^D/h^T`:

- at a nonzero root, the nonzero source forces `ord V=1` and `D-Tr>0`, so `Psi` has a zero;
- at zero, either the pre-source coefficient cancels and `ord Psi=0`, or `ord V=p+1` and `ord Psi=-a Z0>=0`;
- at infinity, `deg V=p+1` gives order `aZ>0`, while larger degree forces `D deg V=T deg h`, giving order zero.

Thus `Psi` would be regular on `P^1` and constant, but

```
Psi'/Psi=C v^p/V !=0.
```

The alternatives are therefore exhaustive. Repeated root multiplicities are used directly.

**Gate result:** PASS.

## 6. Well-founded decrease audit

### Slide

If `Z0>0`, then `k>=1`; `R>=1` gives `k<E,l<W`, hence

```
kl<EW.
```

The new contact denominator is not inferred from global top spectral degree. It follows from

```
Delta=b(Ll-p-1)-a(Lk-1)>0,
Lk-1>0,
```

so `Ll-p-1>0`.

### Nonzero-root lift

For a nonzero `r`-fold root, `r<=R<=E/b` and `D=bW-aE<bW`, hence

```
rD<EW.
```

The new budget is exactly

```
B0_new=LD-T=Delta>0.
```

The new source order is `T-1>=0`, with nonzero coefficient `-a c(0)gamma^p` up to the accumulated nonzero chart scalar.

Thus after the one-time bad-root switch every strict transition decreases the positive integer `EW`. The cover degree may grow, but the number of strict transitions is bounded by the decreasing integer; no cover-index cycle can create an infinite chain.

**Gate result:** PASS.

## 7. Infinite Laurent-tail audit

### Failure found

The first termination draft incorrectly claimed root recentering preserves literal finite support. Negative Laurent powers produce infinite Taylor tails. This is recorded in `r9-03-failed-finite-support-and-repair-20260915.md`.

### Repair

The reviewed state class needs only finite **upper** spectral degree. For any positive threshold `epsilon`, a lower row `j<W` with regular coefficient valuation `eta_j>=0` can tie at slope >=epsilon only if

```
j>=W-E/epsilon.
```

Hence only finitely many lower rows can compete above `epsilon`; higher rows are globally finite and, after a slide, cannot re-enter a downward sweep. Taking `epsilon=w_c>0` proves an attained first event.

**Gate result after repair:** PASS.

## 8. First-event/contact audit

With

```
B0=LW-p-1>0,
w_c=(LE-1)/B0,
```

one has

```
Ww_c-E=Z/B0>0,
(LD-T)/a=B0(w-w_c).
```

If no break occurred at or above `w_c`, the leading coordinate faces there would be singleton proportional monomials and have zero bracket. Every other bracket pair has smaller weight, while the nonzero source term `c(0)t^p` has exactly the missing maximal weight `pb`. Contradiction.

At an event exactly at `w_c`, all tied terms are included in `H,K`; lower terms cannot contribute at source weight, so

```
J(H,K)=c(0)t^p,
LD=T,
D,T>0.
```

This is a complete-pair source contact, not F-only source-solubility.

**Gate result:** PASS.

## 9. Ramified-cover / polynomial-mark audit

The exact adapter lemma `r9-03-adapter-valuation-transport-20260915.md` proves:

- each angular/root adapter is an injective exact field pullback;
- its spectral leading row is the actual associated-graded initial form for the composite valuation on the original field;
- negative modes remain complete regular rational/formal coefficients at nonzero selected roots;
- the exact coordinate determinant transports the nonzero source;
- every original H6 polynomial-image, rectangle, face and deck condition remains attached to its original preimage element;
- every new ramification deck orbit is retained; no character projector or quotient is applied.

Thus the terminal contact is an actual selected valuation/place of the original marked H6 pair, not an abstract germ obtained by forgetting descent.

**Gate result:** PASS.

## 10. Opposite endpoint audit

Actual inversion `s=t^-1` gives source exponent `-p-2` and transforms a weight `-ar+bj` to `-ar-bk`, `k=-j`. It does not give a reciprocal positive slope. The boundary proof never uses it. U1's opposite endpoint remains an attached exact record.

**Gate result:** PASS.

## 11. Nonprimitive/effective-root audit

No transition factors `Q=B^g` and descends to `B`; no H6 or angular deck subgroup is quotiented. Actual repeated multiplicities `r` enter the next-choice theorem and successor state. Therefore a root quotient cannot annihilate the source character because there is no root quotient.

**Gate result:** PASS.

## 12. Downstream scope audit

The parallel R9-02 branch currently contains only `packet-001-open-anchor-20260915.md` and explicitly remains OPEN. R9-03 therefore terminates at its exact entered-contact domain and does not claim R9-02's desired contact exclusion/collapse.

This matches R9-03's mission clause requiring composition with the positive-contact lane. It does **not** close universal H9/H10 or JC2 by itself.

## 13. Finite regression

Predictions were committed before execution in `check_r9_03_h9_boundaries.py`. The finite integer checker passed:

```
positive_defect_states=2392
subunit_positive_faces=14316
unit_positive_faces=8703
identity_checks=2310308
slide_successors=387240
root_successors=1712466
```

The computation is regression evidence only; no finite extrapolation is used in the proof.

## Audit conclusion

Two issues were found during adversarial review:

1. false literal finite-support preservation after a root lift;
2. omitted higher-row discussion after lower-endpoint slides.

Both were committed as failures/repairs before further use. With the repairs and the downward-face lemma, no remaining R9-03 boundary sector is left as an assumption. The only downstream OPEN item is the separate entered-contact mission R9-02.

## Persistence decision

**FOLLOW THROUGH TO DELIVERY.** Publish a consolidated theorem/delivery packet and a separate integration proposal; verify branch head and read back all critical files. No further mathematical boundary gap is presently identified on this worker branch.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
