# R9-03 theorem: boundary sectors terminate in the positive-contact lane

Status: **AUTHOR PROOF on this worker branch**, not promoted to `PROVED HERE`.

This note composes the preceding worker lemmas into one all-normal marked transition theorem. It rederives the required termination rather than promoting the unreviewed R7 all-normal extension.

## 1. State and invariant

A positive-defect state consists of the SAME complete marked pair, an exposed common vertex

```
(mW,mE), (nW,nE),
E,W>=1,
1<m<n, gcd(m,n)=1,
```

and a nonzero leading source

```
J(F,G)=c(delta)t^p+lower t rows,
c(0)!=0, p>=0,
Z=(p+1)E-W>0.                                  (1)
```

It also carries the exact composite pullback to the original H6 chart, every original polynomial-image/rectangle/face mark, the deck action without quotient, and the original U1 opposite-end record `E_-`.

Define

```
L=m+n,
B0=L W-p-1.                                     (2)
```

At the initial H6 spectral vertex the top common-power rows have zero bracket, so the nonzero source satisfies `p<=LW-2`; hence `B0>=1`.

For the complete boundary process use the lexicographic integer complexity

```
C=(b, E W),
```

where `b=1` only before a nonpositive-defect selected root has been replaced by the positive root of `r9-03-root-defect-switch-20260915.md`, and `b=0` thereafter. The root switch strictly decreases the first entry. Every later nonterminal move strictly decreases `EW`, as proved below.

## 2. Exact contact slope

For a positive-defect state with `B0>0`, define the real contact slope

```
w_c=(L E-1)/B0.                                  (3)
```

A direct calculation gives

```
W w_c-E = Z/B0 >0.                               (4)
```

Thus a primitive integer normal representing `w_c=b/a` has positive face weight `D=bW-aE>0`. By the slope-boundary gate, its transformed source parameter `T=(p+1)b-a` is also positive.

For an arbitrary positive slope `w=b/a` define

```
D/a=wW-E,
T/a=(p+1)w-1.
```

Then

```
((m+n)D-T)/a = B0 (w-w_c).                      (5)
```

So `w=w_c` is exactly the source-contact equality and every face above it has strict gap.

## 3. A first event must occur at or above the contact slope

Start in the current exposing interval and decrease the slope toward `w_c`. The complete pulled-back pair has finite support at every stage: the original H6 pair is finite Laurent, a slide changes no coordinates, and a nonzero-root lift substitutes monomials by finite binomial expansions. Therefore only finitely many break slopes occur in any bounded interval.

Suppose no break occurred at or above `w_c`. At `w_c` the two leading faces would then consist only of the proportional monomials

```
alpha delta^(mE)t^(mW),
beta  delta^(nE)t^(nW).
```

Their bracket is zero. Every other pair of monomials has strictly lower `w_c`-weight. But by (5) the nonzero source `c(0)t^p` lies exactly at the maximal bracket weight. It could not be produced. Contradiction.

Hence a first event `w_*>=w_c` exists.

- If `w_*=w_c`, the complete tied faces satisfy

```
J(H,K)=C t^p, C!=0,                              (6)
```

with `D,T>0`. This is a genuine positive-pole source contact and is the terminal handoff to the positive-contact lane.

- If `w_*>w_c`, equation (5) gives a strict gap `Delta=(m+n)D-T>0`. The complete faces have the common-power form `Q^m,Q^n`, and `r9-03-all-normal-next-choice-20260915.md` supplies an exact positive-defect successor.

No assumption `w_*>1` is present.

## 4. Strict decrease for the lower-vertex successor

Write the strict common face as

```
Q=delta^k t^l psi(delta^b t^a),
deg psi=R>=1,
W=l+aR,
E=k+bR.                                         (7)
```

If the next-choice theorem supplies

```
Z0=(p+1)k-l>0,
```

slide to the lower exposed common vertex `(l,k)`. Positivity of `Z0` forces `k>=1`; positive face weight forces `l>=1`. Since `R>=1`,

```
k<E,
l<W,
k l < E W.                                      (8)
```

The source and coordinates are unchanged.

The new state also has `B0_new>0`. Indeed the old strict gap is

```
Delta
 = L(bl-ak)-((p+1)b-a)
 = b(Ll-p-1)-a(Lk-1) >0.                       (9)
```

Since `Lk-1>0`, equation (9) implies `Ll-p-1>0`.

