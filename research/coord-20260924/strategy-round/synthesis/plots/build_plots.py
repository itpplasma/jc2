#!/usr/bin/env python3
"""Reproduce pinned evidence plots. No random, interpolated, or simulated data."""
from pathlib import Path
import csv, hashlib, json, math, shutil
from collections import Counter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.colors import ListedColormap, BoundaryNorm
import numpy as np
from PIL import Image
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
SRC = HERE / 'sources'
SRC.mkdir(exist_ok=True)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'svg.fonttype': 'none'})
COLORS = ['#0072B2', '#E69F00', '#FFFFFF', '#56B4E9', '#CC79A7', '#000000', '#999999']
GROUPS = ['Reviewed scope', 'Author / pending', 'Open / blocked', 'Exact finite evidence',
          'Conditional / repair', 'Refuted implication', 'Other (see raw status)']

def pin(rel):
    p = ROOT / rel
    out = SRC / rel.replace('/', '__')
    if not out.exists():
        shutil.copyfile(p, out)
    return {'path': rel, 'snapshot': str(out.relative_to(HERE)),
            'sha256': hashlib.sha256(out.read_bytes()).hexdigest()}

def save(fig, stem, dpi=280):
    fig.savefig(HERE / f'{stem}.png', dpi=dpi, bbox_inches='tight')
    fig.savefig(HERE / f'{stem}.svg', bbox_inches='tight')
    im = Image.open(HERE / f'{stem}.png')
    im.convert('L').save(HERE / f'{stem}-grayscale.png')
    im.thumbnail((2000, 2000))
    im.save(HERE / f'{stem}-preview.png')
    plt.close(fig)

def group(status):
    if status in ('INDEPENDENT-PASS-WITH-SCOPE','INDEPENDENT-PASS','QUOTED-CHECKED'):
        return 0
    if status.startswith('AUTHOR-PROOF'):
        return 1
    if status.startswith(('OPEN','BLOCKED')):
        return 2
    if status.startswith(('EXACT','NEGATIVE-CONTROL')):
        return 3
    if status.startswith('REFUTED'):
        return 5
    if any(t in status for t in ['CONDITIONAL','REPAIR']):
        return 4
    return 6

pins = [pin('docs/proof-graph.yaml'),
        pin('research/coord-20260924/strategy-round/source-index.md'),
        pin('research/coord-20260924/strategy-execution/T01/result.md'),
        pin('research/coord-20260924/strategy-execution/T03/result.md'),
        pin('research/coord-20260924/strategy-execution/T05/result.md'),
        pin('docs/full-normalization-ruling.md'),
        pin('research/connector-20260924/marked-shear-normal-form/proof.md'),
        pin('research/coord-20260924/row8c-width-orbit/review-luna-low/review.md'),
        pin('research/coord-20260924/strategy-execution/T06/oracle.py'),
        pin('research/coord-20260924/strategy-execution/T06/result.md'),
        pin('research/coord-20260924/marked-shear-normal-form/review-luna-max/review.md'),
        pin('research/coord-20260924/marked-shear-normal-form/review-luna-max/check_review.out'),
        pin('research/coord-20260924/strategy-execution/T02/result.md'),
        pin('research/coord-20260924/strategy-execution/T02/review-luna-low/review.md'),
        pin('research/coord-20260924/strategy-execution/T04/review-luna-low/review.md'),
        pin('research/coord-20260924/strategy-execution/T05/review-luna-low/review.md')]
graph = yaml.safe_load((HERE / pins[0]['snapshot']).read_text())
nodes = sorted(graph['nodes'], key=lambda n: (n.get('lane','UNSET'), n['id']))
index = {n['id']: i for i,n in enumerate(nodes)}
N = len(nodes)
edges, outside = [], []
for n in nodes:
    for dep in n.get('depends_on', []):
        (edges if dep in index else outside).append((n['id'], dep))
with (HERE/'node-index.csv').open('w') as f:
    w=csv.writer(f); w.writerow(['index','id','lane','raw_status','display_group'])
    for i,n in enumerate(nodes):
        w.writerow([i,n['id'],n.get('lane','UNSET'),n.get('status','UNSET'),GROUPS[group(n.get('status','UNSET'))]])
with (HERE/'dependencies.csv').open('w') as f:
    w=csv.writer(f); w.writerow(['dependent','dependency','dependency_in_snapshot'])
    w.writerows((a,b,1) for a,b in edges); w.writerows((a,b,0) for a,b in outside)

