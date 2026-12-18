#!/usr/bin/env python3
"""Public geometry only. Exact integer/rational arithmetic; no Q dependencies."""
from itertools import product, combinations
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from math import gcd, isqrt
from functools import reduce
import argparse, csv, json

P=list(product((-1,1),repeat=3))+[tuple(s if i==j else 0 for j in range(3)) for i in range(3) for s in (-1,1)]+[(0,0,0)]
E=list(combinations(range(15),2))
A=[(i,j,k) for i in range(15) for j,k in combinations([v for v in range(15) if v!=i],2)]
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def q(u,W): return sum(F(x*x,4)*w for x,w in zip(u,W))
def group(i,j): return 'outer' if j<8 else 'inner' if i>=8 else 'cross'
def inv(W):
 x,y,z=W; return x+y+z,x*y+x*z+y*z,x*y*z
def moments(W):
 vals=[q(sub(P[i],P[j]),W) for i,j in E]; return tuple(sum(x**k for x in vals) for k in (1,2,3))
def formula(W):
 t,u,v=inv(W); return F(75*t,2),F(225*t*t-230*u,8),F(825*t**3-1425*t*u+405*v,32)
def inverse(S):
 s2,s4,s6=S; t=2*s2/75; u=(225*t*t-8*s4)/230; v=(32*s6-825*t**3+1425*t*u)/405; return t,u,v
