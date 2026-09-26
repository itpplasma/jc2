"""Exploratory figures from reviewed formulas and finite exact arithmetic."""
import numpy as np
from matplotlib.colors import BoundaryNorm
from plot_common import *

D=data('ledgers.json')

def m9():
    fig,axs=plt.subplots(2,2,figsize=(17,12),gridspec_kw={'height_ratios':[1,1]})
    ds=np.array([r['delta'] for r in D['m9']])
    totals=np.array([r['contact_totals'] for r in D['m9']]).T
    ax=axs[0,0]; ax.imshow(totals,cmap='cividis',aspect='auto',origin='upper')
    for i in range(7):
        for j in range(16):
            ax.text(j,i,str(totals[i,j]),ha='center',va='center',fontsize=8,
                    color='white' if totals[i,j]<19 else INK)
    ax.set_xticks(range(16),ds); ax.set_yticks(range(7),[r['id'] for r in D['m9_roots']])
    ax.set_xlabel('Residue degree δ of ONE fixed prime');ax.set_ylabel('Target root fiber')
    ax.set_title('A  Complete contact mᵢ(α)δ on each fixed prime',loc='left')
    ax.text(0,-.23,'Each cubic totals 4δ. The seven forced marks have an UNKNOWN prime grouping.',
            transform=ax.transAxes,fontsize=9,va='top')
    ax=axs[0,1]; genus=np.array([r['retained_genus_floor'] for r in D['m9']]).T
    ax.imshow(genus,cmap='cividis',vmin=0,vmax=5,aspect='auto')
    for i in range(7):
        for j in range(16):
            ax.text(j,i,str(genus[i,j]),ha='center',va='center',fontsize=9,
                    color=INK if genus[i,j]>=3 else 'white')
    ax.set_xticks(range(16),ds);ax.set_yticks(range(7),range(1,8))
    ax.set_xlabel('δ');ax.set_ylabel('Number r of forced marks carried by this retained prime')
    ax.set_title('B  Necessary genus floor max(0, r−δ+1)',loc='left')
    ax.text(0,-.23,'From 2r ≤ 2g−2+2δ. Neither g nor the remaining branch divisor is bounded.',
            transform=ax.transAxes,fontsize=9,va='top')
    ax=axs[1,0]
    for mod,marker,col in [(0,'o',BLUE),(1,'s',ORANGE),(2,'^',INK)]:
        rows=[r for r in D['m9'] if r['mod3']==mod]
        ax.plot([r['delta'] for r in rows],[r['remaining'] for r in rows],
                marker=marker,linestyle='none',color=col,ms=8,label=f'δ ≡ {mod} mod 3')
        for r in rows: ax.annotate(str(mod),(r['delta'],r['remaining']),xytext=(0,9),textcoords='offset points',ha='center',fontsize=9)
    ax.plot(ds,ds-3,color=GRAY,ls=':',lw=1,zorder=0)
    ax.set_xticks(ds);ax.set_xlabel('Residue degree δ');ax.set_ylabel('Unspecified sheet units δ−3')
    ax.set_title('C  One forced e=3 leaves every degree residue available',loc='left')
    ax.legend(loc='upper left',fontsize=9);ax.grid(alpha=.2)
    ax.set_ylim(-1,18)
    ax=axs[1,1];counts=np.array([len(r['marked_partitions']) for r in D['m9']])
    ax.plot(ds,counts,'o-',color=BLUE,lw=1.3)
    for d,c in zip(ds,counts): ax.annotate(str(c),(d,c),xytext=(0,6),textcoords='offset points',ha='center',fontsize=8)
    ax.set_xticks(ds);ax.set_ylim(0,198);ax.set_xlabel('δ');ax.set_ylabel('Positive residual-index partitions p(δ−3)')
    ax.set_title('D  Bounded index ledgers with a distinguished 3',loc='left')
    ax.text(.02,.97,'δ=3: (3)\nδ=4: (3,1)\nδ=5: (3,2), (3,1,1)\nδ=6: (3,3), (3,2,1), (3,1,1,1)',
            transform=ax.transAxes,va='top',fontsize=10,linespacing=1.5)
    ax.grid(alpha=.2)
    fig.suptitle('m9 retained-prime ledgers: forced local branches leave global degree, genus and grouping open',fontsize=17,y=.99)
    foot(fig,'Finite windows: δ=3…18 and r=1…7. Integer ledgers are necessary equations, not actual maps or Keller sources. Infinity ramification remains in full RH.\nSources: reviewed contact table + seven-root source-intersection packet + corrected pencil packet; SHA-256 manifest and exact data are provided.')
    fig.tight_layout(rect=(0,.065,1,.97),h_pad=4);save(fig,'02-m9-root-ledgers')

