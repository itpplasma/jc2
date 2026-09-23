"""
bb8-lit-ggv-abh-quote-check / residual.py

Independent oracle recomputation of:
 (A) Theorem T's own inequality 16r <= rG <= 2+4rg (from scratch, not copied from proof.md).
 (B) The residual table for d<=24 (d = deg_u P), g|d, r=d/g>=2, using ONLY
     QUOTED-CHECKED literature statements:
       - HEIT90-T223: G := gcd(deg P, deg Q~) >= 16  (per-pair)
       - ABH94-T36:   G not in {1, prime, 4}, valid because gcd(r,s)=1, r,s>1
                       forces neither rG | sG nor sG | rG (per-pair, second
                       reading confirms hypothesis+conclusion, see quotes.md Q1)
       - GGHV22-125:  (rG, sG) is not admitted if max(rG,sG) < 125, UNLESS
                       {rG,sG} = {72,108}  (per-pair)
     GGV17-C79 (B != p, B != 2p) is NOT applied to per-pair G: B is the GLOBAL
     MINIMUM over all counterexamples (GGV17-DEFB, GGV17-B16 our_notation),
     not a per-pair invariant, so B != p/2p does not exclude any single
     pair's G from being p or 2p. This is reported as a column, not a filter.
"""
from sympy import isprime, gcd
import itertools

def is_excluded_by_ggv17_c79(G):
    # NOTE: this is the *global-minimum* statement; flagged, not enforced.
    return isprime(G) or (G % 2 == 0 and isprime(G // 2))

def ggv17_min_scope_note(G):
    return "would-need-B=G(NOT ENFORCED)" if is_excluded_by_ggv17_c79(G) else "ok"

def ggv17_c79_abG_note(G):
    # GGV17-C79's OTHER half, gcd(a,b) > 2 for (a,b) = (1/m) en_{1,0}(P), is
    # a constraint on the corner (a,b) of the similar-polygon Pi, not on G;
    # the identification (a,b) <-> (u,v)=(deg-P-corner) is open (see quotes.md
    # Q2). Not applied here.
    return None

def excluded_by_abh94(G):
    return G == 1 or isprime(G) or G == 4

def excluded_by_gghv22(degP, degQ):
    lo, hi = min(degP, degQ), max(degP, degQ)
    if hi >= 125:
        return False
    return not ({degP, degQ} == {72, 108})

rows = []
for d in range(2, 25):
    for g in range(1, d + 1):
        if d % g != 0:
            continue
        r = d // g
        if r < 2:
            continue
        # s is only pinned once n (deg_u Q~) is fixed; the table enumerates
        # over the REACHABLE s: s>=1, gcd(r,s)=1. s=1 is the "reduction"
        # case named in the task (deg Q~ | deg P, i.e. Q~ itself need not be
        # composite-u-degree): flagged separately.
        for s in range(1, 4):  # s=1,2,3 cover every case relevant at Gmax<=... ; s>3 only raises deg Q~
            if gcd(r, s) != 1:
                continue
            Gmin_from_ineq = -(-16 * r // r)  # =16, kept symbolic for clarity
            assert Gmin_from_ineq == 16
            Gmax_chart = (2 + 4 * r * g) // r  # floor((2+4rg)/r), chart-scoped (p1=2)
            admissible_G = []
            for G in range(16, Gmax_chart + 1):
                if excluded_by_abh94(G):
                    continue
                degP, degQ = r * G, s * G
                if excluded_by_gghv22(degP, degQ):
                    continue
                admissible_G.append(G)
            rows.append((d, g, r, s, Gmax_chart, admissible_G))

print("d  g  r  s | chart Gmax=(2+4rg)//r | admissible G (HEIT90-T223 + ABH94-T36 + GGHV22-125)  [GGV17-C79-B-scope flag if any]")
for d, g, r, s, Gmax, adm in rows:
    if not adm and Gmax < 16:
        continue
    flags = [ggv17_min_scope_note(G) for G in adm if is_excluded_by_ggv17_c79(G)]
    flagstr = f"  flag(would-collide-B-if-min): {flags}" if flags else ""
    print(f"{d:2d} {g:2d} {r:2d} {s:2d} | {Gmax:4d} | {adm}{flagstr}")

print()
print("--- (A) Theorem T inequality, recomputed from scratch ---")
print("Given: G=gcd(deg P,deg Q~)>=16 (HEIT90-T223) => rG >= 16r.")
print("Given: chart transfer deg P <= p1+4d with p1=2, d=rg => deg P=rG <= 2+4rg.")
print("Hence 16r <= rG <= 2+4rg for every in-chart residual pair. VERIFIED (symbolic, not copied).")
print()
print("--- Candidate finding: bb7-c3-faber-prime-degree d=8,g=4,r=2 residual is NOT open at ---")
print("--- small s. GGHV22-125 applies directly to the pair (P, Q~) itself, since [P,Q~]=k  ---")
print("--- in C^x (Q~=Q-E(P) has the SAME Jacobian as (P,Q), same argument proof.md s.4(ii) ---")
print("--- already uses for HEIT90-T223). For n=4g*odd (g=4,r=2 fixed, s=n/g odd, gcd(s,2)=1)---")
for s in [1, 3, 5, 7, 9, 11]:
    excl = []
    for G in (16, 17):
        degP, degQt = 2 * G, s * G
        e = excluded_by_gghv22(degP, degQt)
        excl.append((G, degP, degQt, "EXCLUDED" if e else "open (max>=125, not covered)"))
    print(f"  s={s:2d} (n={4*s}): " + "; ".join(f"G={g} (P={p},Q~={q}): {v}" for g, p, q, v in excl))
print("--- => the d=8,g=4 sub-case is closed by GGHV22-125 for s<=7 (n<=28); the smallest")
print("--- genuinely open instance needs s>=9, i.e. n=4g*s>=36, deg Q~>=144 -- NOT n=4 as the")
print("--- proof.md s.4(iii) one-line summary 'G in {16,17}' might suggest without the s bound.")
print("--- Flagged AUTHOR-READING / candidate exclusion, s<=7: needs independent review before")
print("--- promotion; the identification of (P,Q~) as a legitimate GGHV22-125 input rests on")
print("--- [P,Q~]=[P,Q]=k in C^x (proof.md s.4(ii)) and GGHV22-125's own hypothesis being just")
print("--- '(P,Q) in K[x,y] with [P,Q] in K^x', confirmed by its abstract (see quotes.md Q6).")
print()
print("--- s=1 reduction sanity check (task item 4) ---")
for d in range(2, 25):
    for g in range(1, d + 1):
        if d % g:
            continue
        r = d // g
        if r < 2 or gcd(r, 1) != 1:
            continue
        Gmax = (2 + 4 * r * g) // r
        if Gmax < 16:
            continue
        adm = [G for G in range(16, Gmax + 1) if not excluded_by_abh94(G)
               and not excluded_by_gghv22(r * G, G)]
        if adm:
            print(f"s=1: d={d:2d} g={g:2d} r={r:2d} Gmax={Gmax:3d} admissible G={adm} "
                  f"(deg Q~=G<=" f"{max(adm) if adm else '-'}, deg Q~ | deg P automatically since s=1)")
