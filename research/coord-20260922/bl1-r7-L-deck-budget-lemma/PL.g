# P_L: deck-symmetric presentation of pi_1(C^2 - C u D_L), from the Z/2 quotient (x,y)->(x,y^2) + Reidemeister-Schreier.
# a0=f, a1=e f e (C-meridians, local cusp pair); b0=g, b1=e g e (D-meridians, D-node pair up to conj.).
FL := FreeGroup("a0","a1","b0","b1");; a0:=FL.1;; a1:=FL.2;; b0:=FL.3;; b1:=FL.4;;
CM := function(p,q) return p*q*p^-1*q^-1; end;
PL := FL/[ a0*a1*a0*(a1*a0*a1)^-1,        # cusp of C (c=0)
           CM(b0,b1),                   # node of D (c=-1)
           a0^-1*b0*a0*(a1^-1*b1*a1)^-1,  # D tangent to fibre on fixed line (c=2)
           CM(a1,b0), CM(a0,b1) ];;   # two mutual nodes (c=-2/3), one deck orbit