def m7():
    fig,axs=plt.subplots(2,2,figsize=(16,12))
    ax=axs[0,0];rows=D['m7']
    sc=ax.scatter([r['different'] for r in rows],[r['defect'] for r in rows],
        c=[r['tau'] for r in rows],cmap='cividis',s=13,alpha=.65)
    unram=[r for r in rows if r['s']==1]
    ax.scatter([0]*len(unram),[r['defect'] for r in unram],marker='D',s=28,
               facecolors='none',edgecolors=RED,label='s=1: unramified')
    ax.axhline(0,color=GRAY,ls=':');ax.axvline(0,color=GRAY,ls=':')
    ax.set_xlabel('Weighted different m(s−1)');ax.set_ylabel('Incidence defect m−3ι (SIGNED)')
    ax.set_title('A  Exact finite-zero split: τ = different + defect',loc='left')
    ax.legend(loc='lower left');fig.colorbar(sc,ax=ax,label='τ ≥ 0 (order units)')
    ax.set_ylim(-63,30)
    ax.text(.03,.97,'Grid: m=1…12, s=1…6; 0 ≤ ι ≤ floor(ms/3).\nArithmetic possibilities only. Each point has τ=x+y.',
            transform=ax.transAxes,va='top',fontsize=9)
    ax=axs[0,1]
    for iota,marker,col in [(0,'o',BLUE),(1,'s',ORANGE),(2,'^',INK),(3,'D',PURPLE),(4,'x',RED)]:
        rr=[r for r in unram if r['iota']==iota]
        if rr: ax.plot([r['m'] for r in rr],[r['tau'] for r in rr],marker=marker,ls='--',color=col,label=f'ι={iota}')
    ax.set_xticks(range(1,13));ax.set_xlabel('Finite-zero multiplicity m');ax.set_ylabel('τ when s=1; different = 0')
    ax.set_title('B  Unramified off-line zeros: ι=0 gives τ=m',loc='left')
    ax.legend(ncols=3,loc='upper left',fontsize=9);ax.grid(alpha=.2);ax.set_ylim(-.5,15)
    c=D['m7_control'];k=np.array([r['k'] for r in c]);ax=axs[1,0]
    series=[('h0_weighted_different','h₀ weighted different',BLUE,'s','--'),
            ('h0_unmarked_defect','h₀ unmarked defect',ORANGE,'^',':'),
            ('h1_unmarked_defect','h₁ unmarked defect = all 4k',INK,'o','-'),
            ('h1_weighted_different','h₁ weighted different = 0',PURPLE,'D','-.')]
    for key,label,col,mark,ls in series:
        ax.plot(k,[r[key] for r in c],color=col,marker=mark,markevery=3,ls=ls,label=label)
    ax.set_xlabel('Cover degree k in z=tᵏ');ax.set_ylabel('Finite-zero order units')
    ax.set_title('C  Reviewed curve-only control; no actual T assignment',loc='left')
    ax.legend(loc='upper left',fontsize=8.5);ax.grid(alpha=.2)
    ax=axs[1,1]
    ax.plot(k,4*k,'o-',color=BLUE,markevery=3,label='effective finite zero degree +4k')
    ax.plot(k,-4*k,'s--',color=ORANGE,markevery=3,label='completed pole contribution −4k')
    ax.plot(k,0*k,'^:',color=INK,markevery=3,label='signed principal-divisor degree 0')
    ax.set_xlabel('Cover degree k');ax.set_ylabel('Signed divisor degree')
    ax.set_title('D  Poles are separate from the effective finite residual',loc='left')
    ax.legend(loc='upper left',fontsize=9);ax.grid(alpha=.2)
    fig.suptitle('m7 incidence cannot be read from the curve different alone',fontsize=18,y=.99)
    foot(fig,'Control: h₀=2z⁴+z², h₁=2z⁴+7z²/4+1/4; z=tᵏ, k=1…24. Both have 4k off-line zeros. The control has no Keller source / prime incidence.\nSource data: corrected finite-zero decomposition and reviewed m7 cover family. Signed Wronskian, conductor, exceptional and bad-locus terms remain separate.')
    fig.tight_layout(rect=(0,.065,1,.97));save(fig,'03-m7-different-incidence')

