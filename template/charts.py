import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import glob, os
for f in glob.glob("/root/.fonts/*.ttf")+glob.glob(os.path.expanduser("~/.fonts/*.ttf")): fm.fontManager.addfont(f)
plt.rcParams["svg.fonttype"]="none"
plt.rcParams["font.family"]="PT Sans Narrow"
INK="#141414"; RED="#A8322A"; GREY="#8C8A84"; LIGHT="#C9C6BE"

# 1. Lead: хронология атаки на K3 Capital, 18 ноября 2026, UTC (rekt.news, 25 ноября)
ev=[("12:14","деплой контракта атакующего",0),
    ("12:25","первый вывод",1),
    ("12:26","подключился MEV-бот",1),
    ("12:32","выведено 99,9% (7,5 мин)",2),
    ("13:05","пауза K3",0),
    ("13:24","war room с SEAL 911",0),
    ("13:59","Liquity: V2 не затронута",0)]
fig,ax=plt.subplots(figsize=(3.3,2.3))
n=len(ev); ax.set_ylim(n-.4,-.6); ax.set_xlim(0,10)
ax.plot([1.2,1.2],[0,n-1],color=INK,lw=1)
for i,(t,l,k) in enumerate(ev):
    c=RED if k==2 else INK
    ax.plot(1.2,i,"o",ms=5 if k<2 else 7,color=c if k else "white",mec=c,zorder=3)
    ax.text(.2,i,t,ha="left",va="center",fontsize=8.5,color=c,fontweight="bold" if k==2 else "normal")
    ax.text(1.9,i,l,ha="left",va="center",fontsize=8.5,color=c,fontweight="bold" if k==2 else "normal")
ax.axis("off"); fig.tight_layout(pad=.2); fig.savefig("chart_k3.svg",transparent=True)

# 2. Полоса 2: три ноябрьских взлома EVM по корневой причине
items=[("Lighter","повторный nonce в подписи: ключ вычислен\n(разбор rekt 23 нояб.)",10.39,INK),
       ("Pots Money (IBS)","чеканка привилегированным аккаунтом\n(29 нояб.)",5.71,RED),
       ("K3 Capital (sBOLD)","логика контракта: нет проверки списания\n(атака 18 нояб., разбор 25 нояб.)",3.43,GREY)]
fig,ax=plt.subplots(figsize=(7.4,1.3))
y=[2,1,0]
for yi,(n,r,v,c) in zip(y,items):
    ax.barh(yi,v,height=.55,color=c)
    ax.text(v+.15,yi,f"${v:.2f} млн".replace(".",","),va="center",fontsize=9.5,fontweight="bold",color=INK)
    ax.text(13.5,yi,r,va="center",fontsize=8,color=INK)
ax.set_yticks(y); ax.set_yticklabels([i[0] for i in items],fontsize=9.5)
ax.set_xlim(0,22); ax.set_xticks([0,2,4,6,8,10]); ax.set_xticklabels(["0","2","4","6","8","10"])
for s in ["top","right","left"]: ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(INK); ax.spines["bottom"].set_bounds(0,10)
ax.tick_params(colors=INK,labelsize=8.5,length=0)
ax.set_xlabel("потери, млн долларов",fontsize=8,color=GREY,loc="left")
fig.tight_layout(pad=.2); fig.savefig("chart_causes.svg",transparent=True)
print("ok")
