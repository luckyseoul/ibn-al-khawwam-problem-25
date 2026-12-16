# Note I elliptic-curve checks
import sympy as sp, cypari2
from fractions import Fraction as Fr
from math import gcd, log
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
p,w,u,v,r,s,t=sp.symbols('p w u v r s t')
# 1. relation for doubles
f=lambda z: z+3+1/z+2/(z-1)
expr=sp.factor(sp.together(f(r)-f(s)))
print("f(r)-f(s) =",expr)
# with sigma=r+s, p=rs: (p-1)(r-1)(s-1)=2p -> sigma
sig=(p**2-2*p-1)/(p-1)
print("w^2 check:", sp.expand(sp.simplify((sig**2-4*p)*(p-1)**2 - (p**4-8*p**3+10*p**2+1))))
# 2. map to E: u=(w+1+p^2)/(2p^2), v=1+p u(u-1), on w^2=quartic
U=(w+1+p**2)/(2*p**2); V=1+p*U*(U-1)
rel1=sp.simplify(sp.numer(sp.together((U*(U-1)*p**2+2*p-U-2))))
print("u(u-1)p^2+2p-u-2 numerator:", sp.factor(rel1))
relE=sp.numer(sp.together(V**2-(U**3+U**2-2*U+1)))
print("E relation reduces mod quartic:", sp.rem(sp.expand(relE), w**2-(p**4-8*p**3+10*p**2+1), w)==0)
# inverse
pinv=(v-1)/(u*(u-1)); winv=(2*u-1)*pinv**2-1
ok_inv=sp.simplify((winv**2-(pinv**4-8*pinv**3+10*pinv**2+1)).subs(v**2,u**3+u**2-2*u+1))
print("inverse lands on quartic:", sp.simplify(sp.numer(sp.together(sp.expand(winv**2-(pinv**4-8*pinv**3+10*pinv**2+1)))).subs(v**2,u**3+u**2-2*u+1).expand()) )
# example p=33/5
P0=Fr(33,5); W0=(Fr(22,7)-Fr(21,10))*(P0-1)
print("example p,w:",P0,W0, W0**2==P0**4-8*P0**3+10*P0**2+1)
# 3. PARI curve data
E=pari.ellinit([0,1,0,-2,1])
print("disc",E.disc," conductor",pari.ellglobalred(E)[0]," j",E.j)
print("torsion",pari.elltors(E))
print("ellrank",pari.ellrank(E))
print("analytic rank",pari.ellanalyticrank(E))
gens=pari.ellsaturation(E,[[1,1]],200)
print("saturated gens from (1,1):",gens," height (PARI norm.)",pari.ellheight(E,[1,1]))
print("order of (0,1):",pari.ellorder(E,[0,1]))
print("ellisoncurve (1,1),(−2,1):",pari.ellisoncurve(E,[1,1]),pari.ellisoncurve(E,[-2,1]))
print("regulator check: index of <(1,1)> via ellsaturation same point ->", gens)
# 4. inverse map check by reduction mod the cubic in v
num=sp.numer(sp.together(sp.expand(winv**2-(pinv**4-8*pinv**3+10*pinv**2+1))))
print("inverse lands on quartic (remainder mod E):", sp.simplify(sp.rem(sp.expand(num), v**2-(u**3+u**2-2*u+1), v)))
# 5. relation between ellrank generator and (1,1)
print("h(-2,1)/h(1,1) =", pari.ellheight(E,[-2,1])/pari.ellheight(E,[1,1]))
print("(1,1)+(-2,1) =", pari.elladd(E,[1,1],[-2,1]), " (1,1)-(-2,1) =", pari.ellsub(E,[1,1],[-2,1]))
print("BSD:", pari.ellbsd(E))