Thus the next contact slope is well-defined and lies below the edge just crossed, because the old edge still has strict gap in the new state.

## 5. Strict decrease for the nonzero-root successor

If instead a nonzero root `gamma` of the angular polynomial has multiplicity `r` with

```
T r-D>0,
```

use the exact recentered pullback

```
delta=tau^(-a),
t=tau^b(gamma+delta_new).                       (10)
```

The new state is

```
(W',E',p')=(D,r,T-1),
Z'=Tr-D>0.                                       (11)
```

The leading source coefficient is a nonzero scalar multiple of `c(0) gamma^p`, so the source remains nonzero. Since `T>=1`, `p'>=0`.

Every nonzero root multiplicity of `v^l psi(v^a)` is at most `R`. Hence

```
r<=R<=E/b,
D=bW-aE<bW.
```

Therefore

```
E'W'=rD
 <= (E/b)(bW-aE)
 < EW.                                           (12)
```

The new `B0` is exactly the old strict gap:

```
L W'-p'-1 = L D-T = Delta>0.                   (13)
```

Thus the induction hypotheses are retained.

## 6. Termination

After the one-time root switch, every noncontact event strictly decreases the positive integer `EW` by (8) or (12). No cycle is possible and an infinite chain is impossible. Section 3 supplies a next event at every nonterminal state. Therefore after finitely many exact marked transitions the process reaches a contact (6).

A crude bound is fewer than the post-switch value of `EW` strict transitions.

This proves a well-founded transition theorem; no finite label table or Groebner computation is involved.

## 7. Equality boundaries and all omitted strata

### `Z=0`

No equation is divided by `Z`. The positive-root theorem changes the selected root of the same `M` to a nonzero root with `Z>0`; then the process above applies.

### `Z<0`

No local negative exponent is called a forbidden pole. The same root switch applies, preserving the original ring and all marks.

### `theta=1`

Here `a=b=1`, `D=W-E>0`, and positive defect forces `p>=1`, `T=p`. The tied weighted faces are retained in full. If equality (5) holds they are a source contact; otherwise the complete strict-face ODE and next-choice theorem apply.

### `theta<1`

`D>0` and `Z>0` imply `T>0`; all arguments above are unchanged. No reciprocal-slope or endpoint-reversal statement is used.

### zero leading/lower coefficients

Breaks are defined from the actual nonzero finite support. A zero row simply does not create a face; it is never inverted or filled generically. The complete source equation retains every zero stratum.

### nonprimitive effective roots

The next-choice theorem is written directly for the repeated common face `Q`; it does not divide by `Q=B^g`, take a cyclic trace, or quotient a deck group. Actual root multiplicities are carried into (11). Hence no source character can be annihilated by a quotient and no fibre multiplicity is lost.

## 8. Exact marking and endpoint preservation

At every stage keep the composite substitution `Phi` and define the current pair by

```
F_current=F_H6 o Phi,
G_current=G_H6 o Phi.
```

A slide changes only the selected exposed vertex. A root lift (10) is injective on the rational function field and each old monomial has a finite exact expansion around `gamma!=0`. The original polynomial-image equations are transported by substitution, not replaced by local Laurent regularity.

The source is transformed by the exact Jacobian determinant and remains nonzero. The original U1 `E_-` remains an attached system of equations transported through `Phi`; it is never reassigned to an auxiliary source solution.

## 9. Composition with the positive-contact lane

The terminal object is exactly a complete marked source contact with

```
D>0, T>0,
(m+n)D=T,
J(H,K)=C t^p, C!=0,                              (14)
```

plus the unchanged original marks and endpoint data. This is the same terminal interface consumed by the R7 contact classification and by the parallel R9-02 positive-contact lane. The boundary proof contributes no extra hypothesis such as `b>a`, primitive effective root, squarefree face, or chosen endpoint type.

Therefore the boundary sectors are not left as renamed hypotheses: each is routed by an explicit finite exact transition to the already-defined positive-contact interface.

## Persistence decision

**FOLLOW THROUGH to adversarial audit.** The proof now covers the requested sectors. Before final delivery, attack every load-bearing step against the repository controls: source-degree bound for `B0`, slope-one resonance, nonprimitive repeated roots, root-switch preservation of inverse marking, and terminal-interface equality. Any failure will be committed and repaired rather than hidden.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
