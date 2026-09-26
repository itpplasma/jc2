# Reviewer oracle: pi_1(C^2 - C u D), C={y^2=x^3}, D=C+(0,d), d>0, derived in the x-projection
# (no Z/3 cover, no Reidemeister-Schreier). Base x0>0 small; fibre points -w<w<d-w<d+w, w=x0^(3/2);
# g1,g2 around -w,w (C), g3,g4 around d-w,d+w (D). Cusp fibre x=0: braid s1^3 s3^3.
# Node x_k=(d^2/4)^(1/3) w^k: path = arc of angle +-2pi/3 at radius |x0| (braid h^{+-1}, h=s1 s3), then ray.
# Hurwitz s_i: g_i -> g_i g_(i+1) g_i^-1, g_(i+1) -> g_i.  h(g2)=g1, h(g3)=g3 g4 g3^-1,
# h^-1(g2)=g2^-1 g1 g2, h^-1(g3)=g4.  Node pairs (C-local, D-local) along one path each:
F:=FreeGroup("g1","g2","g3","g4");; g1:=F.1;; g2:=F.2;; g3:=F.3;; g4:=F.4;;
Cm:=function(u,v) return u*v*u^-1*v^-1; end;;
NP:=[[g2,g3],[g1,g3*g4*g3^-1],[g2^-1*g1*g2,g4]];;
G:=F/[g1*g2*g1*(g2*g1*g2)^-1, g3*g4*g3*(g4*g3*g4)^-1,
      Cm(NP[1][1],NP[1][2]), Cm(NP[2][1],NP[2][2]), Cm(NP[3][1],NP[3][2])];;
Cgens:=[g1,g2];; Dgens:=[g3,g4];;
