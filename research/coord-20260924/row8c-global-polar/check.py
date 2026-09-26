"""Exact completed-polynomial calibration; not a proof of source Euler topology."""
import json
import sympy as s
x,y,z,lam=s.symbols('x y z lam')
rows=[]
for d in (2,3,7):
    P=x+y**d; Q=y
    assert s.det(s.Matrix([[s.diff(P,x),s.diff(P,y)],[s.diff(Q,x),s.diff(Q,y)]]))==1
    # Independent inverse yields the COMPLETE generic P fibre.
    xp=lam-z**d; yp=z
    assert s.expand(P.subs({x:xp,y:yp},simultaneous=True))==lam
    tp=s.expand(xp*yp)
    rp=int(s.degree(tp,z)); qp=int(s.degree(yp,z))
    # Likewise the COMPLETE generic Q fibre.
    xq=z-lam**d; yq=lam
    tq=s.expand(xq*yq)
    rq=int(s.degree(tq,z))
    assert rp==d+1 and qp==1 and rq==1
    rows.append({'d':d,'mu':1,'R_P':rp,'R_Q':rq,'polar_surplus_P':rp-qp})
# Exact arithmetic consumers, separately from the behavioural calibrations.
old_mu_floor=1+sum([3,3,2,3])
assert old_mu_floor==12 and old_mu_floor>9
assert old_mu_floor+2==14
minimal_negative_width=1+3+3+1+2+2
assert minimal_negative_width==12
index_three_negative_width=1+3+3+1+3+2
assert index_three_negative_width==13
print(json.dumps({'polynomial_automorphism_calibrations':rows,'old_ledger':{'mu_min':old_mu_floor,'R_P':9,'required_W_P':14,'stated_W_P':11},'split_width_floors':{'any_ramified_negative':minimal_negative_width,'index_three_negative':index_three_negative_width}},indent=2))
