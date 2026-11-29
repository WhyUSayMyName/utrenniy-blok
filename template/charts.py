import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import glob, os
for f in glob.glob("/root/.fonts/*.ttf")+glob.glob(os.path.expanduser("~/.fonts/*.ttf")): fm.fontManager.addfont(f)
plt.rcParams["svg.fonttype"]="none"
plt.rcParams["font.family"]="PT Sans Narrow"
INK="#141414"; RED="#A8322A"; GREY="#8C8A84"; LIGHT="#C9C6BE"
def style(ax):
    for s in ["top","right","left"]: ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(INK); ax.tick_params(colors=INK,labelsize=9,length=0)
    ax.xaxis.grid(True,color=LIGHT,linewidth=.6,linestyle=(0,(2,2))); ax.set_axisbelow(True)

# 1. Lead: цена операций до и после переоценки газа (замеры EELS, README ethereum/glamsterdam-gas-invariants)
ops=["Запись в пустой слот","Перевод ETH на пустой адрес","CREATE на пустой адрес","EIP-7702, пустой аккаунт","Код, газ за байт"]
old=[22100,25000,32000,25000,200]
new=[110020,183600,195600,235606,1530]
fig,ax=plt.subplots(figsize=(3.3,2.45))
import numpy as np
y=np.arange(len(ops))[::-1]
h=.34
ax.barh(y+h/2,old,height=h,color=LIGHT,label="Osaka (сейчас)")
ax.barh(y-h/2,new,height=h,color=RED,label="Amsterdam")
for yi,o,n in zip(y,old,new):
    ax.text(o*1.12,yi+h/2,f"{o:,}".replace(","," "),va="center",fontsize=8,color=INK)
    ax.text(n*1.12,yi-h/2,f"{n:,}".replace(","," "),va="center",fontsize=8,color=INK,fontweight="bold")
ax.set_xscale("log"); ax.set_xlim(100,2e6)
ax.set_xticks([100,1000,10000,100000]); ax.set_xticklabels(["100","1 тыс.","10 тыс.","100 тыс."])
ax.minorticks_off()
ax.set_yticks(y); ax.set_yticklabels(ops,fontsize=8.5)
ax.set_xlabel("газ, логарифмическая шкала",fontsize=8,color=GREY)
ax.legend(loc="lower right",frameon=False,fontsize=8,bbox_to_anchor=(1.0,0.0))
style(ax); fig.tight_layout(pad=.2); fig.savefig("chart_gas.svg",transparent=True)

# 2. Хроника Glamsterdam
import datetime as dt
D=dt.date
fig,ax=plt.subplots(figsize=(7.4,1.8))
ax.set_xlim(D(2026,9,28),D(2027,6,5)); ax.set_ylim(-2.1,2.3)
ax.axhline(0,color=INK,lw=1.2)
past=[(D(2026,10,6),"6 окт. Форк на Sepolia,\nлимит газа около 200 млн",1.0),
      (D(2026,10,22),"22 окт. ChainSecurity: Hoodi отложен,\nнайдено 13 примеров",-1.0),
      (D(2026,11,19),"19 нояб. Созвон ACD:\nвозможен сдвиг на май",1.0)]
plan=[(D(2026,12,15),"сер. дек. Hoodi (план);\nфиксы у 3 проектов",-1.0),
      (D(2027,1,10),"10 янв. срок у\nостальных проектов",1.0),
      (D(2027,1,15),"сер. янв. самый ранний\nмейннет",-1.55)]
for d,t,l in past:
    ax.plot([d,d],[0,l*.75],color=INK,lw=.8); ax.plot(d,0,"o",color=INK,ms=5)
    ax.text(d,l*.8,t,ha="left" if l>0 else "left",va="bottom" if l>0 else "top",fontsize=8,color=INK)
for d,t,l in plan:
    ax.plot([d,d],[0,l*.75],color=RED,lw=.8); ax.plot(d,0,"o",mfc="white",mec=RED,ms=5)
    ax.text(d,l*.8 if l>0 else l*.62,t,ha="left",va="bottom" if l>0 else "top",fontsize=8,color=RED)
ax.axvspan(D(2027,2,20),D(2027,3,10),ymin=.42,ymax=.58,color=GREY,alpha=.55,lw=0)
ax.text(D(2027,2,18),.2,"кон. фев. – нач. мар.:\nесли решат в январе",ha="left",va="bottom",fontsize=8,color=INK)
ax.axvspan(D(2027,4,1),D(2027,5,31),ymin=.42,ymax=.58,color=RED,alpha=.8,lw=0)
ax.text(D(2027,4,1),-.45,"апр. – май 2027:\nесли менять спецификацию",ha="left",va="top",fontsize=8,color=RED)
ax.set_yticks([])
import matplotlib.dates as md
ax.xaxis.set_major_locator(md.MonthLocator()); ax.xaxis.set_major_formatter(md.DateFormatter("%b"))
mon={"Oct":"окт","Nov":"ноя","Dec":"дек","Jan":"янв","Feb":"фев","Mar":"мар","Apr":"апр","May":"май","Jun":"июн","Sep":"сен"}
ax.set_xticklabels([mon.get(t.get_text(),t.get_text()) for t in ax.get_xticklabels()]) if False else None
for s in ["top","right","left"]: ax.spines[s].set_visible(False)
ax.spines["bottom"].set_visible(False)
ax.tick_params(colors=INK,labelsize=8.5,length=0,pad=2)
ax.xaxis.set_ticks_position("bottom")
fig.tight_layout(pad=.2)
fig.canvas.draw()
labs=[t.get_text() for t in ax.get_xticklabels()]
ax.set_xticklabels([mon.get(l,l) for l in labs])
fig.savefig("chart_timeline.svg",transparent=True)
print("ok")
