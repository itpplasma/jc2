# print implicit equation of xi -> (p, q)
import sys
R.<u,v> = QQ[]; S.<xi> = QQ[]; T.<uu,vv,x> = QQ[]
p, q = S(sys.argv[1]), S(sys.argv[2]); print(R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0)))
