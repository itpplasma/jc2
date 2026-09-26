# Reviewer check of the author's s.2 Reidemeister-Schreier step: kernel of Gamma~/<<c^3>> -> Z/3.
# Gamma~ = <g1..g4,c | g^c = beta_0(g), [g2,g3]>, beta_0 = s1 s3 with the Hurwitz rule of Q.g
# (c^-1 g1 c = g1 g2 g1^-1, c^-1 g2 c = g1, same on g3,g4).
F:=FreeGroup("g1","g2","g3","g4","c");; g1:=F.1;; g2:=F.2;; g3:=F.3;; g4:=F.4;; c:=F.5;;
Gt:=F/[c^-1*g1*c*(g1*g2*g1^-1)^-1, c^-1*g2*c*g1^-1, c^-1*g3*c*(g3*g4*g3^-1)^-1, c^-1*g4*c*g3^-1,
       g2*g3*g2^-1*g3^-1, c^3];;
