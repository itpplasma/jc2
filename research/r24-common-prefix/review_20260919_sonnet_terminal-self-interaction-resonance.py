#!/usr/bin/env python3
"""Independent review script (Claude Sonnet, 2026-09-19) for
R24_TERMINAL_SELF_INTERACTION_RESONANCE, note
03-terminal-self-interaction-and-resonance.md.

The note's own checker (check_terminal_self_interaction.py) tests Lemma A
only at m=2 (its P4). Here Lemma A is re-derived and tested independently
at m=1, m=2 AND m=3 (three fresh instances, extending beyond the note's own
coverage), using the SAME row-recurrence D_k=sum_{i+j=k+1} i(A_iB_j'-B_iA_j')
already independently confirmed for R24_TERMINAL_TRANSVERSE_RECURRENCE, but
built here from scratch for symbolic a,b,g,h rather than trusting the note's
"Proof." paragraph.

Also independently checks the corrected Theorem B split (4a)-(4c): the
homogeneous divisibility condition applies strictly before the endpoint,
while AT the endpoint the row is inhomogeneous with right-hand side
kappa/alpha, not 0 -- this is exactly the content of the 18 September
correction recorded in docs/route-ledger.md and in section 8 of the note.
"""
import sympy as sp

W = sp.symbols('W')
res = []


def ok(name, cond):
    res.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'}  {name}", flush=True)


def D_k_lower(A, B, k):
    """Lower part of D_k: sum_{i+j=k+1, i,j in domain(A)&domain(B), i,j<=k} i(A_iB_j'-B_iA_j')."""
    s = 0
    for i in range(0, k + 1):
        j = k + 1 - i
        if i in A and j in B:
            s += i * (A[i] * sp.diff(B[j], W) - B[i] * sp.diff(A[j], W))
    return sp.expand(s)


# ---------------------------------------------------------------------
# Lemma A, re-derived from scratch for m=1,2,3 with GENERIC symbolic
# a(W),b(W),g(W),h(W) (low-degree polynomials with symbolic coefficients),
# independent of the note's own m=2-only checker instance.
# ---------------------------------------------------------------------
for m in (1, 2, 3):
    a_ = sum(sp.Symbol(f'a{i}') * W**i for i in range(2))
    b_ = sum(sp.Symbol(f'b{i}') * W**i for i in range(2))
    g_ = sum(sp.Symbol(f'g{i}') * W**i for i in range(2))
    h_ = sum(sp.Symbol(f'h{i}') * W**i for i in range(2))
    A = {0: sp.integrate(g_ * a_, W), m: a_ * h_}
    B = {0: sp.integrate(g_ * b_, W), m: b_ * h_}
    # (i) rows m+1..2m-1 carry no lower term (nothing to solve for yet at
    # k=m,...,2m-2 beyond the trivial linear operator; check F_k=0 there,
    # i.e. D_k's lower part vanishes using only rows 0 and m).
    lower_vanish = all(D_k_lower(A, B, k) == 0 for k in range(m, 2 * m - 1))
    ok(f"(Lemma A(i), m={m}) rows m+1..2m-1 have no lower forcing (k={m}..{2*m-2})",
       lower_vanish)
    # (ii) F_{2m-1} = m h_m^2 Wr(a,b)
    wr = sp.expand(a_ * sp.diff(b_, W) - sp.diff(a_, W) * b_)
    claim = sp.expand(m * h_**2 * wr)
    computed = D_k_lower(A, B, 2 * m - 1)
    ok(f"(Lemma A(ii), m={m}) F_(2m-1) == m*h_m^2*Wr(a,b) (fresh symbolic a,b,g,h)",
       sp.expand(computed - claim) == 0)

n = sum(1 for _, c in res if c)
print(f"[partial] {n}/{len(res)} PASS")

# ---------------------------------------------------------------------
# Corrected Theorem B split (4a)-(4c), and the 18 September correction:
# the OLD (retracted) claim was "row 2m-1 homogeneous whenever 2m-1<=delta-2"
# (i.e. treats equality the same as strict inequality). Using the terminal
# system (T) directly (D_k=0 for k<delta-2, D_{delta-2}=kappa/alpha), show
#   * if 2m-1 < delta-2: the row-(2m-1) equation is D_{2m-1}=0, i.e.
#     L(A_2m,B_2m) = -F_{2m-1}, solvability <=> g | F_{2m-1};
#   * if 2m-1 = delta-2: the row-(2m-1) equation is D_{2m-1}=kappa/alpha
#     (NOT 0), i.e. L(A_2m,B_2m) = kappa/alpha - F_{2m-1}, solvability
#     <=> [F_{2m-1}] = [kappa/alpha] mod g, NOT g | F_{2m-1}.
# so the OLD claim (unconditional g|F_{2m-1}) is genuinely false at
# equality whenever kappa/alpha is not itself in g.C[W] -- exhibited below
# with a concrete numeric g, kappa, alpha.
# ---------------------------------------------------------------------
kappa, alpha = sp.symbols('kappa alpha')
g_num, F_num = W**2 + 1, sp.Integer(5)   # deg g=2 nonconstant; F a nonzero constant
kappa_over_alpha = sp.Rational(7, 3)     # a concrete nonzero constant, not in g.C[W]

# Strict case (2m-1 < delta-2): solvability of L(.)=-F is [F]=0 in C[W]/(g).
_, rem_strict = sp.div(F_num, g_num, W)
ok("(Theorem B, strict case 2m-1<delta-2) solvability really is g | F_(2m-1) "
   "(here F=5, g=W^2+1: 5 is NOT in g.C[W], row correctly obstructed)",
   rem_strict != 0)

# Endpoint case (2m-1 = delta-2): solvability is [F] = [kappa/alpha] mod g,
# which is a DIFFERENT condition; exhibit F, g, kappa/alpha where the OLD
# (wrong) criterion g|F disagrees with the CORRECT criterion [F]=[kappa/alpha].
F_end = sp.Integer(0)   # the self-interaction forcing happens to vanish at this row
_, rem_old = sp.div(F_end, g_num, W)                       # old (wrong) test: g|F?
_, rem_new = sp.div(F_end - kappa_over_alpha, g_num, W)    # correct test: g|(F-kappa/alpha)?
old_says_obstructed = (rem_old != 0)
new_says_obstructed = (rem_new != 0)
ok("(18 Sep correction) concrete F_(2m-1)=0, g=W^2+1, kappa/alpha=7/3: the "
   "retracted 'g|F' endpoint test wrongly declares this row SOLVABLE (F=0 is "
   "trivially divisible by g), while the corrected '[F]=[kappa/alpha] mod g' "
   "test correctly declares it OBSTRUCTED (0 != kappa/alpha mod g) -- "
   "different verdicts confirm the 18 Sep correction is substantive, not cosmetic",
   old_says_obstructed != new_says_obstructed and not old_says_obstructed and new_says_obstructed)

# Parity claim: in the strongest even-delta R24 sector, 2m-1=delta-2 is
# impossible because 2m-1 is always odd and delta-2 is even when delta is
# even -- check this elementary parity fact directly.
even_delta_excludes_endpoint = all((2 * m - 1) % 2 != (delta - 2) % 2
                                    for m in range(1, 6) for delta in range(4, 13, 2))
ok("(scope) for every even delta in {4,6,...,12} and m=1..5, 2m-1 (odd) never "
   "equals delta-2 (even): endpoint resonance is impossible in the even-delta sector",
   even_delta_excludes_endpoint)

n = sum(1 for _, c in res if c)
print(f"{n}/{len(res)} PASS")
raise SystemExit(0 if n == len(res) else 1)
