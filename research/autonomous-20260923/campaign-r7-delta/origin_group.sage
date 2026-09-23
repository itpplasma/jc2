#!/usr/bin/env sage
"""Exact affine Zariski--van Kampen check for the coincident-origin cubic."""
from sage.all import *
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement

R = PolynomialRing(QQbar, "x,y")
x, y = R.gens()
f = y**2 - x * (x + 1) ** 2
G, meridians = fundamental_group_arrangement([f], projective=False, puiseux=False)
print("curve:", f)
print("group:", G)
print("meridians:", meridians)
print("abelian invariants:", G.abelian_invariants())
