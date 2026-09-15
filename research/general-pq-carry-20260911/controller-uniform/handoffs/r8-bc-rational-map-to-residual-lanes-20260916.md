# R8-4 handoff: exact rational-map ramification budgets

AUTHOR PROOF, unreviewed. Branch:
`worker/r8-bc-many-point-gpt-6-astra-pro-20260916`.
Main incorporated: `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.
Proof commits: `95b8ee60f4bf83d010d5294517a7f46681b49d54`, repaired at
`9dd69b829f61ce7360fb9d21a3a8b320b97efc51` so common roots of D and
A'-1 are counted only once. Checker commit:
`9aa1af20bee0f6835df73dcf6d1d095fafb2b9aa`.
Consumers: Route B, CI/MR, finite-colength/Fitting and global-divisor lanes.

Scope: full corrected normalized GGV over C, m=mu3=0, bc!=0, d>=4,
both leading roots, all root multiplicities and complex locations.
Put D=A/y, W=q^2/y, T=8D-2W-4b. The full equation is equivalently

    3T^2+64bc*y-48b^2=128D(A'-b).

The reduced rational map

    Phi=(T+4b)/(8D)=1-q^2/(4A)

has degree 2d-1. If r is the first active top drop of q, s_q is the
number of distinct nonzero q-roots and s_D the number of distinct D-roots,
then infinity has exact ramification index r and Riemann-Hurwitz gives

    r <= s_q+s_D.

This is an all-degree necessary condition that sees simple roots and uses
both a complete special fibre and the high-row response. It is not a
multiplicity budget.

After b=c=1 set y=(3/4)(1-z^2), Psi=T(y)/(4z). Then

    Psi^2-1=(8/3)D(y)(A'(y)-1)/z^2.

Let s_F be the number of DISTINCT roots of the product D(A'-1). If
T(3/4)!=0, s_F>=2d-1. If T(3/4)=0, y=3/4 is an exact simple root of
D(A'-1) and s_F>=2d. Thus also s_D+s_E obeys the same lower bound, but
the proof does NOT add s_D and s_E at common roots. This repair is
load-bearing bookkeeping and is already committed.

Checker `check_r8_bc_rational_map.py`: full replay 90 PASS, 0 FAIL,
0.393 s in the author environment; 55-second cap in the committed file.
It derives the nested square and DWT identities from the original square,
checks the exact first-drop response symbolically, the Pell substitution,
and both RH arithmetic formulas. Finite d checks are regressions only.

FIRST GAP: these inequalities remain compatible with a squarefree
many-point D. They do not close the surrounding-origin m=0 locus, do not
address general m!=0, and do not prove B16/JC2. An additional invariant
on the full source equation is required. No independent review, graph
promotion or repository-wide gate is claimed.