fig = plt.figure(figsize=(24,23))
gs=fig.add_gridspec(2,2,width_ratios=[2.2,36],height_ratios=[2.2,36],hspace=.025,wspace=.025)
ax=fig.add_subplot(gs[1,1]); top=fig.add_subplot(gs[0,1]); left=fig.add_subplot(gs[1,0])
state=np.array([group(n.get('status','UNSET')) for n in nodes])
cmap=ListedColormap(COLORS); norm=BoundaryNorm(np.arange(-.5,7.5),7)
# Position in seven explicitly numbered tracks makes status readable without colour.
tracks=np.ones((7,N,3))
for i,s in enumerate(state):tracks[s,i,:]=matplotlib.colors.to_rgb(COLORS[s] if s!=2 else '#444444')
top.imshow(tracks,aspect='auto',extent=[-.5,N-.5,6.5,-.5]);top.set_xticks([]);top.set_yticks(range(7),range(7));top.tick_params(length=0,labelsize=8)
left.imshow(tracks.transpose(1,0,2),aspect='auto',extent=[-.5,6.5,N-.5,-.5]);left.set_yticks([]);left.set_xticks(range(7),range(7));left.tick_params(length=0,labelsize=8)
ax.scatter([index[b] for a,b in edges],[index[a] for a,b in edges],s=4,c='#333333',marker='s',linewidths=0)
ax.set(xlim=(-.5,N-.5),ylim=(N-.5,-.5),xlabel='Dependency node index (lane, then ID order; no metric distance)',
       ylabel='Dependent node index (same ordering)')
starts=[i for i,n in enumerate(nodes) if i==0 or n.get('lane','UNSET')!=nodes[i-1].get('lane','UNSET')]
for s in starts:
    ax.axhline(s-.5,color='#bbbbbb',lw=.25);ax.axvline(s-.5,color='#bbbbbb',lw=.25)
for s,e in zip(starts,starts[1:]+[N]):
    if e-s>=25:
        ax.text(N+5,(s+e-1)/2,nodes[s].get('lane','UNSET'),fontsize=8,va='center')
ax.set_xticks(np.arange(0,N,50));ax.set_yticks(np.arange(0,N,50));ax.tick_params(labelsize=8)
ax.set_ylabel('');ax.tick_params(labelleft=False)
left.set_yticks(np.arange(0,N,50));left.tick_params(axis='y',labelsize=8)
left.set_ylabel('Dependent node index (same lane / ID ordering)',labelpad=10)
counts=Counter(state)
legend=[Patch(facecolor=COLORS[i],edgecolor='black',label=f'{i}: {GROUPS[i]} ({counts[i]})') for i in range(7)]
fig.legend(handles=legend,loc='lower center',ncol=3,fontsize=10,bbox_to_anchor=(.5,.01))
fig.suptitle(f'Full recorded proof graph: {N} nodes, {len(edges)} internal dependencies\n'
             'A dark cell records a dependency. Status bands describe records, not proof closure or progress.',fontsize=19,y=.975)
fig.text(.12,.085,f'{len(outside)} dependency references have no matching node and are listed in dependencies.csv. '
         f'All {N:,} labels/raw statuses are searchable in node-index.csv; SVG supports zoom.',fontsize=10)
fig.subplots_adjust(bottom=.16,top=.90,left=.08,right=.93)
save(fig,'01-full-proof-dependencies',300)

roots=['C_20260922_KALIMAN_GENUS_DROP_EXCLUSION','C_20260920_UNIVERSAL_SOURCE_LABELLED_INCOMPATIBILITY',
       'F_20260922_DANIELEWSKI_BRACKET_ONE_PRODUCER','A_20260922_W16_SOURCE_ADMISSION_AND_DEGREE_COVERAGE']
fig,axs=plt.subplots(2,2,figsize=(27,17))
for ax,root in zip(axs.flat,roots):
    n=nodes[index[root]]; children=[nodes[index[k]] for k in n.get('depends_on',[])];ax.axis('off')
    ax.set_title(root+'\nRecorded root status: '+n['status'],fontsize=11,pad=20)
    body=[[c['id'],c['status']] for c in children]
    tab=ax.table(cellText=body,colLabels=['Direct dependency (full ID)','Recorded evidence status'],cellLoc='left',
                 colWidths=[.70,.30],loc='upper center')
    tab.auto_set_font_size(False);tab.set_fontsize(8);tab.scale(1,2.6)
    for row,c in enumerate(children,1):
        tab[(row,1)].set_facecolor(COLORS[group(c['status'])]);
        if group(c['status']) in (0,5):tab[(row,1)].get_text().set_color('white')
