# L8 x: deg 3, #disc pts 2, disc deg 2
#  x=2.000000+0.000000i  braid [np.int64(-1), np.int64(-1), np.int64(-1)]
#  x=-2.000000+0.000000i  braid [np.int64(-2), np.int64(-1), np.int64(-2), np.int64(-1), np.int64(-2), np.int64(-1), np.int64(-2)]
F:=FreeGroup(3);; g:=GeneratorsOfGroup(F);;
G:=F/[g[2]^-1*g[1]^-1*g[2]*g[1]*g[2]*g[1]^-1,
 g[2]^-1*g[1]^-1*g[2]^-1*g[1]*g[2]*g[1],
 g[3]^-1*g[2]^-1*g[1]*g[2]*g[3]*g[1]^-1,
 g[3]^-1*g[2]^-1*g[1]^-1*g[3]*g[1]*g[2]*g[3]*g[2]^-1,
 g[3]^-1*g[2]^-1*g[1]^-1*g[3]^-1*g[2]*g[3]*g[1]*g[2]];;
