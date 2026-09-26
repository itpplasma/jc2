import numpy as np, sympy as sp
from present import *
xt=lambda t:t**3-3*t; yt=lambda t:t**4-2*t**2
f,co=setup(xt,yt)
print('start roots',start_positions(co))
for c in [-2,0,2]:
    for s,w in xloop_relations(co,c):
        print(c,'e%d ='%(s+1),w)
