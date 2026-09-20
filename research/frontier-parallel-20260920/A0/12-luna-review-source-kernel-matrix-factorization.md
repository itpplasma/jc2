# Independent Luna review: A0-11 source-kernel matrix factorization

20 September 2026. **PASS WITH SCOPE / SCOPED REPAIR.** This review
reconstructs the finite source-kernel statements in A0-11 from the literal
normalization/open-source setup and runs an independently written exact control
checker. It does not prove the source-global annihilation step and does not
close A0, C0, E, or JC2.

## Frozen inputs

```text
HEAD = a38262314358e9a7dd9e32695f97d0da47d2f5da
```

| input | SHA-256 |
|---|---|
| `A0/11-source-kernel-matrix-factorization-and-trace-transfer.md` | `7c6b50a2bb3ad77126a7e258d2117ec6014309be5434b7fb5f4c8a9a44ac5392` |
| `A0/10-finite-divisorial-frames-and-all-missing-classes.md` | checked from the frozen main tree |
| `A0/05-open-source-codifferent-and-global-residue-extension.md` | checked from the frozen main tree |
| `A0/04-differential-hull-and-normal-residue-class.md` | checked from the frozen main tree |
| `A0/check_source_kernel_matrix_factorization.py` | `2283e1c0d5017873527550268fbd54e5327c2cf024cf59c8b90e65254dee4a35` |

The author note is an Astra packet and explicitly retains the A0-04/05/10
source and hull hypotheses. This review does not silently strengthen those
inputs.

## Exact replay

