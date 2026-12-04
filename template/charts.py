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

# 1. Лид: биткоин 3 декабря 2026, тыс. долларов UTC (P. Pillitteri; CoinGecko)
fig,ax=plt.subplots(figsize=(3.3,1.6))
n=["Открытие дня","Дно, 12:00","Вечер, 22:41"][::-1]; v=[58.9,50.9,53.8][::-1]; col=[GREY,RED,INK][::-1]
ax.barh(n,v,color=col,height=.62)
for i,val in enumerate(v): ax.text(val+.8,i,fmt(val),va="center",fontsize=9,color=INK)
ax.set_xlim(0,68); ax.set_xlabel("тыс. долларов, ось от нуля",fontsize=8,color=GREY)
for s_ in ["top","right","left"]: ax.spines[s_].set_visible(False)
ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,labelsize=8.5,length=0)
ax.xaxis.grid(True,color=LIGHT,linewidth=.6,linestyle=(0,(2,2))); ax.set_axisbelow(True)
fig.tight_layout(pad=.2); fig.savefig("chart_lead.svg",transparent=True)

# 2. Полоса 2: три случая 13.11-3.12, млн долларов
data=[("Hydration: подмена источника цены, 3.12",2.23,RED),
      ("Reental: апгрейд прокси, 18.11",0.454,RED),
      ("Pool Party: запись позиций, 13.11",0.215,INK)]
fig,ax=plt.subplots(figsize=(7.4,1.25))
n=[d[0] for d in data][::-1]; v=[d[1] for d in data][::-1]; col=[d[2] for d in data][::-1]
ax.barh(n,v,color=col,height=.62)
for i,val in enumerate(v): ax.text(val+.03,i,fmt(val),va="center",fontsize=8.5,color=INK)
ax.set_xlim(0,2.9); ax.set_xlabel("млн долларов",fontsize=8,color=GREY)
for s_ in ["top","right","left"]: ax.spines[s_].set_visible(False)
ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,labelsize=9,length=0)
ax.xaxis.grid(True,color=LIGHT,linewidth=.6,linestyle=(0,(2,2))); ax.set_axisbelow(True)
ax.legend(handles=[Patch(color=INK,label="Логика и учёт"),Patch(color=RED,label="Привилегированные действия")],loc="lower right",frameon=False,fontsize=8.5)
fig.tight_layout(pad=.2); fig.savefig("chart_causes.svg",transparent=True)
print("ok")
