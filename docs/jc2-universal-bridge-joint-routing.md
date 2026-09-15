# JC2 universal bridge — joint H9/H10 routing addendum

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF pending independent review.**

This is the human-readable companion to `docs/jc2-universal-bridge.yaml`
schema version 2. The independently reviewed first bridge already attaches an
arbitrary B-minimal standard-pair corner to one exact two-ended global Laurent
pair. The remaining applicability concern was whether every finite root enters
a reviewed H9/H10 consumer without assuming the old universal
`AS(c;E_-)` statement or the specialized H5 polygon.

The answer proved in the continuation note is yes.

## 1. Exact root partition

In the repaired spectral chart write

    J(F,G)=-h*kappa*t^(a-1),  a=rho-h>0,
    [t^(mW)]F=A(u)^m, [t^(nW)]G=A(u)^n,

with

    A(u)=u^r0 product_i(u^h-lambda_i)^e_i,
    W=rho*r0-h*s0.

The reviewed H6 auxiliary face supplies

    C(u)=u*f(u^h),
    W C' - a(A'/A) C = -h.                               (1)

For a finite root beta of A of multiplicity E, (1) forces C to have a
simple zero there and gives

    (W-aE) C_1=-h.                                       (2)

Therefore

    aE != W.                                              (3)

This removes the only equality sector. Define `Z=aE-W`.

- If `Z>0`, the root is exactly in the reviewed R7-H9 positive-defect
  category. The reviewed termination theorem needs no slope>1 assumption:
  the SAME complete pair reaches a classified source contact after finitely
  many exact adapters, with every original mark retained.
- If `Z<0`, then `a(E/W)<1`. This is exactly the inequality under which
  H10 retains its regular `lambda<=0` branch. No adapted H9 collapse is
  required at that root.

Thus every finite root is covered by the union of the reviewed H9 and H10
consumers. The old conditional `AS(c;E_-)` statement is not a load-bearing
bridge input in this joint architecture.

At the toric zero this is even explicit:

    W-a*r0=h(r0-s0)>0,

so `Z_0<0`; the zero root is always routed to the regular side, never falsely
to positive-defect H9.

## 2. Same-global-pair theorem through every H9 adapter

A single H9 adapter has the exact form

    delta=beta+v*tau^(-a0),   t=tau^b0,                  (4)

with positive integers `a0,b0`. Factor it as translation
`delta=beta+w` followed by the monomial ramification
`w=v tau^(-a0), t=tau^b0`.

The translation is an automorphism. The monomial step acts on exponents by

    (k,j) -> (k,b0*j-a0*k),                               (5)

which is injective. A terminal monomial `v^k tau^ell` belongs to the image
iff

    ell+a0*k = 0 mod b0,                                  (6)

and its unique preimage is

    w^k t^((ell+a0*k)/b0).                                (7)

Hence source membership after any adapter is not an invariant-field guess:
it is an exact finite system with an explicit inverse. Iterating (4)-(7)
proves that a terminal H9 contact, the original two endpoint descriptions,
and the raw H10 moments are constraints on one and the same original
coefficient array.

The coordinate Jacobian is

    b0*tau^(b0-a0-1),                                     (8)

so a constant nonzero monomial source stays constant and nonzero. If its
old exponent is p, then

    p_new+1=b0(p+1)-a0.                                   (9)

For a chain `(a_i,b_i)` this gives

    p_s+1=(product b_i)(p_0+1)
          -sum_i a_i product_(j>i)b_j,                    (10)
    K_s=(product b_i)K_0 != 0.                            (11)

No negative row, resonant constant, face coefficient, or endpoint equation
is lost.

## 3. What the bridge now proves

The complete applicability chain is

    hypothetical JC2 counterexample
      -> reviewed B-minimal standard pair
      -> actual H6 starting corner
      -> reviewed translated two-ended pair F,G
      -> every finite top root:
           Z>0 : reviewed finite H9 continuation to a classified contact,
           Z<0 : H10 regular branch,
           Z=0 : impossible by (2)
      -> one global compatibility system on the same original F,G.

Accordingly, the machine-readable contract has no `OPEN` or `CONDITIONAL`
load-bearing input hypothesis. The specialized H5 polygon, the legacy
all-root `AS(c;E_-)` assertion, and a universal simple-root H9 germ are not
silently assumed; they are unnecessary for this joint interface.

## 4. Exact boundary

This is **not** a proof that the terminal globally marked systems are empty.
The reviewed R7-H9 contact catalogue contains genuine local sourced contacts,
and H10's regular branch is a retained alternative, not an exclusion.
Proving all resulting compatibility systems empty is the downstream
mathematical endgame and would constitute substantially more than an
applicability bridge.

The new claims are checked by
`research/general-pq-carry-20260911/check_r7_jc2_bridge_joint_routing.py`;
a scratch replay passed 39,325 exact algebraic checks. The reviewed H9/H10
theorems themselves are cited rather than 'proved by testing'.
