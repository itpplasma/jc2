# Full cross-check across all 24 printed rows (F1-F24) of arXiv:1708.07936v1 p.25.
# Engine A: impl1_constructive.mn_family (Prop 3.2 Bezout construction, p.20-21)
# Engine B: brute force over eq (3.17): (m+n)*b*k - n*(b*l-a) = k, m,n>1, gcd(m,n)=1
# using the ORIGINAL printed k (not Algorithm 9's internal reassigned k/e).
from math import gcd
from impl1_constructive import mn_family
from table_data import TABLE

def brute(a, l, b, k, bound=400, nmax=30):
    bl_a = b*l - a
    sols = []
    for m in range(2, bound):
        # solve n from (m+n)*b*k - n*bl_a = k  => n*(b*k - bl_a) = k - m*b*k => n = (k - m*b*k)/(b*k-bl_a)
        denom = b*k - bl_a
        if denom == 0:
            continue
        num = k - m*b*k
        if num % denom != 0:
            continue
        n = num // denom
        if n > 1 and gcd(m, n) == 1:
            sols.append((m, n))
        if len(sols) >= nmax:
            break
    return sorted(sols)

def eval_formula(mstr, nstr, j):
    return eval(mstr, {"j": j}), eval(nstr, {"j": j})

report = []
for name, A0, (a,l,b), k, mstr, nstr in TABLE:
    printed = [eval_formula(mstr, nstr, j) for j in range(4)]
    printed_valid = [(m,n) for (m,n) in printed if gcd(m,n)==1]
    cons = mn_family(a, l, b, k, jmax=8)
    cons_pairs = [(m,n) for (m,n,g) in cons if g == 1][:4]
    br = brute(a, l, b, k, bound=300, nmax=4)
    # gcd=1 subset of printed formula, first 4 terms
    match_cons_brute = cons_pairs == br
    match_printed_subset = set(printed_valid) <= set(cons_pairs) or set(printed_valid) <= set(br)
    report.append((name, (a,l,b), k, printed, cons_pairs, br, match_cons_brute, match_printed_subset))

for r in report:
    name, corner, k, printed, cons, br, mcb, mps = r
    flag = "OK" if mcb and mps else ("ENGINES-DISAGREE" if not mcb else "PRINTED-INDEX-OFFSET")
    print(f"{name:4s} corner={corner} k={k}  printed(j0..3)={printed}  cons={cons}  brute={br}  [{flag}]")
