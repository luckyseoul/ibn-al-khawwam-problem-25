# generate doubles from E(Q) = <P> + <T>, check denominators, divisibility by 6, height growth
import cypari2
from fractions import Fraction as Fr
from math import log, gcd, isqrt, sqrt
pari=cypari2.Pari(); pari.allocatemem(10**9)
E=pari.ellinit([0,1,0,-2,1]); P=[1,1]; T=[0,1]
def fr(x): x=pari(x); return Fr(int(pari.numerator(x)),int(pari.denominator(x)))
def f(r): return r+3+1/r+2/(r-1)
def issq(q): return q>=0 and isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator
res=[]
for j in range(3):
    Tj=pari.ellmul(E,T,j)
    for n in range(-12,13):
        Q=pari.elladd(E,pari.ellmul(E,P,n),Tj)
        if len(Q)==1: continue
        u,v=fr(Q[0]),fr(Q[1])
        if u in (0,1): continue
        p=(v-1)/(u*(u-1)); w=(2*u-1)*p*p-1
        if p<=1: continue
        r=(p*p-2*p-1+w)/(2*(p-1)); s=(p*p-2*p-1-w)/(2*(p-1))
        if not (r>1 and s>1 and r!=s): continue
        assert r*s==p and f(r)==f(s)
        t=f(r); res.append((n,j,r,s,t))
H=float(pari.ellheight(E,P))  # PARI
# paper normalization: h(u(Q)) = 2*hhat(Q)+O(1) ; estimate from large n
hu=lambda n: log(max(abs(fr(pari.ellmul(E,P,n)[0]).numerator),fr(pari.ellmul(E,P,n)[0]).denominator))
print("PARI height(P) =",H, "  h(u(nP))/(2n^2) for n=20,40:", hu(20)/800, hu(40)/3200)
Hp=hu(40)/3200
seen=set()
for n,j,r,s,t in sorted(res,key=lambda z:z[4].denominator):
    if t in seen: continue
    seen.add(t)
    q=t.denominator
    print(f"n={n:3d} j={j} r={r} s={s} den={q} 6|den:{q%6==0} logden/(6Hn^2)={log(q)/(6*Hp*n*n) if n else float('nan'):.3f}")
