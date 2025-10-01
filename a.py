import math
a,b,c=map(int,input().split())
x=(-b+math.sqrt(b**2-4*a*c))/(2*a) 
y=(-b-math.sqrt(b**2-4*a*c))/(2*a)
if b**2-4*a*c>0:
    print(f"兩組解{x : .2f}{y: .2f}")
elif b**2-4*a*c==0:
    print(f"一組解{x: .2f}")
else:
    print("無解")        