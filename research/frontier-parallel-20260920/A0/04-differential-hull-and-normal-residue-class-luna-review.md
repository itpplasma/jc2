# Independent Luna review: A0-04 differential hull and normal residue class

20 September 2026. **PASS WITH SCOPE.** This is an independent proof audit of
the written A0-04 construction. It is not an A0/JC2 promotion and no
checker, gate, or CAS receipt is claimed.

Frozen base: `c5ae7ee234081691982b232fa9fae36a1237cb63`.

Packet SHA256:

    research/frontier-parallel-20260920/A0/04-differential-hull-and-normal-residue-class.md
      4852fe9d8042b62219948930b08ae0dcf8a5f7f9a7539c484d2263e72cae12e2

Dependency hashes read:

    A0/01-source-normalization-lattice-adapter.md
      a7743bf05d1d4235d3903cf440ff5693d44f3e6017fa0348c41e413c9b38340d
    A0/02-trace-growth-and-shifted-keller-duality.md
      fdc1ea2ef90e2ba2fe525095e78802a8250613aa311e37cb97da621227c00fbf
    A0/03-full-normalization-quotient-and-monomial-poles.md
      aa98e3a725b9eb0d2dc6cf102de273aabdcb1d340e2b8a509bb3aacf94bfd090
    R30 M1 author note 151
      87a482a5e61d2bed4ae09610240ddb0e79578c1813234b5c43e788c832a6e23e
    R30 M1 review 153
      ae032612dfa170bcef9e9ffd15aa20ca47663788da28f4d98cc0e540af109280

## Audit

The packet is correct at its stated conditional scope. It uses the actual
finite normalization and original polynomial source, and keeps the old
normalization quotient distinct from the new differential hull.

1. `H=D_A Cbar` is a genuine left target-Weyl submodule of the original
   polynomial ring: the Keller lifts preserve `B`, commute, and restrict to
   target partial derivatives. Finite generation of `Cbar` over `A` gives
   finite `D_A` generation of `H`; no finite generation of `B` or `M=B/H` is
   silently used.

2. Trace protection is exact. Trace of every normalized element lies in `A`,
   while `a/mu` realizes every `a in A`; hence `Tr(H)=A` and the induced map
   `M -> Tr(B)/A` is surjective and derivative-compatible. The A-torsion claim
   follows from `Cbar tensor_A K=L`, independently of an A-finiteness claim
   for `B`.

3. After completion at a target height-one prime, A0-03's actual source
   identity `B tensor_A R=Cbar tensor_A R[1/a]` gives an integral DVR on a
   retained factor and its fraction field on a missing factor. This includes
   unramified missing branches (`e=1`) and preserves every residue degree
   `f_i`; it does not replace “missing” by “ramified”.

4. On a split tame factor `O=k'[[h]]`, `F=k'((h))`, `h=t^e`, the differential
   span is exactly

       O + direct_sum_(1<=r<e) F*t^r.

   The repeated derivative formula has nonzero falling-factorial coefficient
   for every `1<=r<e`. Therefore the quotient is `F/O` for a missing factor,
   and zero for a retained `e=1` factor. The number of normal sectors is
   `sum_missing f_i`, while `e_i*f_i` remains the finite-algebra rank in the
   trace map. This is the required unramified and residue-degree check.

5. In `F/O`, the normal derivative has zero-residue image and cokernel
   detected by the `h^(-1)` coefficient. If `Tr(b)` has pole order `k0`, the
   original polynomial `h^(k0-1)b` has a simple-pole trace with nonzero
   residue. If its class were a normal derivative in `M`, its trace would be a
   normal derivative in `F/O`, contradicting the residue calculation. Thus the
   M1 witness gives a genuine nonzero normal class, not merely nonzero old
   torsion. The reviewed M1 input is used only to supply such a witness when
   `mu>=2`.

The completion argument uses tensoring with the completed DVR, not an
illegitimate Nakayama argument on the non-finitely-generated torsion module.
The tame coordinate change and the coefficient-field descent preserve the
actual branch/residue labels. The automorphism, non-Keller, and localized
controls are correctly kept outside the Keller conclusion.

## First unsupported bridge

The first open implication is the source-global annihilation step:

    actual polynomial Keller source with a missing prime
      -> the nonzero normal residue class of (1.8) is killed,
         or missing primes are impossible.

Absolute polynomial two-form exactness does not prove surjectivity of the
normal derivative `xi` after target localization; A0-02's identity-map
localized example correctly exposes that boundary. Differential finite
generation, bounded conductor defect, and the surviving `F/O` residue sector
do not supply the missing annihilation. No repair is required in A0-04, but
its result must remain `PASS WITH SCOPE` and must not be promoted to A0 closure,
Keller trace regularity, or JC2.

No PLAN, proof-graph, or route-ledger file was edited.
