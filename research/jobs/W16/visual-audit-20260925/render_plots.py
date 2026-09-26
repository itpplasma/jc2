#!/usr/bin/env python3
"""Standalone plots from frozen extracted tables. No solver or network access."""
import argparse
import collections
import csv
import hashlib
import json
import platform
import textwrap
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb, ListedColormap, BoundaryNorm
from matplotlib.lines import Line2D
import numpy as np

HERE=Path(__file__).resolve().parent; DATA=HERE/'data'; OUT=HERE/'figures'
PALETTE={'blue':'#0072B2','orange':'#E69F00','purple':'#CC79A7','sky':'#56B4E9','gray':'#777777','black':'#111111'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,
    'axes.spines.right':False,'savefig.facecolor':'white','axes.titlelocation':'left'})

def j(name):return json.loads((DATA/name).read_text())
def rows(name):return list(csv.DictReader((DATA/name).open()))
def color(name,gray):
    rgb=to_rgb(PALETTE.get(name,name))
    if gray:
        y=sum(a*b for a,b in zip(rgb,[.2126,.7152,.0722]));return (y,y,y)
    return rgb
def foot(fig,text):fig.text(.025,.012,text,fontsize=9,color='#333333',va='bottom')
def wrap(s,width=48):return textwrap.fill(s,width,break_long_words=False,break_on_hyphens=False)

def proof_matrix(gray=False):
    ns=j('graph-nodes.json');edges=rows('graph-edges.csv')
    def key(n):
        k=n['kind'];status=n.get('status','')
        return (0 if k=='claim' and status=='OPEN' else {'route':1,'operator':2,'unknown-gate':3,'claim':4,'external-reference':5}[k],n['id'])
    ns=sorted(ns,key=key);idx={n['id']:i for i,n in enumerate(ns)};N=len(ns)
    fig,ax=plt.subplots(figsize=(29,29));fig.subplots_adjust(left=.33,right=.98,top=.92,bottom=.06)
    styles={'requires':('blue','s','Boolean requirement'),'candidate':('orange','^','Candidate route (not a proved implication)'),
        'evidence':('purple','o','Evidence reference (not a requirement)'),'relevance':('gray','x','Research relevance only')}
    for kind,(c,marker,label) in styles.items():
        selected=[e for e in edges if e['type']==kind]
        ax.scatter([idx[e['target']] for e in selected],[idx[e['source']] for e in selected],s=14 if kind=='evidence' else 26,
            marker=marker,facecolors='none' if kind=='evidence' else color(c,gray),edgecolors=color(c,gray),linewidths=.8,label=label)
    label=[]
    for i,n in enumerate(ns):
        state=n.get('status','');tag='O' if state=='OPEN' else 'S' if 'PASS' in state else '?' if n['kind']=='unknown-gate' else n['kind'][0].upper()
        label.append(f"{i:03d} [{tag}] {n['id']}")
    ax.set_yticks(range(N),label,fontsize=5.6)
    ax.set_xticks(range(0,N,5),[f'{x:03d}' for x in range(0,N,5)],fontsize=7,rotation=90)
    ax.set(xlim=(-1,N),ylim=(N,-1),xlabel='Referenced node index (same order as rows); nominal index, not a quantitative axis',ylabel='')
    ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True)
    last=None
    for i,n in enumerate(ns):
        grp=key(n)[0]
        if grp!=last:ax.axhline(i-.5,color='#aaaaaa',lw=.7);ax.axvline(i-.5,color='#aaaaaa',lw=.7);last=grp
    fig.suptitle('Declared proof structure and scoped evidence',x=.025,y=.985,ha='left',fontsize=27)
    fig.text(.025,.96,f'{sum(n["kind"]=="claim" for n in ns)} live claims; {N} displayed objects; {len(edges)} typed relations. Row points to its referenced column.',fontsize=14)
    ax.legend(loc='lower left',bbox_to_anchor=(-.47,1.012),ncol=2,frameon=False,fontsize=11)
    foot(fig,'Frozen 7e1db32b. O = OPEN; S = independently reviewed scoped record. Operators and unknown gates preserve the stored AND/OR expressions.\nEvidence references and candidate routes are never promoted to logical requirements. Full identifiers/statements: data/graph-nodes.json; every plotted edge: graph-edges.csv.')
    return fig,320

