def report(cval, label):
    print(f"--- {label}: c={cval} ---")
    S = singular
    S.eval('LIB "normal.lib"; LIB "primdec.lib"; LIB "brnoeth.lib";')
    S.eval(f'ring r=0,(x,y,z),dp; poly F = x^3*y^2 - 2*x^2*y*z^2 + 2*x*z^4 - ({cval})*z^5;')
    S.eval('ideal I = F;')
    out = S.eval('genus(I);')
    print("genus(I) =", out)

report(1,"generic c=1")
report(-3,"generic c=-3")
report(0,"special c=0")
