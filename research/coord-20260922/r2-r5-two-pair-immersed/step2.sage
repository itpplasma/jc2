R.<t1,t2> = QQ[]
a,b,c,e = QQ(1),QQ(-2),QQ(3),QQ(-1)
def p(t): return t^4 + a*t^2 + b*t
def q(t): return t^6 + t^5 + c*t^3 + e*t
dp = (p(t1)-p(t2))/(t1-t2)
dq = (q(t1)-q(t2))/(t1-t2)
dp = dp.numerator() if hasattr(dp,'numerator') else dp
Rf = R.fraction_field()
Pnum = (p(t1)-p(t2))
Qnum = (q(t1)-q(t2))
Pred = Pnum // (t1-t2)
Qred = Qnum // (t1-t2)
I = R.ideal([Pred, Qred])
# self-crossing pairs (t1,t2), t1<t2 by symmetry; compute variety over QQbar via resultant elimination
res = Pred.resultant(Qred, t2)
print("resultant in t1 (self-int eq), factor over QQ:")
print(res.factor())
