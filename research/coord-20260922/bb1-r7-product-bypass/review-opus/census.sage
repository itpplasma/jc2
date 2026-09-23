# Reviewer census (independent derivation): f2 implicitized by hand, (y-(x-1)/3-2)^2=(x-1)^5.
R.<x,y> = QQ[]
f1 = y^2 - x^3
f2 = (y - (x-1)/3 - 2)^2 - (x-1)^5
T.<t> = QQ[]
assert f2(t^2+1, t^5+t^2/3+2) == 0 and f1(t^2, t^3) == 0
r = f1.resultant(f2, y).univariate_polynomial()
print('Res_y deg', r.degree(), 'squarefree', r.is_squarefree(), 'r(0), r(1)', r(0), r(1))
# Bezout 3*5=15; affine 10 => 5 at infinity; Step 0 predicts s'*n = 5*2 = 10
# translation family: h_v(t) = f1(p(t), q(t)+v) degree check
S.<v> = QQ[]; TT.<tt> = S[]
h = f1(tt^2+1, tt^5+tt^2/3+2+v)
print('deg_t h_v', h.degree(), 'lc', h.leading_coefficient())
# parallel parabola control: C=y-x^2, D=(t,t^2+... ) ; h_v = v - 1 style
h0 = (tt^2 + v) - tt^2 - 1
print('parabola control deg_t', h0.degree())
