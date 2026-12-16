# Figures for "Two rational splits in Ibn al-Khawwam's Problem 25".
import math, pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fractions import Fraction as Fr
INK="#162e43"; TEAL="#076b67"; AMBER="#c2780a"; SOFT="#58687a"
plt.rcParams.update({"font.family":"DejaVu Sans","axes.edgecolor":INK,"axes.labelcolor":INK,
    "xtick.color":INK,"ytick.color":INK,"text.color":INK,"axes.spines.top":False,"axes.spines.right":False})
out=pathlib.Path(__file__).parent
f=lambda r: r+3+1/r+2/(r-1)
t=Fr(17081,2310)

# Figure 1: the target as a function of the ratio, with the two splits of 899
fig,ax=plt.subplots(figsize=(7.5,4.2),dpi=160)
rs=[1+0.002*i for i in range(15,4000)]
ax.plot(rs,[f(r) for r in rs],color=INK,lw=2)
ax.axhline(float(t),color=AMBER,lw=1.2,ls="--")
for r,lab,pos in ((Fr(21,10),"r = 21/10\n899 = 609 + 290",(1.25,6.35)),(Fr(22,7),"r = 22/7\n899 = 682 + 217",(3.7,6.35))):
    ax.plot(float(r),float(t),"o",color=TEAL,ms=8,zorder=5)
    ax.annotate(lab,(float(r),float(t)),xytext=pos,textcoords="data",ha="left",color=TEAL,fontsize=9,
                arrowprops=dict(arrowstyle="-",color=TEAL,lw=0.8))
# minimum
import numpy as np
xs=np.linspace(1.05,6,20000); ys=xs+3+1/xs+2/(xs-1); i=ys.argmin()
ax.plot(xs[i],ys[i],"o",color=SOFT,ms=5); ax.annotate(f"minimum {ys[i]:.3f}",(xs[i],ys[i]),xytext=(2.15,6.85),textcoords="data",color=SOFT,fontsize=8)
ax.text(8.9,float(t)+0.12,"target 17081/2310",ha="right",color=AMBER,fontsize=9)
ax.set_xlim(1,9); ax.set_ylim(6,11.5)
ax.set_xlabel("ratio r = x / y of the two parts"); ax.set_ylabel("target  A/x + A/y + A/(x−y)")
ax.set_title("Two different splits giving the same target",loc="left",fontsize=12,fontweight="bold")
fig.tight_layout(); fig.savefig(out/"fig1_two_splits.png"); plt.close(fig)

# Figure 2: counts of attainable targets and of doubles (exact counts from scripts/splits-out.txt)
B=[1e3,1e4,1e5,1e6,1e7]; N=[149,771,3738,17964,85326]; D=[0,1,1,1,1]
C=1.926412079046134; muU=0.0657; H=0.26013
fig,(a1,a2)=plt.subplots(1,2,figsize=(9,3.8),dpi=160)
Bs=np.logspace(3,7,100)
a1.loglog(Bs,C*Bs**(2/3),color=TEAL,lw=1.5,label="C·B^(2/3)")
a1.loglog(B,N,"o",color=INK,label="exact count")
a1.set_xlabel("denominator bound B"); a1.set_ylabel("attainable targets N(B)"); a1.legend(frameon=False,fontsize=9)
a1.set_title("Attainable targets",loc="left",fontweight="bold",fontsize=11)
Bl=np.logspace(3,20,200)
a2.semilogx(Bl,3*muU*np.sqrt(np.log(Bl)/(6*H)),color=TEAL,lw=1.5,label="main term 3µ(U)·√(log B / 6ĥ(P))")
a2.step([1e3,2310,1e7],[0,1,1],where="post",color=INK,lw=1.5); a2.plot(B,D,"o",color=INK,label="exact count")
a2.axvline(3698740440564,color=AMBER,ls=":",lw=1); a2.text(3698740440564*1.5,0.15,"the note's second example\n(den 3 698 740 440 564)",color=AMBER,fontsize=8)
a2.set_ylim(0,2.2); a2.set_xlabel("denominator bound B"); a2.set_ylabel("targets with two splits D(B)")
a2.set_title("Doubles grow like √log B",loc="left",fontweight="bold",fontsize=11); a2.legend(frameon=False,fontsize=8,loc="upper left")
fig.tight_layout(); fig.savefig(out/"fig2_counts.png"); plt.close(fig)
print("ok")
