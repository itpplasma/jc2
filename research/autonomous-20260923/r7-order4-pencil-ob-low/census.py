from sage.all import *
import sys
src=sys.argv[1]; bound=int(sys.argv[2]); mode='certified' if src.startswith('certified') else 'numerical'
libgap.Read(src)
def ge(s): return libgap.eval('(function() '+s+' end)()')
code='''
gens:=GeneratorsOfGroup(F);;
wr:=w->AssocWordByLetterRep(FamilyObj(gens[1]),w);;
G:=F/List(rels,wr);;
gg:=GeneratorsOfGroup(G);;
wG:=w->MappedWord(wr(w),gens,gg);;
'''
ge(code)
if mode=='certified':ge('nodes:=Filtered(loc,l->Length(l[2])=2);; pairs:=List(nodes,l->List(l[4],wG));;')
else:ge('pairs:=List(loc{[3,4]},l->List(l[3],wG));;')
ge('Print("simplified=",SimplifiedFpGroup(G),"\\n");;')
ge('subs:=LowIndexSubgroupsFpGroup(G,%s);;'%bound)
ge('''
cnt:=List([1..%s],i->[0,0,0,0]);;
for U in subs do
 n:=Index(G,U); cnt[n][1]:=cnt[n][1]+1;
 h:=ActionHomomorphism(G,RightCosets(G,U),OnRight);
 pp:=List(pairs,l->List(l,g->Image(h,g)));
 ss:=List(pp,l->List(l,MovedPoints));
 if ForAny(ss,l->IsEmpty(l[1])) then continue; fi;
 cnt[n][2]:=cnt[n][2]+1;
 if ForAny(ss,l->not IsEmpty(Intersection(l[1],l[2]))) then continue;fi;
 cnt[n][3]:=cnt[n][3]+1;
 budget:=Sum(ss,l->Length(l[1]));
 if n-1>=budget then cnt[n][4]:=cnt[n][4]+1;fi;
 if cnt[n][3]=1 then Print("witness n=",n," generators=",List(gg,g->Image(h,g))," pairs=",pp," supports=",ss," budget=",budget,"\\n");fi;
od;
Print("counts [all,both,OB,Euler]=",cnt,"\\n");
'''%bound)
print('counts',libgap.eval('cnt'),flush=True)