def expr(e):
    if isinstance(e,str):return e
    if 'unknown' in e:return 'UNKNOWN: '+e['unknown']
    return next(iter(e)).upper()+' ['+'; '.join(expr(x) for x in next(iter(e.values())))+']'

def companion(gray=False):
    g=j('current-graph.json');rr=j('routes.json')
    fig=plt.figure(figsize=(19,12));gs=fig.add_gridspec(1,2,width_ratios=[1.48,1],left=.035,right=.985,top=.88,bottom=.1,wspace=.12)
    ax=fig.add_subplot(gs[0]);ax.axis('off')
    yy=np.linspace(.96,.05,len(rr));lineheight=.093
    for y,(name,r) in zip(yy,rr.items()):
        ax.text(0,y,name,weight='bold',fontsize=10,color=color('blue',gray),va='top')
        ax.text(.27,y,wrap(expr(r['requires']),70),fontsize=9,va='top')
        ax.text(0,y-.031,wrap(r['scope'],32),fontsize=7.6,va='top',color='#555555')
        ax.axhline(y+.009,color='#dddddd',lw=.6)
    ax.set_title('Candidate routes and exact first requirements',fontsize=15,pad=20)
    selected=['JC2_RESOLUTION','INVERSE_THEOREM','W16_INTEGRALITY','W16_SCOPE_ASSEMBLY','UFC_SIGN','UFC_CONSUMPTION','COVERING_SOURCE_COVERAGE','COVERING_CASE_ASSEMBLY','NORMALIZER_DIVISOR_BRIDGE','ROW8C_GEOM_CONSUMPTION']
    history=rows('node-history.csv');snap=j('history-counts.json');N=len(snap)
    ax=fig.add_subplot(gs[1]);lookup={(r['id'],int(r['snapshot'])):r['status'] for r in history}
    for i,name in enumerate(selected):
        for k in range(N):
            status=lookup.get((name,k),'ABSENT')
            ax.scatter(k,i,marker='o' if status=='OPEN' else 's',facecolors='white' if status=='OPEN' else color('purple',gray),edgecolors=color('orange' if status=='OPEN' else 'purple',gray),s=25)
        ax.text(N+.15,i,lookup.get((name,N-1),'ABSENT'),va='center',fontsize=8)
    ax.set_yticks(range(len(selected)),[s.replace('_',' ') for s in selected],fontsize=8)
    ax.set_xticks([0,N-1],[snap[0]['commit'][:8],snap[-1]['commit'][:8]],fontsize=9)
    ax.set(xlim=(-.8,N+3.9),ylim=(len(selected)-.3,-.7),xlabel='Categorical commit snapshots (24 recorded states)')
    ax.set_title('Named consumers remain open',fontsize=15,pad=20);ax.grid(axis='x',alpha=.18)
    fig.suptitle('Scoped results do not discharge the stored source obligations',x=.035,ha='left',fontsize=23,y=.97)
    fig.text(.035,.925,'Universal coverage is a separate obligation; row-8c and G14 retain their stated sector limits.',fontsize=12)
    foot(fig,'Left: route expressions copied from the graph, not asserted complete proofs. Right: raw OPEN status at each commit; no progress or difficulty score.\nThe fresh q>1 character-only no-go is a separately frozen worktree result. It does not alter the full coefficient-system status.')
    return fig,220

