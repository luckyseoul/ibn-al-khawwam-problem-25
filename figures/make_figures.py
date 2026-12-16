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

# Figure 0: what the problem asks, drawn for A = 899
fig,axs=plt.subplots(2,1,figsize=(9,3.6),dpi=160)
for ax,(x,y) in zip(axs,((682,217),(609,290))):
    d=x-y
    ax.barh(1,x,color=TEAL,height=0.55); ax.barh(1,y,left=x,color=AMBER,height=0.55)
    ax.text(x/2,1,f"x = {x}",ha="center",va="center",color="white",fontweight="bold")
    ax.text(x+y/2,1,f"y = {y}",ha="center",va="center",color="white",fontweight="bold")
    ax.barh(0.3,d,color=SOFT,height=0.4); ax.text(d/2,0.3,f"x − y = {d}",ha="center",va="center",color="white",fontsize=9)
    q=f"899/{x} + 899/{y} + 899/{d} = 17081/2310 ≈ 7.394"
    ax.text(905,0.65,q,va="center",fontsize=9.5,color=INK)
    ax.set_xlim(0,1600); ax.set_ylim(0,1.4); ax.axis("off")
axs[0].set_title("Cut 899 into two parts, divide 899 by each part and by their difference, then add",loc="left",fontweight="bold",fontsize=11)
fig.tight_layout(); fig.savefig(out/"fig0_the_problem.png"); plt.close(fig)

# Figure 3: the elliptic curve behind the doubles
import cypari2
pari=cypari2.Pari()
E=pari.ellinit([0,1,0,-2,1]); P=pari('[1,1]'); T=pari('[0,1]')
def valid(Q):
    if len(Q)==1: return False
    u=Fr(str(Q[0])); v=Fr(str(Q[1]))
    if u*(u-1)==0: return False
    p=(v-1)/(u*(u-1))
    if p<=1: return False
    w=(2*u-1)*p*p-1
    r=(p*p-2*p-1+w)/(2*(p-1)); s=(p*p-2*p-1-w)/(2*(p-1))
    return r>1 and s>1 and r!=s
fig,ax=plt.subplots(figsize=(7.5,5),dpi=160)
us=np.linspace(-2.2,3.2,4000); rhs=us**3+us**2-2*us+1; m=rhs>=0
ax.plot(us[m],np.sqrt(rhs[m]),color=INK,lw=1.6); ax.plot(us[m],-np.sqrt(rhs[m]),color=INK,lw=1.6)
pts_ok=[];pts_bad=[]
for n in range(-6,7):
    for j in range(3):
        Q=pari.elladd(E,pari.ellmul(E,P,n),pari.ellmul(E,T,j))
        if len(Q)==1: continue
        u,v=float(Q[0]),float(Q[1])
        if abs(u)>3.2 or abs(v)>6: continue
        (pts_ok if valid(Q) else pts_bad).append((u,v))
if pts_bad: ax.scatter(*zip(*pts_bad),s=22,color=SOFT,zorder=4,label="rational point, no valid pair")
if pts_ok: ax.scatter(*zip(*pts_ok),s=60,color=AMBER,zorder=5,label="rational point giving two splits")
ax.set_xlim(-2.3,3.3); ax.set_ylim(-6,6); ax.axhline(0,color=GREY if 'GREY' in globals() else "#c9d1d8",lw=0.5)
ax.set_xlabel("u"); ax.set_ylabel("v"); ax.legend(frameon=False,fontsize=9,loc="upper left")
ax.set_title("v² = u³ + u² − 2u + 1: every double target is a point on this curve",loc="left",fontweight="bold",fontsize=11)
fig.tight_layout(); fig.savefig(out/"fig3_curve.png"); plt.close(fig)
print("ok2", len(pts_ok), len(pts_bad))