fig.suptitle('Four recorded frontier slices: explicit dependency labels and raw evidence statuses\n'
             'Graph records alone do not establish applicability or dependency closure. New execution packets are outside this frozen graph.',fontsize=18)
fig.subplots_adjust(top=.90,hspace=.32,wspace=.08,bottom=.04)
save(fig,'04-frontier-dependency-detail',240)

# Qualitative source relations, manually extracted; exact row-level citations travel with the data.
columns=['S04','S05','S06','S07','S08','S09','S10','S11','S12','S13','S14','S15','S16','S17','S18','S19','S20','UFC','NF','T01','T03','T05']
rows=[
 ('Whole-source admission',{'S04':'H','S05':'I','S06':'H','S07':'G','S08':'G','S10':'G','UFC':'I','T03':'H'}),
 ('Simultaneous marked caps',{'S05':'I','S07':'G','S14':'G','UFC':'G'}),
 ('Noncoprime degree carrier',{'S08':'G','S10':'G','S13':'C','T03':'H'}),
 ('R4 rational four poles',{'S05':'I','S11':'C','S12':'I','T01':'?','UFC':'G'}),
 ('R4 elliptic two poles',{'S05':'I','S06':'H','S12':'I','UFC':'G'}),
 ('Unequal / repeated end union',{'S07':'G','S09':'C','S10':'C','S19':'H'}),
 ('Quartic profile admission',{'S08':'G','S10':'I','T05':'C','T03':'H'}),
 ('Coincident target images',{'S14':'I','S15':'I','S07':'G','S10':'G'}),
 ('Full marked source orbit',{'S14':'I','S16':'G','S17':'H','S18':'I','NF':'I'}),
 ('All-prime signed polar data',{'S14':'I','S15':'I','S16':'I','S17':'H','S20':'H','UFC':'G'}),
 ('Actual based Q54 fibre',{'S14':'G','S19':'H','S20':'H'}),
 ('Singular normalizer gluing',{'S04':'H','S05':'I','UFC':'I','S06':'G'}),
 ('Global genus-drop producer',{'S04':'H','S05':'I','S06':'H','S12':'G'}),
 ('Residual R6 source carrier',{'S13':'C','S19':'G','S20':'H','UFC':'G'})]
meaning={'I':'Reviewed structural input','C':'Reviewed narrower consumer','H':'Adverse / limiting control',
         'G':'Unproved interface to this row','?':'New unreviewed checkpoint'}
palette={'I':'#0072B2','C':'#56B4E9','H':'#D55E00','G':'#ffffff','?':'#E69F00'}
with (HERE/'blocker-source-relations.csv').open('w') as f:
    w=csv.writer(f);w.writerow(['blocker','source','relation','meaning'])
    for label,rels in rows:
        for c,r in rels.items():w.writerow([label,c,r,meaning[r]])
fig,ax=plt.subplots(figsize=(23,12))
ax.set(xlim=(-.5,len(columns)-.5),ylim=(len(rows)-.5,-.5))
for y,(label,rels) in enumerate(rows):
    for x,c in enumerate(columns):
        r=rels.get(c)
        ax.add_patch(plt.Rectangle((x-.5,y-.5),1,1,facecolor=palette[r] if r else '#f3f3f3',edgecolor='#bbbbbb',lw=.5))
        if r:ax.text(x,y,r,ha='center',va='center',fontsize=14,color='white' if r in ('I','H') else 'black',fontweight='bold')
ax.set_xticks(range(len(columns)),columns);ax.xaxis.tick_top();ax.set_yticks(range(len(rows)),[r[0] for r in rows])
ax.tick_params(length=0,labelsize=11)
ax.set_title('Blockers × pinned evidence: most consumers need an additional source interface\n'
             'Curated scope relations, not a score. Blank = no relation encoded, not evidence of absence.',pad=38,fontsize=17)
fig.legend(handles=[Patch(facecolor=palette[r],edgecolor='black',label=f'{r}: {meaning[r]}') for r in meaning],
           loc='lower center',ncol=3,bbox_to_anchor=(.55,.002))
fig.subplots_adjust(left=.24,bottom=.11)
save(fig,'02-blocker-evidence-controls')

