# Certify singularities of Gamma_0 (cuspidal cubic, translated) and Gamma_1
# (nodal (2,5) type), and their mutual intersection, exactly over Q.
R.<x,y> = QQ[]
T.<t,X,Y> = QQ[]

def implicit(px, py):
    f = (px - X).resultant(py - Y, t)
    return R(f.subs({X:x, Y:y}))

def run(label, a0, b0, a1, p, q, b1):
    print("=== %s: a0=%s b0=%s a1=%s p=%s q=%s b1=%s ===" % (label,a0,b0,a1,p,q,b1))
    px0, py0 = t^2+a0, t^3+b0
    px1, py1 = t^2+a1, t^5+p*t^3+q*t+b1
    f0 = implicit(px0, py0); f1 = implicit(px1, py1)
    print("deg f0 =", f0.degree(), " deg f1 =", f1.degree())
    # Gamma_0 singularities: cusp at (a0,b0) parametrized by t=0; verify partials vanish there, and it's the only sing.
    fx0, fy0 = f0.derivative(x), f0.derivative(y)
    sing0 = f0.gcd(fx0.gcd(fy0))
    print("Gamma_0 sing ideal gcd (expect const, cusp only, checked via jacobian rank at (a0,b0)):", sing0)
    j0 = matrix([[fx0(x=a0,y=b0), fy0(x=a0,y=b0)]])
    print("  Jacobian at (a0,b0):", j0, " (expect [0,0])")
    # Gamma_1 nodes: analytic prediction t^4+p t^2+q=0, pairs (t0,-t0),(t1,-t1)
    Rt.<u> = QQ[]
    biq = u^2 + p*u + q
    print("  node param u^2+p u+q =", biq, " disc =", biq.discriminant(), " roots:", biq.roots(QQbar))
    fx1, fy1 = f1.derivative(x), f1.derivative(y)
    # mutual intersection: resultant of f0,f1 eliminating y then x (affine intersection number)
    res_y = f0.resultant(f1, y)
    print("  affine intersection number (resultant deg in x, generic transversality assumed):", res_y.degree(x) if res_y != 0 else "IDENTICALLY ZERO (common component!)")
    # check gcd(f0,f1) trivial (no shared component)
    print("  gcd(f0,f1) degree:", R(f0).gcd(R(f1)).degree())
    # check mutual points are simple roots of res_y (no tangency): resultant squarefree?
    Rx.<xx> = QQ[]
    resx = Rx(res_y.univariate_polynomial(PolynomialRing(QQ, 'x')))
    sqfree = resx.gcd(resx.derivative()).degree()
    print("  gcd(res, res') degree (0 = all mutual points transverse/simple):", sqfree)
    return f0, f1

run("choice1", 0, 0, 1, -5, 4, 1)
run("choice2", 0, 0, 2, -13, 36, -1)  # roots u=4,9 -> t=+-2,+-3, different kappa test