def plane(i,j,k):
 n=cross(sub(P[j],P[i]),sub(P[k],P[i]));
 if not any(n): return None
 h=(*n,-dot(n,P[i])); g=reduce(gcd,map(abs,h)); h=tuple(v//g for v in h)
 return h if next(v for v in h if v)>0 else tuple(-v for v in h)
def rank2(pts):
 v=[sub(p,pts[0]) for p in pts[1:]]
 return 0 if not any(any(p) for p in v) else 2 if any(any(cross(a,b)) for a,b in combinations(v,2)) else 1
def angle(i,j,k,W):
 u,v=sub(P[j],P[i]),sub(P[k],P[i]); a,b=q(u,W),q(v,W)
 if a*b==0:return ('undefined','')
 d=sum(F(x*y,4)*w for x,y,w in zip(u,v,W)); return ((d>0)-(d<0),d*d/(a*b))
def verify(limit,out):
 out.mkdir(parents=True,exist_ok=True)
 def write(name,head,rows):
  with (out/name).open('w',encoding='utf-8',newline='') as f:
   w=csv.writer(f);w.writerow(head);w.writerows(rows)
 assert len(P)==15 and len(E)==105 and len(A)==1365
 ds=[tuple(F(abs(v),2) for v in sub(P[i],P[j])) for i,j in E]
 assert Counter(group(i,j) for i,j in E)=={'outer':28,'inner':21,'cross':56}
 assert Counter(sum(v!=0 for v in d) for d in ds)=={1:21,2:48,3:36}
 for i in range(3):
  assert Counter(d[i] for d in ds)=={0:30,F(1,2):50,1:25}
  for j in range(3):
   if i!=j:
    assert Counter((d[i],d[j]) for d in ds)=={(F(k,2),F(l,2)):n for k,row in enumerate([[7,14,9],[14,28,8],[9,8,8]]) for l,n in enumerate(row)}
    assert sum(d[i]**2*d[j]**2 for d in ds)==F(55,4)
    assert sum(d[i]**4*d[j]**2 for d in ds)==F(175,16)
 assert sum(d[0]**2*d[1]**2*d[2]**2 for d in ds)==F(45,8)
 planes={h:tuple(i for i,p in enumerate(P) if dot(h[:3],p)+h[3]==0) for h in {plane(*t) for t in combinations(range(15),3)}-{None}}
 planes={h:ids for h,ids in sorted(planes.items()) if len(ids)>=4}; H=list(planes)
 assert len(H)==23 and Counter(map(len,planes.values()))=={5:9,6:8,7:6}
 assert Counter(i for ids in planes.values() for i in ids)=={i:9 for i in range(15)}
 mult=Counter(e for ids in planes.values() for e in combinations(ids,2))
 assert Counter(mult.values())=={2:24,3:36,4:45}
 junctions=[]
 for a,b in combinations(range(len(H)),2):
  common=sorted(set(planes[H[a]])&set(planes[H[b]])); parallel=not any(cross(H[a][:3],H[b][:3])); junctions.append((a,b,int(parallel),len(common),' '.join(map(str,common))))
 assert Counter(r[3] for r in junctions)=={0:13,1:42,2:96,3:102}
 assert sum(r[2] for r in junctions)==13 and all(r[2]==(r[3]==0) for r in junctions)
 write('points.csv',['id','u','v','w'],[(i,*p) for i,p in enumerate(P)])
 write('planes.csv',['id','normal_u','normal_v','normal_w','constant','address_ids'],[(i,*h,' '.join(map(str,planes[h]))) for i,h in enumerate(H)])
 write('plane_junctions.csv',['plane_1','plane_2','parallel','shared_addresses','ids'],junctions)
 W=(81,100,121)
 write('segments_m10.csv',['i','j','du','dv','dw','group','L2','L4','L6','plane_multiplicity'],[(i,j,*sub(P[i],P[j]),group(i,j),*[str(q(sub(P[i],P[j]),W)**k) for k in (1,2,3)],mult[i,j]) for i,j in E])
 classes=Counter(angle(*t,(1,1,1)) for t in A); assert len(classes)==17
 write('angle_classes.csv',['cos_sign','cos_squared','count'],[(s,str(q2),n) for (s,q2),n in sorted(classes.items(),key=lambda t:(-t[0][0],-t[0][1] if t[0][0]>=0 else t[0][1]))])
 write('angles_cube.csv',['vertex','end_1','end_2','cos_sign','cos_squared'],[(*t,*angle(*t,(1,1,1))) for t in A])
 write('angles_m10.csv',['vertex','end_1','end_2','cos_sign','cos_squared'],[(*t,*angle(*t,W)) for t in A])
 collapse=[]
 for dim in (3,2,1,0):
  w=tuple(int(i<dim) for i in range(3)); pos=[tuple(x*y for x,y in zip(p,w)) for p in P]; z=sum(q(sub(P[i],P[j]),w)==0 for i,j in E); a=sum(angle(*t,w)[0]!='undefined' for t in A); r=Counter(rank2([pos[i] for i in ids]) for ids in planes.values()); collapse.append([dim,len(set(pos)),105-z,z,a,1365-a,r[2],r[1],r[0]])
 assert collapse==[[3,15,105,0,1365,0,23,0,0],[2,9,98,7,1186,179,15,8,0],[1,3,75,30,675,690,0,20,3],[0,1,0,105,0,1365,0,0,23]]
 write('collapse.csv',['dimension','positions','nonzero_pairs','zero_pairs','defined_angles','undefined_angles','plane_images','line_images','point_images'],collapse)
 rows=[]
 for m in range(2,limit+1):
  a,b,c=m-1,m,m+1; x,y,z=a*a,b*b,c*c; d,f,g,h=x+y,x+z,y+z,x+y+z; t,u,v=inv((x,y,z)); S=moments((x,y,z)); assert S==formula((x,y,z)); assert inverse(S)==(t,u,v)==(3*m*m+2,3*m**4+1,(m**3-m)**2)
  assert S==(F(225*m*m+150,2),F(1335*m**4+2700*m*m+670,8),F(9855*m**6+35190*m**4+25830*m*m+3750,32))
  assert m*m<d<4*m*m and m*m<g<4*m*m and g-d==4*m
  flags=[int(isqrt(s)**2==s) for s in (d,f,g,h)]; assert not(flags[0] and flags[2]); assert a*b*c==m**3-m and 2*(a*b+a*c+b*c)==6*m*m-2
  rows.append([m,a,b,c,x,y,z,d,f,g,h,a*b*c,2*(a*b+a*c+b*c),t,u,v,*map(str,S),*flags])
 write('parameter_cases.csv',['m','a','b','c','a2','b2','c2','d2','f2','g2','h2','volume','area','T','U','V','S2','S4','S6','d_integer','f_integer','g_integer','h_integer'],rows)
 # Section 5.2: exact symmetric identity and equality condition.
 for w in product(range(4),repeat=3):
  S=moments(w); assert S==formula(w) and inverse(S)==inv(w); assert S[0]**2-50*S[1]==F(2875,2)*inv(w)[1]
  x,y,z=w; t,u,v=inv(w)
  assert 2*(t*t-3*u)==(x-y)**2+(x-z)**2+(y-z)**2
  assert (t*t-3*u==0)==(x==y==z)
  if x==y==z: assert x==F(t,3)
 # The first two moments do not in general determine all three roots.
 w1,w2=(1,4,4),(2,2,5)
 assert inv(w1)==(9,24,16) and inv(w2)==(9,24,20)
 s1,s2=moments(w1),moments(w2)
 assert s1[:2]==s2[:2] and s1[2]!=s2[2]
 assert inverse(s1)==inv(w1) and inverse(s2)==inv(w2)
 for t in range(-4,5):
  u=50*F(2)**(-t);v=F(121,2)*F(2)**t;assert u*v==3025
 for n in (1,10,100,1000,10000):
  u=F(55*n,n+1);v=F(55*(n+1),n);assert u*v==3025 and 2*(v-u)==F(110*(2*n+1),n*(n+1));assert (2*(v+u))**2-(2*(v-u))**2==220**2
 result={'status':'PASS','parameter_cases':limit-1,'parameter_interval':[2,limit],'general_states':64,'addresses':15,'pairs':105,'planes':23,'plane_pairs':253,'angle_combinations':1365,'angle_classes_cube':17,'scope':'Exact public cuboid geometry, moment inversion and dimensional collapse.'}
 (out/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':
 if not __debug__: raise SystemExit('Run without -O: verification requires assertions.')
 p=argparse.ArgumentParser();p.add_argument('--limit',type=int,default=1000);p.add_argument('--out',type=Path,default=Path(__file__).parent/'data');args=p.parse_args();assert args.limit>=2;verify(args.limit,args.out)
