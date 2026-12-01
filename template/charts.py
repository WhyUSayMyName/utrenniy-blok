import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import glob, os
for f in glob.glob("/root/.fonts/*.ttf")+glob.glob(os.path.expanduser("~/.fonts/*.ttf")): fm.fontManager.addfont(f)
plt.rcParams["svg.fonttype"]="none"
plt.rcParams["font.family"]="PT Sans Narrow"
INK="#141414"; RED="#A8322A"; GREY="#8C8A84"; LIGHT="#C9C6BE"

# 1. Лид: хронология взлома моста Cyber, 21 ноября 2026, UTC (заявление команды Cyber, ChainCatcher)
ev=[("16:00","начало атаки: ключ валидатора",1),
    ("к 16:15","отчеканено 5,213 млн CYBER",2),
    ("17:33","вторая попытка заблокирована",0),
    ("≤ 2 часов","все маршруты моста остановлены",0),
    ("позже","ключи отозваны, 5,213 млн сожжено",0)]
fig,ax=plt.subplots(figsize=(3.3,2.0))
n=len(ev); ax.set_ylim(n-.4,-.6); ax.set_xlim(0,10)
ax.plot([1.7,1.7],[0,n-1],color=INK,lw=1)
for i,(t,l,k) in enumerate(ev):
    c=RED if k==2 else INK
    ax.plot(1.7,i,"o",ms=5 if k<2 else 7,color=c if k else "white",mec=c,zorder=3)
    ax.text(.2,i,t,ha="left",va="center",fontsize=8.5,color=c,fontweight="bold" if k==2 else "normal")
    ax.text(2.4,i,l,ha="left",va="center",fontsize=8.5,color=c,fontweight="bold" if k==2 else "normal")
ax.axis("off"); fig.tight_layout(pad=.2); fig.savefig("chart_cyber.svg",transparent=True)

# 2. Полоса 2: шесть инцидентов осени 2026 по корневой причине (млн долларов)
# k: l = логика, права доступа, VM; k = ключи и инфраструктура
data=[("Initia: баг MoveVM, 23 окт.",2.7,"l"),
      ("Cyber: ключ валидатора, 21 нояб.",1.1,"k"),
      ("UNCX: учёт долей, 14 окт.",0.81,"l"),
      ("Initia: ключи rollup, 10 нояб.",0.615,"k"),
      ("Krystal: сервисы и ордера, 21 нояб.",0.31,"k"),
      ("FlashLoopAdapter: Safe-модуль, 1 окт.",0.31,"l")]
cmap={"l":INK,"k":RED}
fig,ax=plt.subplots(figsize=(7.4,1.75))
names=[d[0] for d in data][::-1]; v=[d[1] for d in data][::-1]; c=[cmap[d[2]] for d in data][::-1]
ax.barh(names,v,color=c,height=.66)
for i,val in enumerate(v):
    ax.text(val+.04,i,(f"{val:.2f}".rstrip("0").rstrip(".")).replace(".",","),va="center",fontsize=8.5,color=INK)
ax.set_xlim(0,3.2); ax.set_xlabel("млн долларов, предварительные оценки",fontsize=8,color=GREY)
for s in ["top","right","left"]: ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,labelsize=9,length=0)
ax.xaxis.grid(True,color=LIGHT,linewidth=.6,linestyle=(0,(2,2))); ax.set_axisbelow(True)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=INK,label="Логика, права доступа, виртуальная машина"),Patch(color=RED,label="Ключи и инфраструктура вокруг контрактов")],
 loc="lower right",frameon=False,fontsize=8.5)
fig.tight_layout(pad=.2); fig.savefig("chart_causes.svg",transparent=True)
print("ok")
