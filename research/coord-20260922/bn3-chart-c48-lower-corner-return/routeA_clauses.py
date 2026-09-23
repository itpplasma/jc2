"""Route A: closed-form clause arithmetic for C48a-e (GGHV 1708.07936v1 Thm 2.20 (7),(8),(13)),
closed-form auxiliary top coefficient, and the pole/filter test. Fractions only, no CAS.
Coordinates (x,y)=(u,f+lambda) as in GGHV; swapped (X,Y)=(f+lambda,u) as in GGV/filter."""
from fractions import Fraction as Fr
from math import gcd

m, n, g = 2, 3, 12
CELLS = {  # printed chains (p.28), orientation as printed
    "C48a": ((2, 3), [(12, 36), (12, 33), (Fr(11, 3), 8)]),
    "C48b": ((2, 3), [(12, 36), (9, 24), (Fr(11, 3), 8)]),
    "C48c": ((2, 3), [(12, 36), (Fr(21, 4), 9), (Fr(19, 4), 8)]),
    "C48d": ((2, 3), [(12, 36), (Fr(21, 4), 9), (Fr(12, 4), 5)]),
    "C48e": ((3, 2), [(12, 36), (12, 30), (Fr(16, 3), 10), (Fr(11, 6), 3)]),
}


def integral(A):
    return all(Fr(c).denominator == 1 for c in A)


def direction(A, B):
    dx, dy = Fr(A[0] - B[0]), Fr(A[1] - B[1])
    # (rho,sigma) orthogonal to A-B, rho>0: rho*dx + sigma*dy = 0
    r, s = dy, -dx
    den = r.denominator * s.denominator // gcd(r.denominator, s.denominator)
    r, s = int(r * den), int(s * den)
    h = gcd(r, s)
    r, s = r // h, s // h
    return (r, s) if r > 0 else (-r, -s)


for name, ((mm, nn), ch) in CELLS.items():
    print(f"== {name} printed (m,n)=({mm},{nn}); analysed as the P-side with m_used={mm}")
    l = 1
    t = None
    for i in range(len(ch) - 1):
        A, B = ch[i], ch[i + 1]
        rho, sig = direction(A, B)
        # IIb candidate via (2.5): B = (k/(m l),0) + (mlam/m)(-sig/rho,1)
        mlam = Fr(B[1]) * mm
        k = (Fr(B[0]) - (mlam / mm) * Fr(-sig, rho)) * mm * l
        # face of P_i through en = m*A on line rho*i+sig*j = w; monomials x^(k/l + (-sig/rho) j) y^j
        en = (mm * Fr(A[0]), mm * Fr(A[1]))
        degw = en[1] / rho  # degree of p_i in w = z^rho
        iib_ok = (rho, sig) != (1, 0) and mlam.denominator == 1 and k.denominator == 1 \
            and mlam % mm == 0 and mlam <= degw
        iia_ok = integral(B) and l == 1 and (B[0] - B[1]) < 0
        typ = "IIa" if (iia_ok and not iib_ok) else ("IIb" if (iib_ok and not iia_ok) else "AMBIG")
        print(f"  step {i}: A={tuple(map(str,A))} -> {tuple(map(str,B))} dir=({rho},{sig}) "
              f"IIb:(k={k}, m_lam={mlam}, deg_w p={degw}, ok={iib_ok}) IIa ok={iia_ok} => {typ}")
        assert typ != "AMBIG"
        if typ == "IIb":
            t = i
            # st: lowest j on the face with v_{1,-1}>0 and st/m in N x N0 (13), j multiple of rho (l=1)
            st = None
            for j in range(0, int(en[1]) + 1, rho):
                ix = Fr(k, 1) / l + Fr(-sig, rho) * j
                if ix - j > 0 and (ix / mm).denominator == 1 and Fr(j, mm).denominator == 1:
                    st = (ix, j)
                    break
            single = (mlam == degw)
            print(f"  t={t}, l_(t+1)={rho}, st_(rho,sigma)(P_side)={tuple(map(str,st))}, "
                  f"last lower corner A_t'={tuple(str(c/mm) for c in st)}, single-root face={single}")
            # P-face (m=2) from the P_side face (scale by 2/mm): endpoints in (x,y)
            s = Fr(2, mm)
            stP, enP = (st[0] * s, st[1] * s), (en[0] * s, en[1] * s)
            a_, b_ = 1 if sig == -1 else None, rho
            eta = (sig, rho)
            S = (enP[1], enP[0])  # swapped start: the (1,-1)-max endpoint
            N = (enP[1] - stP[1]) / rho  # w-degree of the P face
            s0 = stP[0]  # Y-exponent at the low endpoint (X^0 Y^s0)
            veta = eta[0] * S[0] + eta[1] * S[1]
            wF = eta[0] + eta[1]
            print(f"  P-face in (X,Y): Y^{s0} q(X^{rho}Y), deg q={N}, eta={eta}, start S={tuple(map(str,S))}, "
                  f"v_eta(P)={veta}, omega-value on face={-veta}")
            if rho > 3:
                tt = Fr(b_ - 1, b_ - 3)
                print(f"  FILTER (b>3a): t=(b-a)/(b-3a)={tt}, g={g}, g|t? {tt.denominator==1 and tt % g == 0}"
                      f" -> {'EXCLUDED' if not (tt.denominator==1 and tt % g == 0) else 'survives'}")
            # F = X Y h(X^rho Y)-type: top monomial X^(1+rho k)Y^(1+k) (weight -a+b = wF, a=1)
            # top coefficient of [X^(1+rho K) Y^(1+K), X^(rho N) Y^(N+s0)]: (1+rho K)(N+s0)-(1+K)(rho N)
            K = Fr(rho * N - (N + s0), (N + s0) * rho - rho * N)  # solve (1+rhoK)(N+s0)=(1+K)rhoN
            stF = (1 + rho * K, 1 + K)
            norm = (S[0] / 2, S[1] / 2)
            ratio = stF[0] / norm[0]
            assert ratio == stF[1] / norm[1]
            q = ratio.denominator
            print(f"  auxiliary: deg h K={K}, st(F)={tuple(map(str,stF))} = ({ratio})*{tuple(map(str,norm))}, "
                  f"q={q}, qm={q*m}; pole v_omega(H)=2, {q*m}|2? {2 % (q*m) == 0}"
                  f" -> {'EXCLUDED' if 2 % (q*m) else 'survives'}")
            break
        l = l if typ == "IIa" else rho
