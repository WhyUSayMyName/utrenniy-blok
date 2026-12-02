import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import glob, os
for f in glob.glob("/root/.fonts/*.ttf")+glob.glob(os.path.expanduser("~/.fonts/*.ttf")): fm.fontManager.addfont(f)
plt.rcParams["svg.fonttype"]="none"
plt.rcParams["font.family"]="PT Sans Narrow"
INK="#141414"; RED="#A8322A"; GREY="#8C8A84"; LIGHT="#C9C6BE"

# 1. Лид: хронология взлома Chainflip, 20-21 ноября 2026, UTC (отчёт Chainflip, часть 1, 23 ноября)
ev=[("20.11 11:00","валидатор зарегистрирован",1),
    ("21.11 06:41","−122,9 BTC из хранилища",2),
    ("07:10","−520 ETH, 3,2 млн USDC, 0,76 млн USDT",2),
    ("07:41","тревогу поднял человек",0),
    ("08:14","ключи ротированы, 08:31 пауза",0),
    ("11:24","ещё −10,5 BTC старым ключом",2)]
fig,ax=plt.subplots(figsize=(3.3,2.15))
n=len(ev); ax.set_ylim(n-.4,-.6); ax.set_xlim(0,12)
ax.plot([3.0,3.0],[0,n-1],color=INK,lw=1)
for i,(t,l,k) in enumerate(ev):
    c=RED if k==2 else INK
    ax.plot(3.0,i,"o",ms=5 if k<2 else 7,color=c if k else "white",mec=c,zorder=3)
    ax.text(.1,i,t,ha="left",va="center",fontsize=8.5,color=c,fontweight="bold" if k==2 else "normal")
    ax.text(3.6,i,l,ha="left",va="center",fontsize=8.5,color=c,fontweight="bold" if k==2 else "normal")
ax.axis("off"); fig.tight_layout(pad=.2); fig.savefig("chart_lead.svg",transparent=True)

# 2. Полоса 2: ноябрьские инциденты, млн долларов; l = логика/проверки, k = ключи, u = причина не раскрыта
data=[("Abraxas Capital: API-ключ на Lighter",15.5,"k"),
      ("Wagyu ($XMR1)",13.5,"u"),
      ("Chainflip: доли ключей валидаторов, 21.11",12.6,"k"),
      ("Keplr Wallet",6.01,"u"),
      ("IBS",5.71,"u"),
      ("Fusionist / Endurance: ключ минтера, 22.11",5.7,"k"),
      ("Kava Lend: индекс процентов, 14.11",3.76,"l"),
      ("K3Capital",3.43,"u"),
      ("Ankr: квитанции вывода, 9.11",0.30,"l")]
cmap={"l":INK,"k":RED,"u":LIGHT}
fig,ax=plt.subplots(figsize=(7.4,1.8))
names=[d[0] for d in data][::-1]; v=[d[1] for d in data][::-1]; c=[cmap[d[2]] for d in data][::-1]
ax.barh(names,v,color=c,height=.68)
for i,val in enumerate(v):
    ax.text(val+.25,i,(f"{val:.2f}".rstrip("0").rstrip(".")).replace(".",","),va="center",fontsize=8.5,color=INK)
ax.set_xlim(0,18.5); ax.set_xlabel("млн долларов, предварительные оценки",fontsize=8,color=GREY)
for s_ in ["top","right","left"]: ax.spines[s_].set_visible(False)
ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,labelsize=9,length=0)
ax.xaxis.grid(True,color=LIGHT,linewidth=.6,linestyle=(0,(2,2))); ax.set_axisbelow(True)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=RED,label="Ключи и доступ"),Patch(color=INK,label="Логика и проверки в коде"),Patch(color=LIGHT,label="Причина в источниках не раскрыта")],
 loc="lower right",frameon=False,fontsize=8.5)
fig.tight_layout(pad=.2); fig.savefig("chart_causes.svg",transparent=True)
print("ok")
