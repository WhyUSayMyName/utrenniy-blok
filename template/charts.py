import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Patch
import glob, os
for f in glob.glob("/root/.fonts/*.ttf")+glob.glob(os.path.expanduser("~/.fonts/*.ttf")): fm.fontManager.addfont(f)
plt.rcParams["svg.fonttype"]="none"
plt.rcParams["font.family"]="PT Sans Narrow"
INK="#141414"; RED="#A8322A"; GREY="#8C8A84"; LIGHT="#C9C6BE"
def fmt(v): return (f"{v:.2f}".rstrip("0").rstrip(".")).replace(".",",")

# 1. Лид: SSTORE, тёплый слот, Osaka против Glamsterdam (ChainSecurity, 13.10.2026)
fig,ax=plt.subplots(figsize=(3.3,1.9))
n=["Новый слот, Osaka","Новый слот, Glamsterdam","Изменение, Osaka","Изменение, Glamsterdam"][::-1]
ex=[20000,10100,2900,10100][::-1]; st=[0,97920,0,0][::-1]
ax.barh(n,ex,color=INK,height=.62,label="исполнение"); ax.barh(n,st,left=ex,color=RED,height=.62,label="состояние")
for i,(a,b) in enumerate(zip(ex,st)): ax.text(a+b+2000,i,f"{a+b:,}".replace(","," "),va="center",fontsize=8.5,color=INK)
ax.set_xlim(0,135000); ax.set_xticks([0,50000,100000],["0","50 тыс.","100 тыс."])
for s_ in ["top","right","left"]: ax.spines[s_].set_visible(False)
ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,labelsize=8,length=0)
ax.legend(loc="upper right",frameon=False,fontsize=8)
fig.tight_layout(pad=.2); fig.savefig("chart_lead.svg",transparent=True)

# 2. Полоса 2: ончейн-ликвидации в кредитных протоколах 3.12 (Bitquery)
data=[("Morpho на Base",101),("Aave на Ethereum",72),("Compound на Ethereum",44)]
fig,ax=plt.subplots(figsize=(7.4,1.15))
n=[d[0] for d in data][::-1]; v=[d[1] for d in data][::-1]
ax.barh(n,v,color=[GREY,INK,RED],height=.62)
for i,val in enumerate(v): ax.text(val+1,i,fmt(val) if val%10 else str(val),va="center",fontsize=8.5,color=INK)
ax.set_xlim(0,115); ax.set_xlabel("млн долларов",fontsize=8,color=GREY)
for s_ in ["top","right","left"]: ax.spines[s_].set_visible(False)
ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,labelsize=9,length=0)
ax.xaxis.grid(True,color=LIGHT,linewidth=.6,linestyle=(0,(2,2))); ax.set_axisbelow(True)
fig.tight_layout(pad=.2); fig.savefig("chart_causes.svg",transparent=True)
print("ok")
