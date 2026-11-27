import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import glob
for f in glob.glob("/root/.fonts/*.ttf")+glob.glob(__import__("os").path.expanduser("~/.fonts/*.ttf")): fm.fontManager.addfont(f)
plt.rcParams["svg.fonttype"]="none"
plt.rcParams["font.family"]="PT Sans Narrow"
INK="#141414"; RED="#A8322A"; GREY="#8C8A84"; LIGHT="#C9C6BE"
def style(ax):
    for s in ["top","right","left"]: ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,labelsize=9,length=0)
    ax.xaxis.grid(True,color=LIGHT,linewidth=.6,linestyle=(0,(2,2))); ax.set_axisbelow(True)

# 1. Lead: куда делись деньги Binance
fig,ax=plt.subplots(figsize=(3.3,2.5))
labels=["Украдено 29 октября","Выделила биржа","Заморожено эмитентами","В BTC и ETH, не заморожено","Возвращено"]
vals=[6.3,6.34,2.85,1.9,0.032]
cols=[INK,GREY,LIGHT,RED,INK]
y=range(len(vals))[::-1]
ax.barh(list(y),vals,color=cols,height=.62)
ax.barh([2],[2.6],color=GREY,height=.62,alpha=.0)
ax.plot([2.6,2.6],[2-.31,2+.31],color=INK,lw=.8)
txt=["6,3","6,34","2,6–2,85","≈1,9","0,03"]
for yi,v,t in zip(y,vals,txt): ax.text(v+.12,yi,t,va="center",fontsize=9,color=INK,fontweight="bold")
ax.set_yticks(list(y)); ax.set_yticklabels(labels,fontsize=9)
ax.set_xlim(0,7.6); ax.set_xticks([0,2,4,6]); ax.set_xlabel("млрд долларов",fontsize=8,color=GREY)
style(ax); fig.tight_layout(pad=.2); fig.savefig("chart_binance.svg",transparent=True)

# 2. Хроника взломов ноября
data=[("Chainflip",12.6,"k"),("Kava Lend",3.7,"l"),("Arcus Perps",2.23,"l"),("ACryptoS",.665,"m"),("Initia",.615,"k"),
("TENDRIL",.55,"l"),("Sovryn Dex",.539,"u"),("Premia V3",.437,"l"),("Ankr Bridge",.3045,"m"),("Edel",.3,"u"),("Rujira",.2,"l"),("LiquidCore",.137,"k")]
cmap={"l":INK,"k":RED,"m":GREY,"u":LIGHT}
fig,ax=plt.subplots(figsize=(7.4,2.05))
names=[d[0] for d in data][::-1]; v=[d[1] for d in data][::-1]; c=[cmap[d[2]] for d in data][::-1]
ax.barh(names,v,color=c,height=.66)
for i,val in enumerate(v):
    ax.text(val+.15,i,(f"{val:.2f}".rstrip("0").rstrip(".")).replace(".",","),va="center",fontsize=8.5,color=INK)
ax.set_xlim(0,14); ax.set_xlabel("млн долларов",fontsize=8,color=GREY); style(ax)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=INK,label="Логика и арифметика"),Patch(color=RED,label="Ключи и инфраструктура"),
 Patch(color=GREY,label="Проверка ввода и сообщений"),Patch(color=LIGHT,label="Причина не раскрыта")],
 loc="lower right",frameon=False,fontsize=8.5)
fig.tight_layout(pad=.2); fig.savefig("chart_hacks.svg",transparent=True)
print("ok")
