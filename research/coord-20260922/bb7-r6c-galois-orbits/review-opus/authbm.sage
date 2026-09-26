# Apply the reviewer's own Hurwitz action (group.sage) to oracle A's saved braids bm_Q2.sobj.
import pickle
bm=load("../bm_Q2.sobj")
words=[list(b.Tietze()) for b in bm]
print("author braids: n",len(words)," expsums",sorted(sum(1 if s>0 else -1 for s in w) for w in words))
pickle.dump((None,words,None),open("braids_authA.pkl","wb"))
