"""Render the small overview and dense frozen graph structure."""
import textwrap
import numpy as np
from matplotlib.patches import FancyBboxPatch
from plot_common import *

def overview():
    fig,ax=plt.subplots(figsize=(14,7.2)); ax.axis('off')
    ax.set_xlim(-.02,1.02); ax.set_ylim(0,1)
    ax.set_title('Source hypotheses still needed by the row-8c consumer',loc='left',fontsize=18,pad=22)
    for x,label in [(0,'Reviewed input'),(.35,'Missing source condition'),(.71,'Conditional consumer')]:
        ax.text(x,.98,label,fontsize=13,fontweight='bold',va='top')
    rows=[
      ('m9: seven forced retained branches\nindex 3; full root contact 4δ',
       'Global prime grouping and complete\nfinite + infinity branch inventory',
       'Complete contact / all-root test\nROW8C_CONTACT',BLUE),
      ('m7: τ = m(s−1) + (m−3ι)\nfull signed Wronskian retained',
       'Incidence defect bound at finite zeros\nplus all exceptional / pole terms',
       'Complete residual T bound\nNORMALIZER_DIVISOR_BRIDGE',ORANGE),
      ('Retained m9: degree 4δ pencil map\nfull pole divisor; genus unknown',
       'Genus / boundary support constraint\nfrom unchanged polynomial P,Q',
       'Retained ramification test\nROW8C_CONTACT',PURPLE),
      ('d=0: finite contact μ floors 7/13/9\nno contact ⇒ critical nodal level',
       'Source upper bound or incompatible\ncomplete infinity / fiber ledger',
       'Complement coverage\nfull literal row-8c scope',RED)]
    for j,(a,b,c,color) in enumerate(rows):
        y=.82-j*.205
        for x,w,txt in [(0,.30,a),(.35,.31,b),(.71,.29,c)]:
            ax.add_patch(FancyBboxPatch((x,y-.13),w,.14,boxstyle='round,pad=.009',
                facecolor='white',edgecolor=color,linewidth=1.5))
            ax.text(x+.011,y-.058,txt,fontsize=10.4,va='center',linespacing=1.6)
        for x1,x2 in [(.31,.34),(.67,.70)]:
            ax.annotate('',xy=(x2,y-.06),xytext=(x1,y-.06),
                        arrowprops=dict(arrowstyle='->',linestyle='--',color=INK))
    foot(fig,'Dashed arrows name proposed adapters, not proved implications. Distinct-image geometry, literal row-8c coverage, and unrestricted JC2 remain separate.\nFrozen graph: '+data('graph.json')['base'][:8]+'. Source identities keep both outputs, every prime, signed valuation, exceptional term and infinity contribution.')
    fig.tight_layout(rect=(0,.065,1,1)); save(fig,'00-overview')

def structure():
    graph=data('graph.json')
    def group(n):
        return 0 if n.startswith('ROW8C_M7_') else 1 if n.startswith('ROW8C_M9_') else 2
    nodes=sorted(graph['nodes'],key=lambda n:(group(n['id']),n['id']))
    ids=[n['id'] for n in nodes]; pos={n:i for i,n in enumerate(ids)}
    N=len(ids)
    fig=plt.figure(figsize=(25,22))
    gs=fig.add_gridspec(1,2,width_ratios=[4.8,1.5],wspace=.11)
    ax=fig.add_subplot(gs[0,0]); side=fig.add_subplot(gs[0,1]);side.axis('off')
    for e in graph['edges']:
        color,marker=(BLUE,'o') if e['kind']=='evidence' else (INK,'s')
        ax.scatter(pos[e['source']],pos[e['target']],marker=marker,s=27,
                   edgecolors=color,facecolors='none' if marker=='s' else color,linewidths=1)
    ax.set_xlim(-.5,N-.5); ax.set_ylim(N-.5,-.5)
    ax.set_xticks(range(N),[f'{i:02}' for i in range(N)],fontsize=7,rotation=90)
    labels=[f'{i:02} '+n.removeprefix('ROW8C_') for i,n in enumerate(ids)]
    ax.set_yticks(range(N),labels,fontsize=7.6)
    ax.set_xticks(np.arange(-.5,N,1),minor=True)
    ax.set_yticks(np.arange(-.5,N,1),minor=True)
    ax.grid(which='minor',color='#dddddd',linewidth=.35)
    ax.tick_params(which='minor',length=0)
    ax.set_xlabel('Cited / required node index (same index as row labels)',fontsize=13,labelpad=12)
    ax.set_ylabel('Receiving claim',fontsize=13)
    for i in range(1,N):
        if group(ids[i])!=group(ids[i-1]):
            ax.axhline(i-.5,color=INK,lw=1.2);ax.axvline(i-.5,color=INK,lw=1.2)
    side.text(0,1,'Reading the matrix',fontsize=17,fontweight='bold',va='top')
    paragraphs=[
      '● Evidence edge: the row cites the column. This is context, not a proof-sufficiency arrow.',
      '□ Required claim: one ingredient of the receiving node’s declared candidate logic.',
      'Order: m7 nodes, m9 nodes, then shared and scope nodes. Status is not encoded.',
      'The geometric consumer is an OR:',
      '(normalizer divisor bridge AND source-specific intersection upper bound)',
      'OR paired-fiber source obstruction for both remaining cases.',
      'These requirements are open. The matrix does not show a closed proof.',
      'Missing-prime genus-zero RH cannot be applied to retained Bᵢ.',
      'Scope continues through complement coverage, historical central-fiber transfer, and other source cases before JC2.',
      f'Frozen input: {graph["base"][:12]}.\n{N} selected claims; {len(graph["edges"])} typed links. Counts describe this diagram only.'
    ]
    y=.95
    for p in paragraphs:
        text='\n'.join(textwrap.wrap(p,39,break_long_words=False))
        side.text(0,y,text,fontsize=12,va='top',linespacing=1.45)
        y-=.038*len(text.splitlines())+.022
    fig.suptitle('Live dependency context: dense evidence does not supply the missing source hypothesis',
                 fontsize=22,x=.29,ha='left',y=.997)
    foot(fig,'Data: docs/proof-graph.yaml at '+graph['base'][:8]+'; exact SHA-256 and filtered node/edge JSON are beside this figure. Evidence links have no automatic theorem meaning.')
    fig.subplots_adjust(left=.29,bottom=.07,top=.965,right=.99)
    save(fig,'01-live-structure')

if __name__=='__main__':
    overview();structure()