def history_plot(gray=False):
    hs=j('history-counts.json');N=len(hs);x=np.arange(N)
    fig=plt.figure(figsize=(21,20));gs=fig.add_gridspec(3,1,height_ratios=[1,1,2.7],left=.27,right=.98,top=.91,bottom=.065,hspace=.42)
    ax=fig.add_subplot(gs[0])
    series=[('graph records','blue',[h['graph_records'] for h in hs],'s','-'),('W16 scoped PASS records','purple',[h['w16_reviewed'] for h in hs],'o','--'),('all OPEN records','orange',[h['graph_status_counts'].get('OPEN',0) for h in hs],'^',':')]
    for label,c,y,m,ls in series:ax.plot(x,y,color=color(c,gray),marker=m,ls=ls,lw=1.6,ms=4,label=label)
    ax.set(ylabel='Count of graph records',title='Recorded graph size and literal status labels',ylim=(0,None));ax.legend(ncol=3,frameon=False);ax.grid(axis='y',alpha=.2)
    ax=fig.add_subplot(gs[1]);bottom=np.zeros(N)
    for state,c,hatch in [('open','blue',''),('narrowed','orange','//'),('done','purple','..'),('blocked','gray','xx'),('retired','sky','\\\\')]:
        v=np.array([h['w16_queue_states'].get(state,0) for h in hs]);ax.bar(x,v,bottom=bottom,color=color(c,gray),edgecolor='white',label=state,hatch=hatch,width=.8);bottom+=v
    ax.set(ylabel='W16 queue records',title='Queue states are scheduling data');ax.legend(ncol=5,frameon=False,loc='upper left');ax.grid(axis='y',alpha=.15)
    hist=rows('node-history.csv');ids=sorted({r['id'] for r in hist if r['id'].startswith('W16_')})
    lookup={(r['id'],int(r['snapshot'])):r['status'] for r in hist};ax=fig.add_subplot(gs[2])
    for i,name in enumerate(ids):
        for k in range(N):
            status=lookup.get((name,k))
            if not status:continue
            isopen=status=='OPEN'
            ax.scatter(k,i,marker='o' if isopen else 's',facecolors='white' if isopen else color('purple',gray),edgecolors=color('orange' if isopen else 'purple',gray),s=32)
    ax.set_yticks(range(len(ids)),ids,fontsize=7)
    ax.set(ylim=(len(ids)-.2,-1),title='W16 record presence and status at every snapshot',xlabel='Commit order; spacing is categorical (not elapsed time)')
    for a in fig.axes:
        a.set_xlim(-.7,N-.3);a.set_xticks(x,[h['commit'][:8] for h in hs],rotation=90,fontsize=7)
    fig.suptitle('History: scoped records accumulate while universal parents stay open',x=.025,ha='left',fontsize=23,y=.973)
    fig.text(.025,.94,'24 first-parent graph/queue-changing commits ending 7e1db32b. Filled square = scoped PASS; open circle = OPEN; blank = absent.',fontsize=11)
    foot(fig,'Counts describe the saved registry. Addition time is graph integration time, not discovery time. Content edits and removed nodes remain in data/graph-changes.csv.\nNo smoothing, interpolation, success fraction, or synthetic progress score is used. Every plotted state has a raw committed YAML snapshot.')
    return fig,300