The independent checker was written from the displayed equations, rather than
copied from the packet:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/frontier-parallel-20260920/A0/check_source_kernel_matrix_factorization.py
```

Environment: Python 3.14.6, SymPy 1.14.0. Output:

```text
PASS: A0-11 tame, F_m, Gram, and matrix-factorization controls
```

It checks the tame `t^{-n}` frame sums for `e=1,2,3,5` and signed `n`, the
`F_m=(x,xy^m+y)` Newton-sum valuations for `2<=m<=8`, the two branches of
`v a^m-a^(m-1)-u` at `u=0`, the local Jacobian units, the complete `m=2`
Gram determinant formula through degree six, and the displayed `2x2` source
kernel factorization. The trace-lattice basis after the conductor is taken as
`y^(d-m+1),...,y^d`, because `F_d=y^d S` and `S` has basis
`1,a,...,a^(m-1)`; this is the correct orientation of the packet's formula.

## Mathematical audit

### 1. Kernel and lattice identities

Under the reviewed actual open immersion `Cbar subset B`,

```text
J_a=Cbar intersect aB,
L_a=B intersect a^(-1)Cbar,
N_a=(B/Cbar)[a]
```

are literal source modules. At a retained height-one factor the source DVR
imposes valuation `>=0`; at a missing factor it is the fraction field and the
`a^(-1)Cbar` condition imposes valuation `>=-v_E(a)`. Therefore

```text
L_a=I_(D_a),       J_a=a I_(D_a),
N_a ~= L_a/Cbar ~= J_a/a Cbar
```

with `D_a=sum_missing v_E(a)E`. This keeps unramified missing factors and
isolated intersections separate. No finiteness of `B/aB` is used.

### 2. Finite freeness: scoped repair to the written proof

The conclusion that `I_D` is finite free over the regular surface
`A=C[P,Q]` is correct under the stated finite-normalization hypotheses, but
the sentence in A0-11 saying that the height-one intersection *itself*
proves A-reflexivity is too quick: a finite module can differ from its
double dual in codimension two.

The required repair is standard and source-faithful. `Cbar` is a normal
surface, hence Cohen--Macaulay. A divisorial/reflexive `Cbar`-module `I_D` is
also Cohen--Macaulay. At every maximal target point, a system of parameters
of the regular surface `A` is an `I_D`-regular sequence because its extension
is primary on the finite normalization. Thus `I_D` is maximal
Cohen--Macaulay as an `A`-module. Auslander--Buchsbaum over the regular
two-dimensional local rings makes it locally free; Quillen--Suslin then makes
it free globally. The trace dual is `Hom_A(I_D,A)`, hence free of the same
rank. This repairs the proof without changing SK1 or adding a hidden
codimension-two hypothesis.

At source height-one divisors the support of `D` is absent and the source
factor is retained and etale. Both `I_D` and its trace dual are consequently
integral there, so normality gives

```text
I_D subset B,       I_D^vee subset B.
```

For `g in I_D`, `h in I_D^vee`, and `c in Cbar`, one has `gc in I_D`, hence
`Tr(hgc) in A`; therefore `I_D I_D^vee subset Cbar^vee`, as claimed.

### 3. Matrix factorization and determinant factors

With row bases `q=g M_a` and `a g=q N_a`, composition gives

```text
M_a N_a=a I,       N_a M_a=a I,
det(M_a)det(N_a)=a^mu.
```

The reverse product follows first over `K` and then over `A`. At a target
height-one `h`, completed retained factors contribute `k_h e_q f_q` to
`Cbar/J_a`, while missing factors contribute zero. Hence

```text
ord_h det(M_a)=(mu-m_h)k_h,
ord_h det(N_a)=m_h k_h.
```

The square presentations give the stated Fitting ideals. The exact replay's
`m=2` diagonal matrices verify the orientation and both products directly.

### 4. Trace-frame class and all powers

For a finite lattice and its trace-dual frame, the Gram determinant identity

```text
Tr(alpha_I)=1/2 d log(det Tr(g_i g_j))
```

is valid over `K`. A local `t^{-n}` basis gives the coefficient
`((e-1)/2-n)dt/t`, or `((e-1)/2-n)/e` times `dh/h`. Therefore the difference
of frames has scalar trace

```text
Tr(alpha_D-alpha_0)=-sum_h (sum_(j:h_j=h) f_j n_j) dh/h.
```

For `D_a` the reversed difference `alpha_0-alpha_(D_a)` has trace
`d log(det N_a)`. The sign is consistent with the determinant orders above.
The reflexive-power assertion in SK6 is also correct: ordinary products are
followed by the `Cbar` double dual, and equality is checked at every DVR;
ordinary powers are not silently treated as reflexive. Class additivity in
SK7 is therefore only the claimed additivity modulo `Hsat_0`.

Membership of the curvature coefficients in `Hsat_0` uses the previously
reviewed height-one-saturated hull adapter. It is not a new assertion that
the unsaturated differential hull is finite over `A`.

### 5. Branchwise injectivity and scalar trace transfer

On a split factor over a missing component `E_j`, the ordinary normal
coefficient of `alpha_D-alpha_0` is `-n_j/e_j` in the `dh/h` coordinate.
An ordinary normal derivative has zero `h^(-1)dh` residue, while a hull-valued
form has zero ordinary `r=0` residue. Thus an exact linear combination in
`H^1_dR(B/Hsat)` forces each `lambda_j=0`; the same argument after subtracting
an `Hsat_0` primitive proves injectivity in `H^2_dR(Hsat_0)`. This correctly
retains branches with `e_j=1` and does not use scalar traces to separate
components.

For the scalar trace kernel `K0=ker(Tr:B->K)`, the trace of a combination is
`-sum_h w_h dh/h`, with `w_h=sum_(j:h_j=h) f_j lambda_j`. A combination is
exact after transfer to `K0` exactly when every `w_h` vanishes: one direction
uses the displayed polynomial primitive, and the other takes residues after
subtracting it from a polynomially exact form. This is the precise
`s-r`-dimensional loss and does not confuse `Hsat_0` with `K0`.

## Verdict and boundary

```text
VERDICT: PASS WITH SCOPE / SCOPED REPAIR
REVIEWED: SK1--SK7, TK, determinant signs, e/f multiplicities, reflexive
  powers, branchwise residue separation, and the stated exact controls.
REPAIR: replace the direct A-reflexivity sentence by the two-dimensional
  Cohen--Macaulay/Auslander--Buchsbaum argument recorded above.
FIRST OPEN BRIDGE: a source-global restricted primitive/annihilation theorem
  for c_a or c_full, or another contradiction from the source-kernel class.
NON-CLAIMS: no trace regularity, no annihilation of the nonzero hull class,
  no finite generation of B/Cbar or Hsat, no A0/C0/E closure, no JC2.
```

The packet is therefore promotion-ready only at the finite source-kernel and
all-component producer scope, with the repair recorded here. Its first
unsupported implication remains exactly the one stated by the author: an
original-plane Keller theorem must annihilate or contradict the constructed
class. The finite determinant and trace transfer do not supply that theorem.
