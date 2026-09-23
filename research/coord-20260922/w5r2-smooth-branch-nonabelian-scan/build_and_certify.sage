# Two-tacnode smooth-branch curve, p even -> automatic pair collisions.
# p(t)=t^4+t^2 (even). q odd part qo(t)=t*(t^2-1)^2*(t^2-4)^2 forces double
# roots of qo at t=+-1 and t=+-2 -> tacnode tangency at both sites (see proof.md sec.1).
S.<t> = QQ[]
p = t^4 + t^2
qo = t*(t^2-1)^2*(t^2-4)^2
q = qo   # qe=0 for first pass
print("deg p, deg q:", p.degree(), q.degree())
dp = p.derivative(); dq = q.derivative()
print("p'(1),p'(-1),p'(2),p'(-2):", dp(1), dp(-1), dp(2), dp(-2))
print("q(1),q(-1):", q(1), q(-1))
print("q(2),q(-2):", q(2), q(-2))
print("q'(1)/p'(1), q'(-1)/p'(-1):", dq(1)/dp(1), dq(-1)/dp(-1))
print("q'(2)/p'(2), q'(-2)/p'(-2):", dq(2)/dp(2), dq(-2)/dp(-2))
# smooth-branch check: resultant of p' and q' should be nonzero (no common root)
R = dp.resultant(dq)
print("Res(p',q') =", R, " nonzero:", R != 0)