def cas_plot(gray=False):
    pres=rows('cas-presentations.csv');runs=rows('cas-runs.csv')
    fig,(ax,bx)=plt.subplots(1,2,figsize=(20,10),gridspec_kw={'width_ratios':[1,1.5]})
    fig.subplots_adjust(left=.06,right=.98,top=.84,bottom=.14,wspace=.45)
    for sys,c,marker in [('saturated','blue','s'),('unsaturated','orange','o')]:
        rr=[r for r in pres if r['system']==sys];xx=[int(r['variables']) for r in rr];yy=[int(r['generators']) for r in rr]
        ax.plot(xx,yy,color=color(c,gray),marker=marker,ms=8,label=sys,ls='-' if sys=='saturated' else '--')
        for k,(v,g) in enumerate(zip(xx,yy)):
            offset={51:(-28,17),53:(8,-6)}.get(v,(7,10 if sys=='saturated' else -19))
            ax.annotate(f'{v}/{g}',(v,g),xytext=offset,textcoords='offset points',fontsize=10)
    ax.set(xlabel='Number of variables',ylabel='Number of generators',title='Recorded carriers for one fixed profile',xlim=(46,83),ylim=(155,320))
    ax.legend(frameon=False,loc='upper left');ax.grid(alpha=.2)
    labs=[]
    for i,r in enumerate(runs):
        cap=float(r['cap_seconds']);observ=float(r['observed_seconds']) if r['observed_seconds'] else None
        c='blue' if r['engine']=='Singular' else 'orange'
        bx.plot([0,cap],[i,i],color=color(c,gray),lw=2,ls='--')
        bx.scatter(cap,i,marker='>',s=65,color=color(c,gray))
        if observ is not None:bx.scatter(observ,i,marker='s',s=40,facecolor='white',edgecolor=color('black',gray));bx.text(observ+2,i,'127 s observed',va='center',fontsize=9)
        else:bx.text(cap+2,i,'120 s cap; no verdict',va='center',fontsize=9)
        alg='F4' if r['engine']=='Maple' else 'slimgb' if 'slimgb' in r['algorithm'] else 'modStd lp' if ', lp' in r['algorithm'] else 'modStd dp'
        labs.append(f"{i+1:02d} {r['engine']} {alg}\n{r['system']}: {r['variables']} vars / {r['generators']} rows")
    bx.set_yticks(range(len(runs)),labs,fontsize=8.5);bx.set(ylim=(len(runs)-.3,-.7),xlim=(0,163),xlabel='Recorded cap or observed termination time (seconds)',title='Ten recorded attempts; no ideal verdict')
    bx.axvline(120,color='#888888',lw=.7);bx.grid(axis='x',alpha=.2)
    fig.suptitle('W16 exact algebra: smaller presentations, still unanswered membership',x=.03,ha='left',fontsize=22,y=.96)
    fig.text(.03,.90,'Fixed d=2, R=s³(s−1), h=2, k=3, δ=3. Characteristic zero; carriers have the recorded equivalence or power-transfer scope.',fontsize=11)
    foot(fig,'Time caps are censored records, not measured solve times; the 127 s slimgb termination exceeded its intended cap.\nThe unsaturated 50/177 carrier is a nilpotent quotient. Its exponent-11 transfer requires a new power-membership certificate; none appears in these run records.')
    return fig,250

def support_plot(gray=False):
    d=j('equation-support.json');mat=np.array(d['maximum_exponents']);N=len(mat);vs=d['variables']
    fig=plt.figure(figsize=(23,27));gs=fig.add_gridspec(1,3,width_ratios=[6,.8,.9],left=.08,right=.96,top=.93,bottom=.06,wspace=.08)
    ax=fig.add_subplot(gs[0]);highest=int(mat.max())
    colors=[(v,v,v) for v in np.linspace(.18,.78,highest)] if gray else plt.get_cmap('cividis')(np.linspace(0,1,highest))
    cmap=ListedColormap(colors);cmap.set_bad('white');norm=BoundaryNorm(np.arange(.5,highest+1.5),highest)
    im=ax.imshow(np.ma.masked_equal(mat,0),aspect='auto',interpolation='nearest',cmap=cmap,norm=norm)
    ax.set_xticks(range(len(vs)),vs,rotation=90,fontsize=9);ax.xaxis.tick_top();ax.set_yticks(range(N),[r['row'] for r in d['rows']],fontsize=6)
    ax.set(ylabel='Original reduced generator number; final three rows are target expressions')
    ax.axhline(176.5,color=color('orange',gray),lw=2);ax.axvline(vs.index('b0_0')-.5,color=color('purple',gray),ls='--',lw=1);ax.axvline(vs.index('b0_0')+.5,color=color('purple',gray),ls='--',lw=1)
    for r in [18,36,37,149,164]:ax.plot(-.9,r,marker='>',color=color('orange',gray),ms=5,clip_on=False)
    for z,field,title in [(1,'support_size','Variables used'),(2,'terms','Monomial count')]:
        bx=fig.add_subplot(gs[z],sharey=ax);values=[int(r[field]) for r in d['rows']]
        bx.barh(range(N),values,height=.8,color=color('gray' if field=='terms' else 'blue',gray))
        bx.set_title(title,fontsize=10);bx.tick_params(axis='y',left=False,labelleft=False);bx.axhline(176.5,color=color('orange',gray),lw=2)
        if field=='terms':bx.set_xscale('log');bx.set_xlabel('log scale')
        else:bx.set_xlabel('count')
        bx.grid(axis='x',alpha=.2);bx.set_ylim(N-.5,-.5)
    cb=fig.colorbar(im,ax=fig.axes,orientation='horizontal',fraction=.022,pad=.035,shrink=.55)
    cb.set_ticks(range(1,highest+1));cb.set_label('Maximum exponent of the column variable in that polynomial; white = absent')
    fig.suptitle('Exact coefficient support exposes a free coordinate in the target',x=.03,ha='left',fontsize=24,y=.99)
    fig.text(.03,.965,'177 generator rows × 50 variables. b0_0 is absent from every generator; gamma and F use it, while kappa does not. This is not a membership verdict.',fontsize=12)
    foot(fig,'Frozen 50-variable unsaturated quotient. Original variable order retained. Arrow markers identify the five smallest monomial rows, including row 38 = b4_1².\nExact Fraction parsing; independent SymPy QQ checks on rows 1,89,177; exact convolution checks gamma*kappa = F. Full matrix and source hashes are retained.')
    return fig,310

