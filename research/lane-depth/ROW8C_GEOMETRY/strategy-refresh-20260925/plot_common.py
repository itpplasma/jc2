from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

OUT=Path(__file__).resolve().parent
FIG=OUT/'figures'
FIG.mkdir(exist_ok=True)
BLUE='#0072B2'; ORANGE='#E69F00'; RED='#D55E00'; PURPLE='#CC79A7'
INK='#222222'; GRAY='#777777'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
    'axes.spines.top':False,'axes.spines.right':False,
    'svg.fonttype':'none','svg.hashsalt':'jc2-strategy-20260925',
    'pdf.fonttype':42,'savefig.facecolor':'white'})

def data(name):
    return json.loads((OUT/'data'/name).read_text())

def save(fig,name):
    for ext in ['png','svg','pdf']:
        metadata=({'CreationDate':None,'ModDate':None,'Creator':'JC2 strategy plots'}
                  if ext=='pdf' else {'Date':None,'Creator':'JC2 strategy plots'}
                  if ext=='svg' else {'Software':'JC2 strategy plots'})
        fig.savefig(FIG/f'{name}.{ext}',dpi=150,bbox_inches='tight',metadata=metadata)
    with Image.open(FIG/f'{name}.png') as im:
        im.convert('L').save(FIG/f'{name}-gray.png')
    plt.close(fig)

def foot(fig,text):
    fig.text(.02,.012,text,fontsize=9,color=INK,ha='left',va='bottom')
