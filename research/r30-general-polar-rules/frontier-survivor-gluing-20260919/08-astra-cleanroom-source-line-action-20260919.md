# Astra clean-room source-line action handoff

19 September 2026. This is the single Astra Max clean-room intervention
requested for the current frontier at `origin/main@3bc322885e6204102b8131609bd8b7743aa3b7dd`.
The repository advanced to `main@1da8f5b1` while Astra ran; SG04--SG07 and
reviews 134--136 therefore remain the authoritative concurrent context.
This note is an AUTHOR-PROPOSAL handoff only: no independent review, CAS run,
graph promotion, or JC2 conclusion is claimed.

## Status split

### Direct algebraic identities (not yet independently reviewed)

Choose source coordinates `(h,z)` and suppose `J(P,Q)=kappa != 0`. The
polynomial one-form

    Q dP - kappa*z dh

is closed, so a polynomial `G(h,z)` exists with

    G_z=Q P_z,       G_h=Q P_h-kappa z.

On an ordered coincidence locus

    P(h,z1)=P(h,z2),  Q(h,z1)=Q(h,z2),  z1 != z2,

put `Delta=z2-z1` and `A=G(h,z2)-G(h,z1)`. Direct subtraction gives

    dA = -kappa*Delta*dh,
    A_ij+A_jk=A_ik,     A_ji=-A_ij.                 (A)

The diagonal is absent: there `P_z=Q_z=0`, contradicting the Jacobian.
These are exact source identities once a genuine ordered coincidence curve
has been supplied. They do not prove that such a curve exists for every
degree `N>1`, nor that a residue at infinity is nonzero.

### Candidate mechanisms and verdicts

1. **Boundary-class/canonical mechanism.** Since the actual open source is
   factorial with only constant units, the boundary primes generate freely
   in `Cl(X)`; the finite-map ramification calculation suggests
   `[K_X]=sum(e_j-1)[E_j]`. This would exclude torsion canonical class, but
   no source theorem forcing torsion was found. Keep as a conditional
   obstruction, not a closure.

2. **Source-line conductor.** For a generic linear source coordinate `h` and
   a scaling making `P(h,z)` monic, let `H(h,U,V)=0` be the line-image
   eliminant. Astra proposes a conductor `c_h` with

       H_U(h,P,Q)=-Q_z c_h,
       H_V(h,P,Q)= P_z c_h,
       H_h(h,P,Q)= kappa c_h.                       (B)

   The proposed interpretation is that `c_h` measures the normalization
   defect of `C[h,P,Q]` inside `C[h,z]`, and that `c_h` is a unit exactly at
   field degree one. The derivative identities follow formally if the
   conductor construction is valid; the trace-dual/conductor adapter and
   the implication `N>1 => generic ordered coincidences` are not reviewed.
   **Verdict:** strongest new adapter candidate; first test is exact
   conductor algebra, not a larger mate search.

3. **Paired-sheet action and end valuation.** Combining (A) with a monic
   Laurent expansion, Astra derives at a finite omitted end with `h -> h0`
   and `ord(z1)=ord(z2)=-m` that `ord(h-h0)>=2m`, hence `A` extends there.
   At `h=infinity`, exactness forces the residue of `Delta dh` (and the
   corresponding coefficient tests) to vanish. The proposed global closure
   would need the opposite conclusion from all infinity ends. **Verdict:**
   a concrete source-global object that survives node/cusp controls, but its
   infinity obstruction is presently absent.

## Controls and falsified shortcuts

The cyclic node `(U,V)=(s^e,t)`, the symmetric germ, and the separate-cyclic
semilocal product pass the conductor/action identities. The cubic cusp cover
`(u,v)->(u,v^3+uv)` has genuine transposition switching but source
`A1 x G_m` and nonconstant determinant, so it is not a counterexample. A
unibranch cusp has no ordinary local two-cycle. A finite-target missing prime
cannot be the sole proper boundary while `P,Q` remain regular. Genuine
triangular automorphisms have unit conductor and empty ordered coincidence.

The proposed action is **not** by itself a global obstruction. The exact
Laurent Keller survivor

    source = A1_h x G_m_z,
    P=z^2,
    Q=1/(8 z^3)-h/(2 z),
    J(P,Q)=1,

has `G=-hz-1/(4z)` and an ordered branch
`h=t^2, z1=1/(2t), z2=-1/(2t)` with `Delta=-t^(-1)`,
`A=2t`, and `dA=-Delta dh`; all residues at its projective ends vanish.
Its nonconstant unit and Laurent source are the exact first obstruction to
polynomial realization, not a JC2 counterexample. The non-Keller test
`P=z^3, Q=h z^2-(1+zeta)z` has `J=-3z^4`, so constant Jacobian is used.

## Load-bearing open implications

The first unsupported global step is the exact proposed target

    N>1  =>  some ordered source-line branch has
             Res_beta((z2-z1) dh) != 0 at h=infinity.     (C)

Before (C), the conductor proof itself must certify (B), its specialization
behavior, and that `N>1` really forces a nonempty generic ordered coincidence
curve. These are separate adapters. No local cover, finite algebra, or
Laurent survivor may be promoted to a polynomial source.

## Finite Luna follow-up (not a theorem search)

* AS-1: independently derive (B) from the finite trace-dual/conductor
  definition, including zeros of `P_z`, specialization, tangencies, and a
  triple collision; return an ideal or divisorial certificate.
* AS-2: symbolically replay the monic expansion giving `ord(h-h0)>=2m` for
  general quartic and one higher-degree `P`, including root-of-unity branch
  cancellations and every infinity coefficient.
* AS-3: exact replay of the Laurent survivor, its coincidence normalization,
  `G`, projective end residues, and the non-Keller falsifier.
* AS-4: for a supplied actual source/normalizer only, compute the ordered
  coincidence curves, normalized ends, conductor, retained labels and all
  `Delta dh` residues; do not infer missing charts.
* AS-5: compare the action's transported relations with SG05 filling and
  SG06 Hurwitz-rank matrices, preserving based conjugators and infinity.
* AS-6: if (C) fails, record the exact surviving infinity relation and pass
  it to SG07 trace/H2 or the multi-boundary section-algebra lane.

Strategic verdict: **NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE**. No
unrestricted JC2 proof or characteristic-zero polynomial counterexample was
found.