# Exhaust all positive ORDERED compositions of 11 into four pole orders.
compositions=[(a,b,c,11-a-b-c) for a in range(1,9) for b in range(1,9) for c in range(1,9) if 11-a-b-c>=1]
assert len(compositions)==math.comb(10,3)==120
assert all(2*4+5-sum(m+1 for m in row)==-2 for row in compositions)
strata=[('d=0, constant off {0,1,∞}',0,5),('d=1, ∞ off boundary',3,2),
        ('d=1, ∞ over boundary',2,3),('d=2, e∞=1',5,0),('d=2, e∞=2',4,1)]
with (HERE/'r4-pole-compositions.csv').open('w') as f:
    w=csv.writer(f);w.writerow(['m1','m2','m3','m4','degree_W','degree_M','critical_zero_degree','divisor_degree'])
    for a,b,c,d in compositions:w.writerow([a,b,c,d,21-d,8-d,13,-2])
with (HERE/'r4-crossratio-strata.csv').open('w') as f:
    w=csv.writer(f);w.writerow(['stratum','finite_balanced_fibres','remaining_node_occurrences']);w.writerows(strata)
fig=plt.figure(figsize=(21,17));gs=fig.add_gridspec(3,4,height_ratios=[1,1,1.0],hspace=.4,wspace=.35)
for c in range(1,9):
    ax=fig.add_subplot(gs[(c-1)//4,(c-1)%4]);pts=[x for x in compositions if x[2]==c]
    sc=ax.scatter([x[0] for x in pts],[x[1] for x in pts],c=[x[3] for x in pts],cmap='cividis',vmin=1,vmax=8,s=440,marker='s')
    for a,b,_,d in pts:ax.text(a,b,str(d),ha='center',va='center',color='white' if d<4 else 'black',fontsize=12)
    ax.set(xlim=(.5,8.5),ylim=(.5,8.5),xticks=range(1,9),yticks=range(1,9),xlabel='m1 (pole order)',ylabel='m2 (pole order)',title=f'm3={c}; each label is m4')
    ax.grid(alpha=.18);ax.set_aspect('equal')
ax=fig.add_subplot(gs[2,:]);ys=np.arange(5)
ax.barh(ys,[x[1] for x in strata],color='#0072B2',label='Balanced finite fibres')
ax.barh(ys,[x[2] for x in strata],left=[x[1] for x in strata],color='#E69F00',hatch='///',label='Remaining node occurrences')
for y,(_,b,t) in enumerate(strata):
    if b:ax.text(b/2,y,str(b),ha='center',va='center',color='white')
    if t:ax.text(b+t/2,y,str(t),ha='center',va='center')
ax.set(yticks=ys,yticklabels=[x[0] for x in strata],xlim=(0,5.2),xticks=range(6),xlabel='Count, out of five node occurrences; no source realizability asserted')
ax.invert_yaxis();ax.legend(loc='upper center',bbox_to_anchor=(.5,-.21),ncol=2)
fig.suptitle('R4 rational branch: all 120 labelled pole compositions and exact cross-ratio strata\n'
             'S12 reviewed coverage + T01 unreviewed equation checkpoint; coefficient valuation bounds remain OPEN.',fontsize=18,y=.975)
fig.subplots_adjust(bottom=.12)
save(fig,'03-r4-strata-and-poles',300)

# Actual symbolic output from the repository oracle, replayed unchanged under timeout 120.
cas=json.loads((SRC/'T06-oracle-replay.out').read_text())
fig,axs=plt.subplots(1,3,figsize=(24,8))
n=[p['N'] for p in cas['high_shears']]
for key,col,marker,label in [('E_s_difference_order','#0072B2','o','E: order(s′−s)'),
                           ('M_w_difference_orders','#D55E00','x','M0/M1: order(w′−w)')]:
    values=[p[key] if key=='E_s_difference_order' else p[key][0] for p in cas['high_shears']]
    axs[0].scatter(n,values,c=col,marker=marker,s=120,label=label)
    for x,y in zip(n,values):axs[0].annotate(str(y),(x,y),xytext=(6,7),textcoords='offset points')
axs[0].set(xlabel='Executed shear exponent N (integer)',ylabel='Exact t-adic order (integer)',
           xticks=n,title='Literal chart substitution, m=2\nOnly executed N values are plotted')
axs[0].legend(loc='upper left');axs[0].grid(alpha=.2)
before=cas['support_only_capacity_control']['before'];after=cas['support_only_capacity_control']['after']
for ax,key,title in [(axs[1],'width','Entire support width'),(axs[2],'capacity','Capacity changes')]:
    val=[p['n_plus']-p['n_minus'] if key=='width' else p[key] for p in [before,after]]
    bars=ax.bar(['Before','After x→x+y⁶'],val,color=['#0072B2','#E69F00'],edgecolor='black')
    bars[1].set_hatch('///')
    for i,v in enumerate(val):ax.text(i,v+.03*max(1,max(val)),str(v),ha='center')
    ax.set(ylabel=key+' (integer)',title=title+'\nSupport-only polynomial x²y⁴+y',ylim=(0,max(val)*1.2+.15))
fig.suptitle('Actual exact-CAS calibrations: high-tail jets and a support-capacity control\n'
             'Finite replay; neither polynomial control is asserted to be a split Keller source. No interpolation or stabilizer claim.',fontsize=16)
fig.subplots_adjust(top=.80,wspace=.28,bottom=.15)
save(fig,'05-exact-cas-calibrations',280)

# Reviewed T02 one-fibre counts; this is paper arithmetic, separately labelled from CAS.
t02={'elliptic_degree':10,'tail_degree':1,'E_ramification_units':8,'ordinary_Eprime_units':3,
     'elliptic_pole_units':9,'node_dualizing_zero_units':2,'generic_dv_pole_orders':[11,2],
     'relative_dualizing_multidegree_tail':[1,-1],'relative_dualizing_multidegree_cycle':[0,0]}
(HERE/'t02-component-counts.json').write_text(json.dumps(t02,indent=2)+'\n')
assert 8+3+9==2*10 and 8+3+2==11+2
fig,axs=plt.subplots(1,3,figsize=(24,8))
axs[0].bar(['E marks','ordinary E′','order-10 pole'],[8,3,9],color=['#0072B2','#E69F00','#999999'],edgecolor='black')
for x,y in enumerate([8,3,9]):axs[0].text(x,y+.2,str(y),ha='center')
axs[0].set(ylabel='Ramification units',title='Degree-10 elliptic component\n8+3+9=20=2×10',ylim=(0,10.5))
x=np.arange(2);width=.32
for offset,data,label,col,hatch in [(-width/2,[1,-1],'Genus-one + rational tail','#0072B2',''),
                                  (width/2,[0,0],'Two rational components','#E69F00','///')]:
    axs[1].bar(x+offset,data,width,label=label,color=col,hatch=hatch,edgecolor='black')
    for xp,y in zip(x+offset,data):axs[1].text(xp,y+(.08 if y>=0 else -.16),str(y),ha='center')
axs[1].axhline(0,color='black',lw=.8);axs[1].set(xticks=x,xticklabels=['Component 1','Component 2'],
    ylabel='Relative dualizing degree (integer)',title='The tail permits a Hodge zero\nA nonvanishing assumption discards it',ylim=(-1.45,1.5))
axs[1].legend(loc='lower center',bbox_to_anchor=(.5,-.27),fontsize=9)
axs[2].bar(['Finite zeros','Poles'],[13,13],color=['#0072B2','#E69F00'],edgecolor='black')
axs[2].text(0,6.5,'8 E + 3 E′ + 2 node',ha='center',rotation=90,color='white')
axs[2].text(1,6.5,'11 + 2',ha='center',color='black');axs[2].set(ylabel='Units in the relative dv ledger',
    title='Balanced degree-eleven ledger\nPole vector (10,1); no source lifting implied',ylim=(0,15))
fig.suptitle('T02: reviewed componentwise marked-fibre arithmetic, not a family or Keller source\n'
             'Exact integers transcribed from the frozen proof and independent review; no numerical fit or synthetic samples.',fontsize=16)
fig.subplots_adjust(top=.80,wspace=.28,bottom=.20)
save(fig,'06-t02-hodge-and-ramification',280)

summary={'graph_nodes':N,'internal_edges':len(edges),'external_refs':len(outside),
         'raw_status_counts':dict(Counter(n.get('status','UNSET') for n in nodes)),
         'r4_ordered_compositions':len(compositions),'r4_composition_count_oracle':'C(10,3)=120',
         'pins':pins,'no_random_or_simulated_data':True}
(HERE/'plot-inputs.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({k:summary[k] for k in ['graph_nodes','internal_edges','external_refs','r4_ordered_compositions']}))
