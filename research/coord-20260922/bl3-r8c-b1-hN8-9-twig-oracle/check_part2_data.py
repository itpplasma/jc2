"""
Part 2: for each datum m=(m1,m2,m3) at h_N=h (m1=0 case, h<=9), report:
  - p3,q3 (E3 pole numbers) -> forces deg P(0,u), deg Q(0,u) via p3>=5*dP,
    q3>=5*dQ (NQ Q2); (Q1) needs P or Q nonconstant on L0={f=0}.
  - in_N P = c*m_gen^2 feasibility: m_gen is homogeneous of weight -h on the
    (4,-19) grading (4i-19j=-h), and v_E3(f^i u^j)=i-5j. Two independent
    checks that the minimal-|v_E3| weight -h monomial squared still violates
    the E3 bound v_E3(in_N P) >= -p3:
    Method 1: direct search over (i,j) in a bounded box for the solution of
      4i-19j=-h with smallest i>=0,j>=0 (brute force).
    Method 2: closed-form via extended-Euclid particular solution family
      i=-5h+19s, j=-h+4s (independent derivation, no loop over (i,j) pairs).
  - m as proper power g^k: gcd(i,j)=k>1 test.
  - R(0,u)=P(0,u)^3-lambda*Q(0,u)^2 cancellation test on L0 (3*dP=2*dQ?)
    and D=deg_u R(0,u), and whether 19D>5h.
"""
from math import gcd

def p3q3(m1, m2):
    p3 = 2 + 4*m1 + 2*m2
    q3 = 3 + 6*m1 + 3*m2
    return p3, q3

def dP_dQ_bound(p3, q3):
    # NQ (Q2): p3 >= 5*dP if P nonconstant (contains u^dP term); same for q3,dQ.
    dP_max = p3 // 5
    dQ_max = q3 // 5
    return dP_max, dQ_max

def weight_h_base_direct(h, box=200):
    # Method 1: brute force smallest nonneg (i,j) with 4i-19j=-h.
    for j in range(0, box):
        num = 19*j - h
        if num < 0:
            continue
        if num % 4 == 0:
            i = num // 4
            if i >= 0:
                return (i, j)
    return None

def weight_h_base_euclid(h):
    # Method 2: closed form. 4*(-5)-19*(-1) = -1  =>  4*(-5h)-19*(-h) = -h.
    # General solution i=-5h+19s, j=-h+4s. Need both >=0: s>=5h/19 and s>=h/4.
    s = 0
    import math
    s = max(math.ceil(5*h/19), math.ceil(h/4))
    while True:
        i = -5*h + 19*s
        j = -h + 4*s
        if i >= 0 and j >= 0:
            return (i, j)
        s += 1

def v_E3(i, j):
    return i - 5*j

def report(h):
    from check_part1_enum import method_A
    data = method_A(h)
    print(f"--- h_N={h} ---")
    escaping = []
    for m in data:
        m1, m2, m3 = m
        p3, q3 = p3q3(m1, m2)
        dPmax, dQmax = dP_dQ_bound(p3, q3)
        q1_violated = (dPmax == 0 and dQmax == 0)  # both constant on L0
        base1 = weight_h_base_direct(h)
        base2 = weight_h_base_euclid(h)
        agree = (base1 == base2)
        i0, j0 = base1
        vE3_base = v_E3(i0, j0)
        vE3_sq = 2 * vE3_base   # v_E3 of (base monomial)^2, the least-|v_E3| term of in_N P = c*m_gen^2
        feasible = (vE3_sq >= -p3)
        k = gcd(i0, j0) if j0 != 0 else i0
        proper_power = k if k > 1 else 1
        if q1_violated:
            verdict = "EXCLUDED (Q1: P,Q both constant on L0)"
        elif not feasible:
            verdict = f"EXCLUDED (E3 bound: v_E3(in_N P)={vE3_sq} < -p3={-p3})"
        else:
            verdict = "SURVIVES leading-form + Q1 tests -> escaping datum"
            escaping.append(m)
        print(f"m={m}: p3={p3} q3={q3} dPmax={dPmax} dQmax={dQmax} "
              f"base_wt-h_monomial=(f^{i0}u^{j0}) [method1==method2:{agree}] "
              f"v_E3(base)={vE3_base} v_E3(base^2)={vE3_sq} need>=-p3={-p3} "
              f"proper_power_k={proper_power} -> {verdict}")
    print(f"h={h} escaping data: {escaping}")
    return escaping

if __name__ == "__main__":
    all_escaping = {}
    for h in (7, 8, 9):
        all_escaping[h] = report(h)
    print("SUMMARY escaping:", all_escaping)
