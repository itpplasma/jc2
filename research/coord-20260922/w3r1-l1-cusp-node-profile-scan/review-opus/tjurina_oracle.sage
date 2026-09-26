# Oracle 1: Tjurina/Milnor-length bookkeeping via Groebner bases (no (s,p) elimination)
R.<t,x,y> = QQ[]
S.<X,Y> = QQ[]
T.<U,V,W> = QQ[]
def curve(kind,a,b):
    if kind=='P2': f1,f2 = t^3+a*t^2-x, t^4+b*t^3-y
    else: f1,f2 = t^4+a*t^3-x, t^5+b*t^4-y
    F = S(f1.resultant(f2,t).subs({x:X,y:Y}))
    return F
for kind in ['P2','P3']:
  for (a,b) in [(2,1),(3,-2),(5,7)]:
    F = curve(kind,QQ(a),QQ(b))
    d = F.degree()
    J = S.ideal([F,F.derivative(X),F.derivative(Y)])
    M = S.ideal([F.derivative(X),F.derivative(Y)])
    tj = J.vector_space_dimension(); nsing = J.radical().vector_space_dimension()
    # Milnor/Tjurina at origin via localization: saturate away other points
    J0 = J + S.ideal([X^8, Y^8])  # crude local part at origin (sufficient power)
    tj0 = J0.vector_space_dimension()
    mu_tot = (M + S.ideal([F])).vector_space_dimension()
    # singularities at infinity: homogenize
    Fh = sum(c*U^e[0]*V^e[1]*W^(d-e[0]-e[1]) for e,c in F.dict().items())
    Jinf = T.ideal([Fh, Fh.derivative(U), Fh.derivative(V), Fh.derivative(W), W])
    inf_sing = Jinf.dimension()  # -1/0 => no points (affine dim of cone): 0 means only origin of cone
    top = sum(c*U^e[0]*V^e[1] for e,c in F.dict().items() if e[0]+e[1]==d)
    print(kind,(a,b),'deg',d,'irred',len(F.factor())==1 and F.factor()[0][1]==1,'tjurina_total',tj,'tjurina_at_0',tj0,
          '#singpts',nsing,'cone dim of sing at infty',inf_sing,'top form',top.factor())