def d0():
    fig,axs=plt.subplots(2,2,figsize=(16,12),gridspec_kw={'width_ratios':[1,1.2]})
    ax=axs[0,0];names=[r['name'] for r in D['d0_strata']];marked=[r['marked'] for r in D['d0_strata']]
    ax.bar(names,marked,color='white',edgecolor=BLUE,hatch='///',label='marked RETAINED sheet units')
    ax.bar(names,[1]*3,bottom=marked,color='white',edgecolor=INK,hatch='xx',label='separate active MISSING prime: ≥1')
    for i,r in enumerate(D['d0_strata']):
        ax.text(i,r['mu_floor']+.25,f'μ ≥ {r["mu_floor"]}',ha='center',fontsize=13)
        ax.text(i,r['marked']/2,str(r['marked']),ha='center',bbox=dict(fc='white',ec='none'))
    ax.set_ylim(0,16);ax.set_ylabel('Degree units in ONE fixed normalization fiber')
    ax.set_title('A  Conditional floors when finite contact occurs',loc='left')
    ax.legend(loc='upper left',fontsize=8.5)
    ax=axs[0,1];matrix=np.zeros((3,18),dtype=int)
    patterns=[(3,),(2,1),(1,1,1)]
    for j,r in enumerate(D['smooth_partitions']):
        for row in r['partitions']:
            i=patterns.index(tuple(row['e']));matrix[i,j]=1
            txt='+'.join(map(str,row['ell']))
            ax.text(j,i,txt,ha='center',va='center',fontsize=7,color=INK)
    ax.imshow(matrix,cmap='Greys',vmin=0,vmax=4,aspect='auto')
    ax.set_xticks(range(18),range(1,19));ax.set_yticks(range(3),['e=(3)','e=(2,1)','e=(1,1,1)'])
    ax.set_xlabel('Smooth-branch contact order m');ax.set_ylabel('Index partition; cell gives intersection orders ℓ')
    ax.set_title('B  me=3ℓ and Σℓ=m: all allowed partitions of 3',loc='left')
    ax.text(0,-.22,'Blank = impossible in this equation. Node: apply separately to each smooth branch.\nCusp: me=3ℓ+r, r≥1, so Σe≥4; its extra term cannot be omitted.',
            transform=ax.transAxes,va='top',fontsize=10)
    ax=axs[1,0];controls=D['d0_controls'];cn=[r['name'] for r in controls]
    ax.barh(cn,[r['finite'] for r in controls],color='white',edgecolor=BLUE,hatch='///',label='finite intersection')
    ax.barh(cn,[r['infinity'] for r in controls],left=[r['finite'] for r in controls],color='white',edgecolor=INK,hatch='...',label='infinity intersection')
    for i,r in enumerate(controls):
        for left,value in [(0,r['finite']),(r['finite'],r['infinity'])]:
            if value: ax.text(left+value/2,i,str(value),ha='center',va='center',bbox=dict(fc='white',ec='none'))
    ax.set_xlim(0,10);ax.set_xticks(range(10));ax.set_xlabel('Intersection units: Dfinite + I∞ = 9 for n=1')
    ax.set_title('C  Exact target controls retain the infinity alternative',loc='left')
    ax.set_ylim(-.5,3.2)
    ax.legend(loc='upper right',fontsize=9)
    ax=axs[1,1];ax.axis('off')
    text=('NO FINITE CONTACT\n\n'
          'g = V² − λ²s(s+ρ)²\n'
          'Γ₃ is forced to the critical level\n'
          'g = 4λ²ρ³/27, with ρ ≠ 0 and n=1.\n\n'
          'All nine intersection units lie at infinity.\n'
          'No source exclusion or μ ceiling follows.\n\n'
          'A single fiber uses the marked degree once.\n'
          'Different Γ₃ normalization fibers do not\n'
          'permit repeated addition of the same δB.\n\n'
          'Full other-prime, norm, exceptional, infinity\n'
          'and genus-dependent RH terms remain open.')
    ax.text(.02,1,text,va='top',fontsize=12,linespacing=1.4)
    fig.suptitle('Coincident image d=0: contact lower bounds and an open all-at-infinity profile',fontsize=17,y=.99)
    foot(fig,'Source: independently reviewed finite-contact complement and critical-level no-contact packet. Target controls do not construct an actual Keller source.\nDense partition table is finite m=1…18 arithmetic; the smooth-branch law is symbolic for every m. No plotted quantity is an upper bound for μ.')
    fig.tight_layout(rect=(0,.065,1,.97),h_pad=4);save(fig,'04-d0-contact-strata')

if __name__=='__main__':
    m9();m7();d0()
