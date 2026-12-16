# Independent check of Note I computations.
from fractions import Fraction as Fr
from math import gcd, pi, gamma, isqrt
import sys
def f(r): return r+3+1/r+2/(r-1)
def t_ab(a,b):
    n=a**3+2*a*a*b-b**3; d=a*b*(a-b); g=gcd(n,d); return n//g, d//g
# example
print("f(22/7) =",f(Fr(22,7)),"  f(21/10) =",f(Fr(21,10)))
A=899
for x,y in ((682,217),(609,290)):
    print(x,y,x+y, Fr(A,x)+Fr(A,y)+Fr(A,x-y), Fr(x,y))
# formula (1) and den formula on random pairs
import random
for _ in range(20000):
    a=random.randint(2,10**6); b=random.randint(1,a-1)
    if gcd(a,b)!=1: continue
    t=f(Fr(a,b)); n,d=t_ab(a,b)
    assert t==Fr(n,d) and d==a*b*(a-b)//gcd(a-b,2), (a,b)
print("formula (1) and den(t) checked on random coprime pairs")
# sharpness example
r1,r2=Fr(33436,3723),Fr(35241,27649)
print("sharpness:", f(r1), f(r2), f(r1)==f(r2), "gcd(den,2310)=",gcd(f(r1).denominator,2310))
def enum(B):
    seen={}; nr=0
    b=1
    while b*b<=2*B:
        d=1
        while b*d*(b+d)<=2*B:
            if gcd(b,d)==1:
                a=b+d; den=a*b*d//gcd(d,2)
                if den<=B:
                    nr+=1; key=t_ab(a,b); seen.setdefault(key,[]).append((a,b))
            d+=1
        b+=1
    return nr,seen
I=gamma(1/3)**2/gamma(2/3)
C=(2+2**(2/3))/pi**2*I
print("C =",C)
for B in (10**3,10**4,10**5,10**6,10**7):
    nr,seen=enum(B); nv=len(seen)
    dbl=[(k,v) for k,v in seen.items() if len(v)>1]
    print(f"B={B}: ratios={nr} values={nv} doubles={[(f'{k[0]}/{k[1]}',v) for k,v in dbl]}  (N-CB^(2/3))/sqrt(B)={(nv-C*B**(2/3))/B**0.5:.4f}")
