#!/usr/bin/env python3
"""Exact regression checks for R7 joint H9/H10 positive-defect continuation.
Finite checks support, but do not prove, the universal lemmas in the note.
"""
from fractions import Fraction
from math import gcd

checks=0

def ok(x,msg):
    global checks
    checks+=1
    if not x: raise AssertionError(msg)

# Lemma 2: exhaustive small physical strict-edge transitions.
for W in range(2,13):
  for E in range(1,13):
    for p in range(0,8):
      Z=(p+1)*E-W
      if Z<=0: continue
      for a in range(1,12):
        for b in range(1,12):
          if gcd(a,b)!=1: continue
          D=b*W-a*E; T=(p+1)*b-a
          if D<=0 or T<=0: continue
          # choose physical decompositions W=l+aR,E=k+bR
          for R in range(1,12):
            l=W-a*R; k=E-b*R
            if l<1 or k<0: continue
            ok(D==b*l-a*k,'physical D identity')
            Z0=(p+1)*k-l
            if Z0>0:
              ok(k*l<E*W,'lower product descent')
            for e in range(1,R+1):
              Zg=T*e-D
              if Zg>0:
                ok(e*D<E*W,'root product descent')

# Contact-index arithmetic consistency on small candidates.
for m in range(2,9):
  for n in range(m+1,13):
    if gcd(m,n)!=1: continue
    for E in range(1,8):
      for W in range(1,12):
        for p in range(1,7):
          Z=(p+1)*E-W
          if Z<=0: continue
          for b in range(1,9):
            for D in range(1,p+1):
              if gcd(D,b)!=1: continue
              if b*Z==D*((m+n)*E-1):
                ok((m+n)*D < (p+1)*b, 'positive contact normal')

# H6 toric root has negative defect from exact labels.
for rho in range(2,9):
  for h in range(1,rho):
    p=rho-h-1
    for r0 in range(1,8):
      for s0 in range(0,r0):
        W=rho*r0-h*s0
        ok((p+1)*r0-W==h*(s0-r0),'toric defect identity')
        ok((p+1)*r0-W<0,'toric root not positive')

print(f'PASS: {checks} exact positive-defect checks')
