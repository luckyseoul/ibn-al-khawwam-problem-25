# estimate mu(U): fraction of E(R) (normalized Haar) giving valid ordered pairs r != s > 1, p > 1
import cypari2
pari=cypari2.Pari()
E=pari.ellinit([0,1,0,-2,1]); om=pari.ellperiods(E)[0]
N=200000; good=0
for i in range(1,N):
    z=pari(i)/N*om
    Q=pari.ellztopoint(E,z)
    if len(Q)==1: continue
    u=float(pari.real(Q[0])); v=float(pari.real(Q[1]))
    if abs(u*(u-1))<1e-12: continue
    p=(v-1)/(u*(u-1))
    if p<=1: continue
    w=(2*u-1)*p*p-1
    r=(p*p-2*p-1+w)/(2*(p-1)); s=(p*p-2*p-1-w)/(2*(p-1))
    if r>1 and s>1 and abs(r-s)>0: good+=1
mu=good/N
import math
H=0.5205306938826743/2
print("mu(U) ~",mu)
for B in (1e4,1e7,1e20,1e100):
    print(f"B={B:g}: predicted D(B) ~ {3*mu*math.sqrt(math.log(B)/(6*H)):.2f}")