def clusters_plot(gray=False):
    chains=rows('algebra-chains.csv');full=rows('algebra-fullspace.csv');stats=rows('cluster-status.csv');ff=rows('ff-flags.csv');walk=rows('ch1-flags.csv')
    fig=plt.figure(figsize=(25,18));gs=fig.add_gridspec(2,3,left=.07,right=.975,top=.89,bottom=.11,hspace=.35,wspace=.43)
    ax=fig.add_subplot(gs[0,0]);yy=np.arange(len(chains))
    for i,r in enumerate(chains):
        a,b=int(r['parents']),int(r['children']);ax.plot([a,b],[i,i],color=color('gray',gray));ax.scatter(a,i,color=color('blue',gray),marker='o',s=22);ax.scatter(b,i,color=color('orange',gray),marker='s',s=22)
    ax.set_yticks(yy,[r['family'] for r in chains],fontsize=8);ax.set_xscale('log');ax.invert_yaxis();ax.set(xlabel='Branch counts at last collected layer (log)',title='A/B finite-field branches')
    ax.legend(handles=[Line2D([],[],color=color('blue',gray),marker='o',ls='',label='parent'),Line2D([],[],color=color('orange',gray),marker='s',ls='',label='child')],frameon=False)
    for pos,field,title in [(1,'depth','C: recorded cascade depth'),(2,'free','C: free parameters retained')]:
        ax=fig.add_subplot(gs[0,pos])
        for prime,c,marker in [(7919,'blue','o'),(1000003,'orange','s'),(2000003,'purple','^')]:
            rr=[r for r in full if int(r['prime'])==prime];xx=[int(r['k']) for r in rr];yy=[int(r[field]) for r in rr]
            ax.plot(xx,yy,color=color(c,gray),marker=marker,ls='-' if prime==7919 else '--' if prime==1000003 else ':',label=f'p={prime}',ms=6)
        if field=='depth':
            rr=[r for r in full if int(r['prime'])==7919];ax.plot([int(r['k']) for r in rr],[int(r['target_depth']) for r in rr],color=color('black',gray),ls='-.',label='declared final depth')
        ax.set(xlabel='k in the (2k,3k) ansatz',ylabel=field+' (integer count)',title=title);ax.legend(frameon=False,fontsize=8);ax.grid(alpha=.2)
    ax=fig.add_subplot(gs[1,0]);hosts=['acluster','scluster'];bottom=np.zeros(2)
    for state,c,hatch in [('scanned','blue',''),('G-cyclic','sky','//'),('seed-failed','orange','..'),('non-reduced','purple','xx'),('skip-close-critical-values','gray','\\\\'),('gap-error','black','++')]:
        v=[sum(int(r['count']) for r in stats if '-ff-' in r['snapshot'] and r['host']==h and r['status']==state) for h in hosts]
        ax.bar(hosts,v,bottom=bottom,color=color(c,gray),label=state,hatch=hatch,edgecolor='white');bottom+=v
    ax.set(ylabel='Collector record count',title='FF summaries: abstract actions');ax.legend(fontsize=8,frameon=False,ncol=2,loc='upper left',bbox_to_anchor=(0,-.12))
    ax=fig.add_subplot(gs[1,1]);ax.axis('off');ax.set_title('Two replay-confirmed abstract seeds')
    for i,r in enumerate(ff):
        msg=f"{r['host']} / {r['family']} ({r['n']},{r['s']})\nmu = {r['mu']}, D = {r['D']}; in_class = {r['in_class']}\nCollector says node-rule replay passed.\nNo actual Keller source is supplied."
        ax.text(.03,.87-i*.42,msg,va='top',fontsize=12,bbox=dict(facecolor='white',edgecolor=color('blue' if i==0 else 'orange',gray),boxstyle='round,pad=.7'))
    ax=fig.add_subplot(gs[1,2]);yy=np.arange(len(walk))
    for field,c,marker in [('cleanA','blue','o'),('cleanB','orange','s'),('chambers','gray','x')]:
        ax.scatter([int(r[field]) for r in walk],yy,color=color(c,gray),marker=marker,s=35,label=field)
    ax.set_yticks(yy,[f"cid {r['cid']} / {r['family']}" for r in walk],fontsize=8);ax.set_xscale('symlog',linthresh=1);ax.invert_yaxis();ax.set(title='Eight flagged complete walks',xlabel='Exact collector counts (symlog, threshold 1)',xlim=(0,20000));ax.legend(frameon=False,fontsize=9);ax.grid(axis='x',alpha=.2)
    fig.suptitle('Frozen cluster snapshots: finite-field systems and abstract actions',x=.025,ha='left',fontsize=25,y=.97)
    fig.text(.025,.932,'Four controller-supplied local collector outputs; file mtimes and hashes are in the source manifest. No collector was rerun by this audit.',fontsize=12)
    foot(fig,'A/B and C are GF(p) or conditional ansatz searches; engine statuses are not graph statuses. C includes one UNKNOWN(ERROR) record at k=3,p=2000003.\nThe two FF seeds are explicitly outside the recorded abstract class. Flagged walks need exact and source-scope checks. Curves/actions and full polynomial Keller sources are different carriers.')
    return fig,270

