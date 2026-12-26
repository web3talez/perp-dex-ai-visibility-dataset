# Adapted for public release from the recovered historical chart script.
import csv, collections, math, json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data/processed'
CHARTS=ROOT/'visualisations'
CHARTS.mkdir(exist_ok=True)
def read(path):
 with open(path,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
labs=read(DATA/'audited_recommendations.csv')
links=read(ROOT/'data/raw/citations.csv')
market=read(DATA/'market_vs_chatgpt.csv')
annot=read(DATA/'citations_annotated.csv')
navy='#173446'; teal='#228978'; gray='#A6B9BB'; rust='#C47C49'; text='#243A42'
plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':text,'text.color':text,'xtick.color':text,'ytick.color':text,'figure.facecolor':'white','axes.facecolor':'white','font.size':10})
# 1 Selected top exchange direct shortlist and direct owned citations
selected=['Hyperliquid','Lighter','dYdX','GMX','Aster','Paradex','Ostium']
pairs=[(n,sum(r['dex_name']==n and r['explicit_shortlist']=='True' for r in labs),sum(r['source_owner_when_direct']==n for r in annot)) for n in selected]
fig,axs=plt.subplots(1,2,figsize=(12,5),sharey=True,gridspec_kw={'wspace':.25})
labels=[r[0] for r in pairs][::-1]; count=[r[1] for r in pairs][::-1]; cites=[r[2] for r in pairs][::-1]
for ax,vals,col,title in [(axs[0],count,navy,'Direct picks / shortlists'),(axs[1],cites,teal,'First-party citation occurrences')]:
 ax.barh(labels, vals, color=col, height=.64)
 for i,v in enumerate(vals):ax.text(v+.6,i,str(v),va='center',fontsize=9,weight='bold')
 ax.set_xlim(0,max(vals)*1.23);ax.set_title(title,loc='left',fontweight='bold',pad=13,fontsize=12)
 ax.grid(axis='x',alpha=.10);ax.set_axisbelow(True)
 axs0=axs[0];axs0.tick_params(axis='y',length=0)
fig.suptitle('A high recommendation count is not the same as a high citation count',fontsize=13,fontweight='bold',y=1.01)
fig.savefig(ROOT/'visualisations/figure1_picks_citations.png',dpi=180,bbox_inches='tight');plt.close(fig)
# 2 citation domains
counts=collections.Counter(x['domain'] for x in links)
arr=counts.most_common(8)[::-1]
fig,ax=plt.subplots(figsize=(10.8,5))
ax.barh([x[0].replace('hyperliquid.gitbook.io','Hyperliquid docs').replace('docs.gmx.io','GMX docs').replace('docs.paradex.trade','Paradex docs') for x in arr],[v for _,v in arr],color=teal,height=.67)
for i,(_,v) in enumerate(arr):ax.text(v+.55,i,str(v),va='center',fontsize=10,weight='bold')
ax.set_xlim(0,39);ax.set_xlabel('Displayed citation occurrences across 32 answers');ax.set_title('The most frequently cited domains',fontweight='bold',loc='left',fontsize=15,pad=16)
ax.grid(axis='x',alpha=.10);ax.set_axisbelow(True)
fig.savefig(ROOT/'visualisations/figure2_domains.png',dpi=180,bbox_inches='tight');plt.close(fig)
# 3 volume-log vs picks
m=[x for x in market if x['comparable_in_primary']=='True']
fig,ax=plt.subplots(figsize=(10.5,6))
x=np.array([float(r['reported_volume_30d_usd'])/1e9 for r in m]);y=np.array([int(r['explicit_shortlist_32']) for r in m])
ax.scatter(x,y,s=90,c=[rust if n in ['dYdX','Ostium','Paradex'] else teal for n in [z['dex'] for z in m]],alpha=.9,edgecolor='white',linewidth=.7,zorder=3)
for r,xx,yy in zip(m,x,y):
 offsets={
  'Hyperliquid':(6,4),'Lighter':(6,-18),'GMX':(5,12),
  'Aster':(-18,-22),'Variational':(6,12),
  'Paradex':(6,9),'Ostium':(6,-14),
  'GRVT':(-20,16),'Pacifica':(-48,-17),'edgeX':(16,-15),
  'dYdX':(6,5)
 }
 ax.annotate(r['dex'],(xx,yy),xytext=offsets.get(r['dex'],(6,6)),textcoords='offset points',fontsize=9)
ax.set_xscale('log');ax.set_xlim(.075,530);ax.set_ylim(0,18.5)
ax.set_xlabel('Reported 30-day volume, $ billions (log scale)');ax.set_ylabel('Direct picks / shortlists among 32 prompts')
ax.set_title('Volume relates to visibility, but does not determine it',fontweight='bold',loc='left',pad=15,fontsize=14)
ax.grid(alpha=.13);ax.set_axisbelow(True)
fig.savefig(ROOT/'visualisations/figure3_volume_vs_picks.png',dpi=180,bbox_inches='tight');plt.close(fig)
# 4 original experiment intent distribution by top names
names=['Hyperliquid','Lighter','dYdX','GMX','Aster','Paradex','Ostium','Variational','Gains Network']
cats=['General discovery','Volume and liquidity','Fees and execution','Market coverage','Collateral and funding','Trust and safety','Newer exchanges and specialized use','Decision-making comparisons']
short=['General discovery','Volume / liquidity','Fees / execution','Market coverage','Collateral / funding','Trust / safety','Emerging / specialist','Decision comparisons']
grid=np.zeros((len(cats),len(names)),int)
for r in labs:
 if r['explicit_shortlist']=='True' and r['dex_name'] in names and r['category'] in cats:grid[cats.index(r['category']),names.index(r['dex_name'])]+=1
fig,ax=plt.subplots(figsize=(12.4,5.4))
from matplotlib.colors import LinearSegmentedColormap
cmap=LinearSegmentedColormap.from_list('wt',['#f3f7f6','#b3ded5',teal,'#125347'])
im=ax.imshow(grid,aspect='auto',cmap=cmap,vmin=0,vmax=4)
ax.set_xticks(range(len(names)),names,rotation=42,ha='right');ax.set_yticks(range(len(cats)),short)
for i in range(len(cats)):
 for j in range(len(names)):
  v=grid[i,j]
  if v:ax.text(j,i,str(v),ha='center',va='center',color='white' if v>=3 else text,fontweight='bold')
ax.tick_params(length=0);ax.set_title('Who appeared on shortlists depends on the question',loc='left',fontweight='bold',fontsize=14,pad=14)
fig.colorbar(im,ax=ax,label='Shortlist appearances in four prompts per category',fraction=.028,pad=.025)
fig.savefig(ROOT/'visualisations/figure4_intent_matrix.png',dpi=180,bbox_inches='tight');plt.close(fig)
checks={'responses':len(read(ROOT/'data/raw/responses.csv')),'citations':len(links),'first_party_citations':sum(bool(r['source_owner_when_direct']) for r in annot),'raw_search_entries':len(read(ROOT/'data/raw/consulted_sources.csv')),'explicit_shortlist_rows':sum(r['explicit_shortlist']=='True' for r in labs),'intent_matrix_sum':int(grid.sum())}
(ROOT/'visualisations/figure_counts.json').write_text(json.dumps(checks,indent=2))
print(checks)
