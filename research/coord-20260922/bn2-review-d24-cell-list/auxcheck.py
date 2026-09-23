# Reviewer plug-in check of the bn1 s.4 C45 auxiliary (not a solve): F=U V h(U V^3), R=U^2 (U V^3-1)^22,
# test F_U R_V - F_V R_U = +-R for the printed h; also the G44 oracle h=-(t-1)(11t-13)/52.
import sympy as sp
U,V,t=sp.symbols('U V t')
def br(F,R): return sp.expand(sp.diff(F,U)*sp.diff(R,V)-sp.diff(F,V)*sp.diff(R,U))
h45=(t-1)*(6561*t**6-41553*t**5+110808*t**4-160056*t**3+133380*t**2-62244*t+13832)/sp.Integer(27664)
R45=U**2*(U*V**3-1)**22; F45=sp.expand(U*V*h45.subs(t,U*V**3))
b=br(F45,R45); print("G45: bracket-R==0:",sp.expand(b-R45)==0," bracket+R==0:",sp.expand(b+R45)==0, " deg h:",sp.degree(h45,t))
h44=-(t-1)*(11*t-13)/sp.Integer(52); R44=U**6*V**2*(U*V**4-1)**16; F44=sp.expand(U*V*h44.subs(t,U*V**4))
b=br(F44,R44); print("G44: bracket-R==0:",sp.expand(b-R44)==0," bracket+R==0:",sp.expand(b+R44)==0)