def support_companion(gray=False):
    d=j('equation-support.json');mat=np.array(d['maximum_exponents']);vs=d['variables']
    present=np.vstack([(mat[:177]>0).any(axis=0),mat[177:]>0])
    fig=plt.figure(figsize=(19,10));ax=fig.add_axes([.15,.52,.79,.27])
    for i,(label,c,marker) in enumerate([('Any of 177 generators','blue','s'),('gamma: 206 monomials','orange','o'),('kappa: 8 monomials','purple','D'),('F: 1,567 monomials','black','^')]):
        inds=np.where(present[i])[0];ax.scatter(inds,np.full(len(inds),i),marker=marker,color=color(c,gray),s=45,label=label)
    ax.set_xticks(range(50),vs,rotation=90,fontsize=9);ax.set_yticks(range(4),['Any generator','gamma','kappa','F'],fontsize=13)
    ax.set(xlim=(-.7,49.7),ylim=(3.5,-.5),xlabel='Original variable order; blank means absent from the indicated support')
    idx=vs.index('b0_0');ax.axvspan(idx-.4,idx+.4,facecolor='none',edgecolor=color('purple',gray),ls='--',lw=2)
    ax.grid(axis='x',alpha=.15);ax.legend(loc='upper left',bbox_to_anchor=(-.14,1.45),ncol=2,frameon=False,fontsize=10)
    fig.suptitle('A free coordinate gives an exact membership reduction',x=.035,y=.96,ha='left',fontsize=23)
    fig.text(.035,.30,'Checked from the frozen rational equations',weight='bold',fontsize=15)
    fig.text(.035,.25,'x = b0_0;  A = Q[the other 49 variables];  I = J A[x].',fontsize=14)
    fig.text(.035,.205,'gamma = 2x + gamma0, with gamma0 in A;   kappa is in A.',fontsize=14)
    fig.text(.035,.16,'For every m ≥ 1:  F^m ∈ I  ⇔  kappa^m ∈ J.',fontsize=17,color=color('blue',gray))
    fig.text(.60,.30,'What still needs a certificate',weight='bold',fontsize=15)
    fig.text(.60,.245,wrap('The coefficient of x^m in F^m is 2^m kappa^m. The unit 2 certifies the equivalence; it does not decide whether kappa^m belongs to J.',49),fontsize=12,va='top',linespacing=1.4)
    fig.text(.60,.13,'Kappa uses 9 variables, but those variables share\ngenerator rows with the other 40. No block split follows.',fontsize=12)
    foot(fig,'Exact Fraction parsers agree on all 177 rows and F = gamma*kappa. The polynomial-coordinate argument is in clue-free-coordinate/result.md.\nThis is a criterion for one reduced fixed-profile carrier. It supplies no power-membership verdict, full source realization, or universal W16 conclusion.')
    return fig,240

