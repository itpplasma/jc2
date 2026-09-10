"""Exact automorphism controls; no search for Keller counterexamples."""
import argparse, json, time
import sympy as S
x,y,t=S.symbols('x y t')
def check(b,d,sign,shift):
 H=x+y**b+shift
 P=S.expand(H**2+y); Q=S.expand(H+sign*P**d)
 py=S.diff(P,y); qy=S.diff(Q,y)
 assert S.expand(S.diff(P,x)*qy-py*S.diff(Q,x))==-1
 assert S.rem(qy-S.diff(H,y),py,y)==0
 # Independent substitution oracle: recover source coordinates from target.
 u,v=S.symbols('u v'); hinv=v-sign*u**d; yinv=u-hinv**2
 xinv=hinv-yinv**b-shift
 # Full substitution is deliberately bounded; formal triangular inverse above is universal.
 if b*d<=8:
  assert S.expand(yinv.subs({u:P,v:Q}, simultaneous=True)-y)==0
  assert S.expand(xinv.subs({u:P,v:Q}, simultaneous=True)-x)==0
 # Critical resultant invariant, independently computed by Sylvester resultant.
 monic=S.Poly(py,y).monic().as_expr()
 r=S.resultant(monic,S.rem(qy,monic,y),y); r0=S.resultant(monic,S.diff(H,y),y)
 assert S.expand(r-r0)==0
 # Newton leading balance: y=C*t, x=t^{-(b-1)}.
 C=S.symbols('C'); e=b-1
 leading=S.expand(py.subs({x:t**(-e),y:C*t}, simultaneous=True)*t**0)
 assert S.expand(leading).coeff(t,0)==2*b*C**(b-1)+1
 return dict(b=b,d=d,sign=sign,shift=shift,p_support=len(S.Poly(P,x,y).terms()),q_support=len(S.Poly(Q,x,y).terms()),critical_resultant=str(r),ramification=e,P_pole=2*e,Q_pole=2*d*e,status='EXACT_AUTOMORPHISM_CONTROL')
def main():
 p=argparse.ArgumentParser();p.add_argument('--max-b',type=int,default=4);p.add_argument('--max-d',type=int,default=3);p.add_argument('--shard',type=int,default=0);p.add_argument('--shards',type=int,default=1);p.add_argument('--seconds',type=float,default=1500);p.add_argument('--output',required=True);a=p.parse_args();start=time.monotonic();out=[];pending=[]
 cases=[(b,d,s,h) for b in range(2,a.max_b+1) for d in range(1,a.max_d+1) for s in (-1,1) for h in (0,1,-1)]
 for i,c in enumerate(cases):
  if i%a.shards!=a.shard:continue
  if time.monotonic()-start>a.seconds:pending.append(i);continue
  out.append(dict(case_id=i,**check(*c)))
 result=dict(scope='Falsifiers of companion-pole determination from P-critical data; not JC2 counterexamples',cases=out,unresolved=pending,seconds=time.monotonic()-start,shard=a.shard,shards=a.shards)
 with open(a.output,'w') as f:json.dump(result,f,indent=2)
 print(json.dumps(dict(verified=len(out),unresolved=len(pending),seconds=result['seconds'])))
if __name__=='__main__':main()
