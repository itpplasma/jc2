"""Independent full-space oracle: all completions A=S^2+lower, B=S^3+lower (constant
terms dropped: invisible to J), equations coeffs of J(A,B)-c*x, plus c*t-1 (c!=0).
Groebner basis over GF(32003) in Singular; reports whether 1 is in the ideal.
Usage: python3 fullspace_singular.py '<S in x,y>' k"""
import sys, subprocess, sympy as sp
x, y, c, t = sp.symbols('x y c t')
S = sp.expand(sp.sympify(sys.argv[1])); k = int(sys.argv[2])
ua, ub, A, B = [], [], S**2, S**3
for d in range(1, 2*k):
    for i in range(d+1):
        v = sp.Symbol(f'a{d}_{i}'); ua.append(v); A += v*x**i*y**(d-i)
for d in range(1, 3*k):
    for i in range(d+1):
        v = sp.Symbol(f'b{d}_{i}'); ub.append(v); B += v*x**i*y**(d-i)
Jac = sp.expand(sp.diff(A, x)*sp.diff(B, y) - sp.diff(A, y)*sp.diff(B, x) - c*x)
eqs = [str(e) for e in sp.Poly(Jac, x, y).coeffs()] + [str(c*t - 1)]
vs = ','.join(str(v) for v in ua + ub + [c, t])
scr = f"""option(redSB); ring r=32003,({vs}),dp; ideal I={','.join(eqs).replace('**','^')};
ideal G=std(I); print(size(G)); print(reduce(1,G)); quit;"""
out = subprocess.run(['Singular', '-q'], input=scr, capture_output=True, text=True, timeout=115)
lines = out.stdout.strip().splitlines()
print(f"S={S} k={k} unknowns={len(ua)+len(ub)+2} eqs={len(eqs)} |G|={lines[0] if lines else '?'} "
      f"reduce(1,G)={lines[-1] if lines else out.stderr[:200]} ->",
      "EXCLUDED (1 in ideal)" if lines and lines[-1].strip() == '0' else "c!=0 branch EXISTS")
