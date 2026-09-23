# Node x-values of the symmetric graph dual p=t^r - r t, q = t p - P_1, P_1'=p (exact resultant, numeric roots).
import sympy as sp, sys, cmath, math
t,u=sp.symbols('t u')
def data(r):
    p=t**r-r*t; P1=sp.integrate(p,t); q=sp.expand(t*p-P1)
    Dp=sp.cancel((p-p.subs(t,u))/(t-u)); Dq=sp.cancel((q-q.subs(t,u))/(t-u))
    R=sp.Poly(sp.resultant(Dp,Dq,u),t)
    pp=sp.Poly(sp.diff(p,t),t)
    Rt,rem=sp.div(R,pp**2); assert rem.is_zero
    g=sp.gcd(Rt,pp); sqf=sp.degree(sp.gcd(Rt,Rt.diff(t)))
    return p,q,Rt,g,sqf
for r in range(3,int(sys.argv[1])+1):
    p,q,Rt,g,sqf=data(r)
    roots=[complex(z) for z in sp.Poly(Rt,t).nroots(n=30,maxsteps=200)]
    fp=sp.lambdify(t,p); xs=[fp(z) for z in roots]
    # group into nodes: x-values appear twice
    xs_sorted=sorted(xs,key=lambda z:(round(z.real,8),round(z.imag,8)))
    nodes=xs_sorted[::2]
    inv=sorted(set(round((x**(r-1)).real,6)+1j*round((x**(r-1)).imag,6) for x in nodes),key=abs)
    # ray test: x on open segment (0,(1-r)zeta^k) <=> x/zeta^k in (1-r,0)
    onray=[]
    for x in nodes:
        for k in range(r-1):
            z=x/cmath.exp(2j*math.pi*k/(r-1))
            if abs(z.imag)<1e-7 and 1-r-1e-9<z.real<1e-9: onray.append((k,z.real))
    mind=min(abs(a-b) for i,a in enumerate(nodes) for b in nodes[i+1:]) if len(nodes)>1 else None
    print(f"r={r} degRt={Rt.degree()} gcd(Rt,p')deg={sp.degree(g)} sqfdefect={sqf} N={len(nodes)} min|dx|={mind} x^(r-1)-invariants={[complex(round(z.real,4),round(z.imag,4)) for z in inv]} onray={onray}")
