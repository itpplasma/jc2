
vals = {"17/3": QQ(17)/3, "-5/7": QQ(-5)/7, "2": QQ(2), "0": QQ(0)}
for label, sv in vals.items():
    disc = -16*(4*0^3 + 27*(-sv)^2)  # short Weierstrass w^2=x^3-(-sv): y^2=x^3+... form
    # use w^2 = s - x^3  <=>  w^2 = -(x^3 - s), set Y=w, X=x: Y^2 = -X^3+s
    # multiply to Weierstrass y^2=x^3+A x+B via (X,Y)->(-X,Y): Y^2 = X^3 + s
    try:
        E = EllipticCurve([0, sv])
        print(label, "smooth elliptic, disc=", E.discriminant(), "j=", E.j_invariant())
    except Exception as e:
        print(label, "SINGULAR (not an elliptic curve):", str(e)[:60])
