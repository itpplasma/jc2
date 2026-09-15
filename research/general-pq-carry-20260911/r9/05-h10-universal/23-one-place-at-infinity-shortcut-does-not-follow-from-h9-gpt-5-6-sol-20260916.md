# R9-05: H9 collapse is not a one-place-at-infinity criterion

16 September 2026. GPT-5.6 Sol. **LITERATURE-AUDITED ROUTE FALSIFIER.** No H10 conclusion is drawn.

Branch: `worker/r9-05-h10-universal-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

## 1. Classical theorems checked

Two familiar plane-Jacobian shortcuts require substantially more than the H9 collapse statement.

1. **Razar's theorem.** A Keller map `(P,Q)` is invertible when `P` is a rational polynomial and all fibres of `P` are irreducible. This is the formulation quoted in later literature on rational Jacobian polynomials and in the expositions comparing Razar, Heitmann, and Le--Weber.

2. **Abhyankar--Moh/Suzuki one-place route.** If a nonsingular rational affine curve is embedded in `A^2` with one place at infinity, it is a coordinate line after a polynomial automorphism. In Jacobian applications, a genuine one-place-at-infinity hypothesis on a component/fibre can therefore imply injectivity/invertibility under the additional fibre hypotheses used by the theorem.

Neither result says that a single Newton/spectral degree collapse of one coefficient polynomial makes a Keller component a coordinate.

## 2. H9's actual collapse output

In the alpha=1 H3 consumer, after the H9/r-collapse hypothesis and the single-root residue step, the shifted pair has

    F in C[r,w], deg_r F=m,
    top_hom(F)=const*(r*w^b)^m,                           (1)

with `b>=3`, and similarly for G. More generally H9 controls the adapted top/root degree needed by the Laurent moment endgame; it does not assert that a general affine fibre of P is rational or irreducible.

The projective top form in (1) already vanishes on TWO distinct points of the line at infinity:

    r=0  and  w=0.                                        (2)

In homogeneous `[R:W:Z]` coordinates these are `[0:1:0]` and `[1:0:0]`. Lower total-degree terms cannot remove either zero of the leading homogeneous form from the projective intersection with `Z=0`; they only affect the local branches above those directions.

Thus the standard collapsed chart does not even satisfy the naive prerequisite 'the closure meets the line at infinity in one point'. A fortiori H9 has not proved that a generic P-fibre is a rational one-place curve or that every fibre is irreducible.

## 3. Why translations/adapted charts do not repair the premise automatically

The H9 transformations are tracked local/radial/source charts used to expose a coefficient/root filtration. A chart in which one selected place is represented by one formal/root variable does not imply that every other place at infinity of the ORIGINAL fibre has disappeared.

In particular:

- a local root cover may represent one branch while other projective directions remain;
- equality `deg_z F=deg_z H^m` is a coefficient-degree statement, not a genus or connectedness statement;
- the translated U1 endpoint supplies a second Laurent endpoint explicitly, which is the opposite of a one-place conclusion unless a separate global theorem identifies them.

No such identification is part of the H9 contract.

## 4. Consequence

The following shortcut is forbidden:

    H9 collapse -> one place at infinity -> Abhyankar--Moh -> automorphism.

Its first implication is false/unsupported, already visibly so in the d=4 collapsed top form `(r w^3)^m`.

Likewise Razar cannot be invoked: H9 supplies neither rationality of the generic P-fibre nor irreducibility of all fibres.

This route therefore does not replace the H10 residual moment/equality-order theorem.

## 5. Persistence decision

**PIVOT BACK TO THE TWO-ENDED MARKED EQUALITY SYSTEM.** The classical geometric theorem requires global fibre information stronger than H9. Continue with the complete U1 opposite endpoint and the near-Davenport--Zannier finite-place equality data of note 22 on the SAME pair. A valid shortcut would have to derive the missing global fibre property from those two endpoints, not assume it.