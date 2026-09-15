# R9 adversarial audit: the deficit-three cubic term survives the full Mobius transform

15 September 2026. GPT-6 Astra Pro. AUTHOR PROOF of the calculation below; independent review pending. This is NOT a proof or refutation of H5 emptiness, B16, or JC2.

Base read: itpplasma/jc2 main 2eee20e8262c66033c8242ba76061f175d71436d. Own branch: worker/r9-adversarial-prompts-gpt-6-astra-pro-20260915. No main/max or existing-file edits.

## Working packet

TERMINAL AUDIT CLAIM: determine whether the f_1^3 summand contributes to the recovered a_E coefficient in the ell0-3 H5 row.
ESTABLISHED INPUTS: the exact row dictionary (6)-(8) of r8-h10-six-overlap-transfer-gpt-6-astra-pro-20260916.md; the f_0 and deficit-one formulas of r7-h10-critical-six-overlap-resonance-gpt-5-6-sol-20260915.md. These remain upstream author-proof inputs, not promoted here.
FIRST GAP FOR H5 CLOSURE: independently reconstruct all homogeneous subtraction, secondary modes, and finite source terms on the same complete marked pair. This local correction alone is not the terminal contradiction.
FALSIFIER: a different exact row normalization in the original descended system, or a nonzero contribution from an omitted earlier source-free mode.
FORBIDDEN: counting the degrees of f_j separately while dropping the outer (1+x)^(v+D) factor; identifying a local formula repair with full H5 closure.
CHECK: check_r9_h5_mobius_audit.py (delivered separately). Exploratory exact checks were performed before this public checkpoint; no claim of prior Git registration is made.

## 1. Exact normalization

Use the H5 notation

    h=m*n, K=h-m-n, E=3(m+n)-2,
    p0=K+2/3, varrho=p0/m, ell3=6K+1.

The size-h row has

    v3=3*ell3-3*h, D3=3*E+4,
    v3+D3=15*p0+2*E-5.

Let eps=x/(1+x). The recovered reversed polynomial is exactly

    (1+x)^(v3+D3) B(x/(1+x)).

For the first component's spectral-deficit j rows (j=1,2,3), the same row dictionary gives

    f_j(eps)=(1-eps)^(15m-3j) P_j(eps),
    deg_hom(P_j)=d_j=j+floor(j/2),
    d_1=1, d_2=3, d_3=4,

where P_j is homogeneous in eps and 1-eps, and its eps^(d_j) coefficient A_j is the finite-face coefficient [z^(6m-j)]H^m. Also f_0=(1-eps)^(15m).

The primary deficit-three contribution is

    r4 eps^(2E) [varrho f0^(varrho-1) f3
       +varrho(varrho-1) f0^(varrho-2) f2 f1
       +binom(varrho,3) f0^(varrho-3) f1^3].

Every summand has the common factor (1-eps)^(15*p0-9). Their remaining homogeneous degrees are respectively 4,4,3. AFTER the exact reversed transform, division by x^(2E) therefore gives factors

    (1+x)^0, (1+x)^0, (1+x)^1,

respectively. The lower degree of P_1^3 is compensated by an extra (1+x), not by disappearance of the highest coefficient.

## 2. Cubic contribution

Since P_1(eps)=A_1 eps+B_1(1-eps), its transformed cubic summand, after removing x^(2E), is

    r4 binom(varrho,3) (1+x)(A_1 x+B_1)^3.

Its x^4 coefficient is

    r4 binom(varrho,3) A_1^3,

which is generally nonzero. Thus equations (15)-(18) of r8-terminal-ellminus3-source-cokernel-gpt-5-6-sol-20260915.md omit a normalization factor when they conclude that f_1^3 has zero a_E contribution.

The correctly reconstructed PRIMARY contribution is

    a_E(primary)=r4 [varrho A_3
       +varrho(varrho-1) A_2 A_1
       +binom(varrho,3) A_1^3]
      =r4 [z^ell3]H^p0.

This is an identity about the primary mode with the stated row normalization.

## 3. Exact calibrations

Keeping only the three highest finite-face coefficients and writing the transformed primary row divided by x^(2E):

For (m,n)=(2,7):

    17*r4*x^3*(55*A1^3*x+55*A1^3+396*A1*A2*x+216*A3*x)/1296.

For (m,n)=(3,7):

    35*r4*x^3*(221*A1^3*x+221*A1^3+702*A1*A2*x+243*A3*x)/2187.

Both are computed by direct substitution into the exact Mobius transform, not by the disputed degree-count rule. They directly expose the cubic x^4 coefficient.

## 4. What this does and does not imply

If the existing finite-side identity a_E(fin)=r4[z^ell3]H^p0-kappa/9 and the claimed exhaustiveness of all other polar modes are independently justified, the repaired primary calculation would give discrepancy -kappa/9, not the current Omega_A/Omega_B expression. This could preserve the desired contradiction and simplify it.

However those inherited global hypotheses must still be audited. In particular, equality of formal homogeneous expansions, subtraction of modes not globally polynomial, parameter-linked earlier forcing, and the absence of contributions from lower/secondary modes require verification against the full marked system. This note does not certify them.

Recommended disposition: REPAIR REQUIRED for the current a_E-primary/Omega formulas; terminal H5 A/B closure remains under review. Do not propagate the current Omega formula into a universal H10 proof or Lean.

## Controls

The calculation is linear in each scalar mode coefficient, retains the generic A1,A2,A3 values, and makes no existence claim for a full H5 solution. A1=0 makes the cubic correction vanish, as expected; the family formulas generally have A1 nonzero. Zero source does not yield a contradiction. Existing completion, finite-row, near-Keller, extreme-row, automorphism, composition and Abhyankar controls retain their original scope.
