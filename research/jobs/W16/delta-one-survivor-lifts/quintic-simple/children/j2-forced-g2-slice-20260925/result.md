# Corrected J2 gate excludes one quintic-simple prefix

25 September 2026. **Sharp slice obstruction; not a uniform profile result.**
This packet preserves the independently reviewed correction at
`children/qcap-j2-correction-20260925/`. It tests the exact R2 and top-cap
sample already used in `children/qcap-j2-20260925/` against the corrected J2
gate, with J1 and nonzero kappa imposed on the same prefix.

## Scope and exact slice

Keep the selected `q_chart=1,n=3,beta=s` carrier and the original marked
coordinate `s`. Set

```text
rho=(s-2)^5*(s-5),  a=2, b=5, d=4, h=3, k=2,
p=12, q=8, w=6, D=18, lambda=1,
A0=rho^6, B0=rho^4, G0=rho^3.
```

Both marked roots are distinct and nonzero. The profile has admissible even
`d>=4`, coprime `h,k>=2`, and `D+2=p+q=20`. No normalization of `s` is used.

Use the exact R1/R2 and top P/Q-cap assignment

```text
A1=12*(s-2)^15*(s-5)^3*s^16,
K=42*s^20+1260*s^19,
A2=(1/6)*A1^2/A0+rho^2*K,
B1=(2/3)*rho^(-2)*A1,
B2=(2/3)*K.
```
The inherited exact verifier checks R2 and the literal `H^P_(p-1),
H^P_(p-2), H^Q_(q-1), H^Q_(q-2)` top rows, with its mutated-K negative
control. These are the specified first/R2/top-cap rows only; the bottom
ordinary-t endpoints and remaining H rows remain required and are not claimed
here.

The J1 ODE correction is

```text
Z=(2*(s-2)+3)/(27*(s-2)^4),
G1=(w/p)*rho^((w-p)/2)*A1+G0*Z.
```
Direct exact extraction of the J1 left side gives `kappa=-2`, so this slice
retains the required nonzero constant on the same coefficients. In particular,
this is not the zero-J control.

## Uniform J2 normal form for comparing the forced row

There is a useful exact compression before specializing the slice. Set
`T=rho'/rho`, `a1=A1/A0`, `a2=A2/A0`, and
`Z=G1/G0-(w/p)*a1`. Using R1 and J1 to eliminate B1 and kappa, direct
simplification of the corrected residual gives

```text
F2_correct/(A0*G0) = M' + T*M,
M = w*a2 + w*(w-p)/(2p)*a1^2 + (w-1)*a1*Z.
```

The cancellation uses the parameter identity `p+q+w-2=h*q`. Since the J2
G2 terms are `-p*A0*W*(G2/W)'` and `G0/W=gamma*rho`, J2 is equivalent to

```text
G2 = (G0/p)*M + C*W,  C in C.
```
This formula is an exact differential solution conditional on the same R1/J1
rows; it does not identify its right side with the high power row. The next
coupling remains the equality of this expression with
`[u^(w-2)](Bvee^h-lambda*Avee^k)` on the same full arrays. The exact verifier
checks the symbolic normal-form identity using independent indeterminates.

## Corrected gate fails at both marked roots

Compute

```text
N2=(w-1)*A1'*G1-(p-1)*A1*G1'
    +w*A2'*G0-(p-2)*A2*G0',
F2_correct=N2-h*(h-1)*kappa*B0^(h-2)*B1.
```
The verifier extracts `[z]B^(h-1)` directly from the exact quadratic B jet and
checks its coefficient is `(h-1)*B0^(h-2)*B1`; it also checks that the old
missing-factor RHS differs on this `h=3` slice. Exact factor/valuation
arithmetic gives

```text
ord_(s=2)(F2_correct)=14,  leading coefficient in (s-2) is -208735410585600,
ord_(s=5)(F2_correct)=2,   leading coefficient in (s-5) is 120271149091422557830810546875000.
```
The polynomial has degree 49. The corrected necessary gate asks for orders
`5p/2-1=29` at `s=2` and `p/2-1=5` at `s=5`; both fail.

For any polynomial `G2`, J2 rewrites as

```text
(G2/W)'=F2_correct/(p*A0*W),  W=rho^((w-2)/2).
```
The two failed valuations are necessary for this derivative identity. Thus no
polynomial `G2` can satisfy J2 for this exact first/R2/top-cap/J1 assignment.
Any complete same-pair extension would have its `G2` fixed by `R_(D+2)` and
would still be polynomial, so that later forced value cannot repair this slice.

To keep the later row explicit, write
`Avee(u)=u^p*A(s,1/u)` and `Bvee(u)=u^q*B(s,1/u)`. Since `pk=qh` and
`pk-(D+2)=w-2`, the exact forced coefficient is

```text
G2=[z^(D+2)](B^h-lambda*A^k)
   =[u^(w-2)](Bvee^h-lambda*Avee^k).
```
The verifier checks this identity with generic finite arrays. It does not
assign the still-missing bottom coefficients of this prefix or claim a full
power array. The point of the gate failure is that every possible polynomial
value forced at that later row is ruled out for this fixed prefix.

## Boundary and provenance

This excludes one exact nonzero-kappa slice, not every A1/K assignment and not
the whole quintic-simple profile. It does not solve the bottom ordinary-t
endpoints or remaining membership rows; these remain constraints on any other
candidate. No full pair, uniform incompatibility, chart admission, W16 result,
or JC2 conclusion follows. The first remaining profile-wide question is
whether some other full same-pair assignment survives the corrected gate and
then matches its actual `R_(D+2)` coefficient and both endpoints.

The exact checker is `verify_gate_slice.py`. It uses rational polynomial
arithmetic, direct coefficient extraction, root-local orders at both marked
roots, the inherited exact R2/top-cap behavioral verifier, and a generic
reverse-coefficient oracle for `G2`. This continuation does not change the
prior correction or any shared status/rule/queue file. Fresh independent review
is still needed before any integration or promotion.
