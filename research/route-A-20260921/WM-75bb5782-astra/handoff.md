# WM handoff: the weighted-Jacobian calculation stops at CK

21 September 2026. AUTHOR DERIVATION / LOCALIZED CONTROL; review pending.
Base and final checked HEAD: `75bb57826125a4f2f0a4ff333660d36b38668f21`.

## Result and exact scope

The proposed weighted continuation gives a sharper description of the
existing obstruction, but no annihilation or source exclusion.

For the actual SF one-missing/simple-pole source, with arbitrary residue
degree `f`, the first relevant polynomial weight `b=x^m/m` yields

    theta_(m-1)=kappa f c_m dlog(d)+dG,       G in C[U,V].

All lower weights yield polynomial exact forms. The first weight reaches
the codifferent threshold exactly: its traced coefficients have at most
simple poles, and the residue is nonzero. The weighted Keller divergence
identity supplies closedness; it does not remove the logarithmic term.

The closest constant-Jacobian control is an extension of the reviewed CA
Kummer model, explicitly credited in the note:

    P=x^(-a),
    Q=-kappa/a * (x^(a+1)y-sum_(j=2)^a c_j x^(a+1-j)).

It has `J=kappa` on `G_m times A1`, the entire displayed collar with arbitrary
`c_2,...,c_a`, one missing prime of normal index `a` and residue degree one,
and all weighted logarithmic-Jacobian moments zero. Nevertheless the traced
primitive has residue `kappa c_m`, and source translation does not descend.
It is not a polynomial Keller map on `A2`: `P` has a pole at the original
line `x=0`, and there are no retained sheets above `U=0`.

Its source `dlog(x)` provides the trace-zero correction after localization.
Thus its localized kernel class is zero. The actual SF nonzero class is not
being assigned to this different source or refuted by it.

## First remaining implication

Use the polynomial extension of the same `P,Q` across every retained source
divisor to contradict the displayed logarithmic form or to construct a
polynomial trace-zero primitive. The direct weighted-moment/collar
calculation does neither. Trace nondegeneracy recovers `delta(J)=0`, which
was already imposed, and does not identify that function with `c_m`.

This retires only the inference from pointwise-Jacobian plus local collar
and weighted-trace identities to coefficient vanishing. It does not retire
all uses of the Keller equation or prove that the full global implication
is false. No actual source class, target-descent case, or JC2 case is closed.

## Frozen evidence

Read dependency blobs:

    SF/01 collar class       4cabcd388a4a3fdbd9ed38429c130c5f030f32c7
    SF/02 source translation a707dd48227da593f75f647d6f9ab9c2b7675a64
    TA independent review    5e919e717c252d2560a416f8dbf3d64d1421982d
    CA/02 two traces         aaf17185651227e94df1f8b9e243fb4db92508ff

New mathematical files, SHA-256:

    01-weighted-jacobian-collar-boundary.md
      902a80f2235d3c30f1cbef7e34417956dae8efbc364e1b6b05bb3a610b85907f
    check_weighted_collar.py
      9e5a2bca2c94d806365f275d7f0ab698af25d796674edda50731d972006cbb10

The concatenated `git diff --no-index -- /dev/null FILE` patches in that
order have SHA-256

    45bb8c83830622c46d49759a93c9b0a52bc1fe97ef2a3e4f977c7390c2e81b7e

This handoff is outside that mathematical-input digest.

Executed command:

    python3 -B research/route-A-20260921/WM-75bb5782-astra/check_weighted_collar.py

Result: exit 0, `PASS_FINITE_WEIGHTED_COLLAR_CONTROL`, 1,217 checks.
Environment: Python 3.14.6, SymPy 1.14.0. Range: `2<=m<=a<=7`, with
symbolic nonzero `c_m` and unrestricted symbolic higher coefficients.
The independent computational characterization is multiplication-matrix
trace; the written all-index proof uses residues and characters. The checks
include deliberate normalization, ramification-factor, polynomial-extension
and primitive-correction mutations. This is author execution, not independent
mathematical review. The no-index whitespace checks emitted no errors.

Review should separate the actual-source codifferent/first-pole theorem,
the polynomial exact remainder in (5), and the localized control's lost
source hypotheses and changed connecting sequence. No authoritative file
was edited and no file was staged, committed or pushed by this worker.
No repository gate, Lean build, or unrestricted proof is claimed.
