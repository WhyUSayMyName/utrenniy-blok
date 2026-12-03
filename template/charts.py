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

# 1. Лид: ApeChain, 2 декабря 2026, млн APE (Blockaid; AirdropAlert; Crypto Briefing)
rows=[("Раздуто из 1 APE на ApeChain",268,GREY),
      ("Переведено через LayerZero OFT",138,RED),
      ("У атакующего через 34 мин",124,INK),
      ("У атакующего позже",49.9,INK)]
fig,ax=plt.subplots(figsize=(3.3,1.6))
names=[r[0] for r in rows][::-1]; v=[r[1] for r in rows][::-1]; c=[r[2] for r in rows][::-1]
ax.barh(names,v,color=c,height=.62)
for i,val in enumerate(v): ax.text(val+4,i,fmt(val),va="center",fontsize=9,color=INK)
ax.set_xlim(0,320); ax.set_xlabel("млн APE",fontsize=8,color=GREY)
for s_ in ["top","right","left"]: ax.spines[s_].set_visible(False)
ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,labelsize=8.5,length=0)
ax.xaxis.grid(True,color=LIGHT,linewidth=.6,linestyle=(0,(2,2))); ax.set_axisbelow(True)
fig.tight_layout(pad=.2); fig.savefig("chart_lead.svg",transparent=True)

# 2. Полоса 2: три случая 21.11-2.12, млн долларов
data=[("ApeChain: нативный баланс и мост, 2.12",9.87,"l"),
      ("Pots Money (IBS): привилегированный минт, 29.11",5.71,"k"),
      ("Cyber: подпись верификатора, 21.11",1.1,"k")]
cmap={"l":INK,"k":RED}
fig,ax=plt.subplots(figsize=(7.4,1.25))
names=[d[0] for d in data][::-1]; v=[d[1] for d in data][::-1]; c=[cmap[d[2]] for d in data][::-1]
ax.barh(names,v,color=c,height=.62)
for i,val in enumerate(v): ax.text(val+.12,i,fmt(val),va="center",fontsize=8.5,color=INK)
ax.set_xlim(0,12); ax.set_xlabel("млн долларов, предварительные оценки",fontsize=8,color=GREY)
for s_ in ["top","right","left"]: ax.spines[s_].set_visible(False)
ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,labelsize=9,length=0)
ax.xaxis.grid(True,color=LIGHT,linewidth=.6,linestyle=(0,(2,2))); ax.set_axisbelow(True)
ax.legend(handles=[Patch(color=INK,label="Логика и учёт (по описанию Blockaid)"),Patch(color=RED,label="Привилегии, ключи, подписанты")],loc="lower right",frameon=False,fontsize=8.5)
fig.tight_layout(pad=.2); fig.savefig("chart_causes.svg",transparent=True)

# 3. Статья: разрыв аудита, доли в процентах (Beyer, Oak Security)
groups=["Логика, качество кода,\nпроверка ввода","Контроль доступа","Ключи, фишинг,\nцепочка поставок"]
find=[37.6,9.8,0]; loss=[3.8,12.8,47]
fig,ax=plt.subplots(figsize=(3.3,2.05))
import numpy as np
y=np.arange(len(groups))[::-1]
ax.barh(y+.19,find,height=.34,color=INK,label="доля находок аудитов")
ax.barh(y-.19,loss,height=.34,color=RED,label="доля потерь от взломов")
for yi,f_,l_ in zip(y,find,loss):
    ax.text(f_+.8,yi+.19,fmt(f_) if f_ else "пренебрежимо мало",va="center",fontsize=8,color=INK)
    ax.text(l_+.8,yi-.19,("≈"+fmt(l_)) if l_==47 else fmt(l_),va="center",fontsize=8,color=RED)
ax.set_yticks(y); ax.set_yticklabels(groups,fontsize=8.5); ax.set_xlim(0,62); ax.set_xlabel("процентов",fontsize=8,color=GREY)
for s_ in ["top","right","left"]: ax.spines[s_].set_visible(False)
ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,length=0,labelsize=8.5)
ax.xaxis.grid(True,color=LIGHT,linewidth=.6,linestyle=(0,(2,2))); ax.set_axisbelow(True)
ax.legend(loc="upper center",bbox_to_anchor=(0.35,-0.3),ncol=2,frameon=False,fontsize=8)
fig.tight_layout(pad=.2); fig.savefig("chart_audit.svg",transparent=True)
print("ok")
