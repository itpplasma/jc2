import sympy as sp
x,y,u,v,t = sp.symbols('x y u v t')
def mu_and_SF(P,Q,name):
    # mu = deg of generic fibre = deg_y Res_x(P-u,Q-v)?  use: mu = [L:K] via resultant degree
    R = sp.Poly(sp.resultant(sp.Poly(P-u,x,y), sp.Poly(Q-v,x,y), y), x, u, v)
    # generic fibre count = number of (x,y) solutions for generic (u,v)
    Rx = sp.Poly(R.as_expr(), x)
    lead = sp.simplify(Rx.LC())
    print(f"D {name}: J={sp.simplify(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))}"
          f" degP={sp.total_degree(sp.expand(P))} degQ={sp.total_degree(sp.expand(Q))}"
          f" deg_x Res={Rx.degree()} lead_x(Res)={sp.factor(lead)}")
    return Rx.degree(), lead
m=3; N=3
mu1,l1 = mu_and_SF(x, x*y**m+y, "F_m=(x,xy^3+y)")
print("   -> mu=",mu1," S_F={u=0}, deg S_F=1 ; JEL bound=(1*4-3)/1 =",sp.Rational(1*4-3,1))
mu2,l2 = mu_and_SF(x*y, y**N, "G_N=(xy,y^3)")
print("   -> mu=",mu2," S_F={v=0}, deg S_F=1 ; JEL bound=(2*3-3)/2 =",sp.Rational(2*3-3,2))
mu3,l3 = mu_and_SF(x, y**2, "(x,y^2) proper")
print("   -> mu=",mu3," S_F empty ; JEL bound=(1*2-2)/1 =",0)
mu4,l4 = mu_and_SF(x, y**3+x*y, "(x,y^3+xy) proper")
print("   -> mu=",mu4," S_F empty ; JEL bound=(1*3-3)/1 =",0)
mu5,l5 = mu_and_SF(x, y+x**2, "shear (auto)")
print("   -> mu=",mu5," S_F empty ; JEL bound=(1*2-1)/1 =",1)

# E: Proposition 3 is a definitional tautology
Sm, corr, lam, rW, muS = sp.symbols('Sm corr lam rW mu')
lam_def = rW - Sm + corr        # lam = sum m_i(m'_i r -1) + corr = rW - Sm + corr
print("E1 lambda_P = rW - Sm + corr  (since sum m_i(m'_i r -1) = rW - Sm)")
print("E2 (ESC)+(SUZ): mu-1 = rW - lambda_P =", sp.simplify(rW - lam_def), " = Sm - corr :",
      sp.simplify(rW - lam_def - (Sm - corr))==0)
print("E3 hence  Sm <= mu-1  <=>  corr <= 0  : identity, corr is a DEFINED residual")
