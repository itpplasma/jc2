# Reviewer extension (single engine, evidence only): same oracle, n = 3 mod 6 up to 201.
import importlib.util,sys,io,contextlib
spec=importlib.util.spec_from_file_location("o","cover_chain_oracle.py"); o=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(o)
bad=[]
for n in range(57,202,6):
    R=o.reps(4,n,o.three)
    res={o.h1(4,pa,pb,o.alt(n,'a','b'),o.alt(n,'b','a')) for pa,pb in R}
    if res!={((2*n//3,),0)}: bad.append((n,res))
print("n=57..201 step 6: all reps give H1 = Z/(2n/3), free rank 0:", not bad, bad)