def followup_plot(gray=False):
    rr=rows('followup-catalog.csv');fig,ax=plt.subplots(figsize=(22,12));ax.axis('off')
    fig.subplots_adjust(left=.035,right=.98,top=.86,bottom=.08)
    xs=[0,.23,.43];headers=['Reviewed local package / base / timestamp','Result type','Exact scope retained']
    for x,h in zip(xs,headers):ax.text(x,1.0,h,fontsize=12,weight='bold',va='top')
    for i,r in enumerate(rr):
        y=.90-i*.151;c='blue' if r['kind']=='coefficient narrowing' else 'orange' if r['kind']=='method no-go' else 'purple'
        marker='s' if r['kind']=='coefficient narrowing' else '^' if r['kind']=='method no-go' else 'D'
        ax.scatter(-.015,y-.008,color=color(c,gray),marker=marker,s=55,clip_on=False)
        ax.text(xs[0],y,r['label'],fontsize=14,weight='bold',va='top')
        ax.text(xs[0],y-.042,f"base {r['source_base'][:8]} / result {r['result_sha256'][:10]}\nmtime {r['result_mtime_utc'][:19]} UTC",fontsize=9,va='top',color='#444444')
        ax.text(xs[1],y,wrap(r['kind'],24),fontsize=12,va='top',color=color(c,gray))
        ax.text(xs[2],y,wrap(r['scope'],89),fontsize=12,va='top',linespacing=1.5)
        ax.axhline(y-.113,color='#dddddd',lw=.8)
    ax.set_xlim(-.02,1);ax.set_ylim(-.02,1.02)
    fig.suptitle('Fresh source-side results: useful restrictions, preserved scope',x=.035,y=.975,ha='left',fontsize=25)
    fig.text(.035,.92,'Six frozen worktree results with independent scoped reviews. They are shown as dated evidence, not as new terminal graph nodes.',fontsize=13)
    foot(fig,'Result mtimes describe local files, not mathematical discovery dates. Base commits, full hashes, raw result bytes and independent reviews are in followup-catalog.csv and source-manifest.json.\nThe selected row-block countercontrol is not a point of the full or Rabinowitsch ideal. Character and trace no-go results do not decide full exact-J compatibility.')
    return fig,250

RENDERERS={'proof-matrix':proof_matrix,'frontier-companion':companion,'history':history_plot,'cas-runs':cas_plot,'equation-support':support_plot,'cluster-snapshots':clusters_plot,'support-companion':support_companion,'fresh-results':followup_plot}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--only',choices=list(RENDERERS));args=ap.parse_args();OUT.mkdir(exist_ok=True)
    rendered=[]
    for name,func in RENDERERS.items():
        if args.only and args.only!=name:continue
        for gray in [False,True]:
            fig,dpi=func(gray);path=OUT/(name+('-gray' if gray else '')+'.png');fig.savefig(path,dpi=dpi);plt.close(fig)
            rendered.append(dict(path=str(path.relative_to(HERE)),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),bytes=path.stat().st_size))
            print(path.name,flush=True)
    old=json.loads((HERE/'render-manifest.json').read_text()) if (HERE/'render-manifest.json').exists() else {}
    records={r['path']:r for r in old.get('outputs',[])};records.update({r['path']:r for r in rendered})
    (HERE/'render-manifest.json').write_text(json.dumps(dict(python=platform.python_version(),matplotlib=matplotlib.__version__,numpy=np.__version__,outputs=list(records.values())),indent=2)+'\n')

if __name__=='__main__':main()
