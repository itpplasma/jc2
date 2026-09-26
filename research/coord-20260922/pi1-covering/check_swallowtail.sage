# Singular points of h = {disc_t(t^4 + t^2 + a t + b) = 0} and their type,
# plus the weighted leading form at infinity (weights a:3, b:4).
R.<a,b> = QQ[]
S.<t> = R[]
h = (t^4 + t^2 + a*t + b).discriminant()
print("h =", h.factor())
I = R.ideal([h, h.derivative(a), h.derivative(b)])
for P in I.primary_decomposition():
    pts = P.radical().variety(QQbar)
    for pt in pts:
        A, B = pt[a], pt[b]
        T.<u,v> = QQbar[]
        g = h.change_ring(QQbar)(u + A, v + B)
        # local Milnor number and branch count via Singular in ds ordering
        print("sing pt", (A, B), "lowest-degree part:", sum(c*m for c, m in g if m.degree() == min(mm.degree() for cc, mm in g)).factor())
top = sum(c*m for c, m in h if 3*m.degree(a) + 4*m.degree(b) == max(3*mm.degree(a) + 4*mm.degree(b) for cc, mm in h))
print("weighted top form:", top.factor())
