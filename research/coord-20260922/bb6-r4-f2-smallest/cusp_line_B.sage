# (B) check for D={x^2=y^3} (Palka normal form of the mu=11 E-curve) and D'={y=c}, c!=0
# (every generic translate of a horizontal line is again y=c', c'!=0). Literal cross relators
# [x_D', x_D] in the presentation are the evidence; a second projection is the replay.
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
def run(g1, g2, tag):
    G, dic = fundamental_group_arrangement([g1, g2], projective=False)
    print(tag, '| G =', G, '| meridians', dic)
g1 = x^2 - y^3
for c in [1, 2]:
    run(g1, y - c, 'cusp+line y=%s' % c)
run(g1(x + 3*y/11, y + 2*x/13), (y - 1)(x + 3*y/11, y + 2*x/13), 'second-projection')
