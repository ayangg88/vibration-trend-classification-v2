import json,os
from math import*
from bisect import bisect_left as L,bisect_right as G
def M(a):s=sorted(a);n=len(s);return(s[n//2]if n%2 else(s[n//2-1]+s[n//2])/2)if n else 0.
def P(a,q):s=sorted(a);n=len(s);return s[min(n-1,int(q*n))]if n else 0.
def Z(a):m=M(a);return 1.4826*M([abs(x-m)for x in a])if len(a)>1 else 0.
def A(T,Y,x):j=G(T,x)-1;return Y[0]if j<0 else Y[-1]if j>=len(Y)else Y[j]
def R(ct,cl,t,lv,bar):
 w=max(.04,.3*(lv-bar))
 m=[ct[k]for k in range(L(ct,t-21),L(ct,t))if bar<cl[k]<=lv+w]
 return 1 if any(m[i+2]-m[i]<=10 for i in range(len(m)-2))else None
def D(T,Y,ct,cl,at,b,d):
 n=len(T);j=0;h=b+d
 while j<n:
  if Y[j]<=h:j+=1;continue
  t=T[j];s=[y for x,y in zip(T,Y)if t<=x<=t+7]
  o=bool(s)and M(s)>b+.5*d
  e=[i for i in range(L(ct,t-1),G(ct,t+14))if cl[i]>b+.7*d]
  o=o and len(e)>=3
  if o:g=ct[e[0]]-ct[e[0]-1]if e[0]else 0;o=not(g>=5 and(ct[e[-1]]-ct[e[0]]if len(e)>1 else 0)<7)
  if o:k=L(at,t);o=k>=6 and at[k-1]-at[0]>=10
  if o:E=[cl[k]for k in range(L(ct,t),G(ct,t+14))if cl[k]>h];o=not(len(E)>=3 and M(E)-b>=max(.2,1.2*d) and R(ct,cl,t,M(E),h))
  if o:return t
  while j<n and Y[j]>b+.5*d and T[j]<=t+7:j+=1
  if j<n and T[j]<=t:j+=1
 return None
def U(ct,cl,at,T,Y,b,d):
 h=b+d;n=len(ct);i=0
 while i<n:
  if cl[i]<=h:i+=1;continue
  j=i;r=[i]
  while j+1<n and cl[j+1]>b+.7*d:j+=1;r.append(j)
  sp=ct[r[-1]]-ct[r[0]]if len(r)>1 else 0
  rm=M([cl[k]for k in r]);pk=max(cl[k]for k in r)
  st=(len(r)>=3 and sp>=3.5 and pk>=b+.3)or(len(r)>=3 and sp>=2 and pk>=b+.5)or(len(r)>=2 and sp>=1 and pk>=b+.5)
  g=ct[i]-ct[i-1]if i else 0
  cv=A(T,Y,ct[i])
  k=L(at,ct[i])
  if st and not(g>=5 and sp<7) and k>=6 and at[k-1]-at[0]>=10 and pk>=cv+max(.12,2*d) and rm>=cv+.18 and not R(ct,cl,ct[i],rm,h):return ct[i]
  i=j+1
 return None
def C(at,al,ct,cl,b,d,s):
 r=b+max(.08,2.5*s);ln=next((i for i in range(len(ct)-1,-1,-1)if cl[i]<=r),-1);ta=list(range(ln+1,len(ct)));tl=M([cl[i]for i in ta])
 while len(ta)>2 and cl[ta[0]]<tl-.25:ta=ta[1:];tl=M([cl[i]for i in ta])
 return 1 if 2<=len(ta)<=5 and ln>=0 and at[-1]-.5*(at[ln]+ct[ta[0]])<7 and ct[ta[0]]-at[ln]<5 else None
def F(t,v):
 n=len(t)
 if not n:return"insufficient_data",None
 lv=[log10(x)for x in v]
 o=sorted(range(n),key=lv.__getitem__);sv=[lv[i]for i in o]
 c=[(sv[j]-sv[j-1],j)for j in range(2,int(.9*n)+1)if sv[j]-sv[j-1]>=.15 and 10**sv[j-1]<.25];bg,bj=max(c)if c else(0,-1)
 fc=sv[bj-1]if bj>0 else None
 z=[i for i in range(n)if fc is None or lv[i]>fc];at=[t[i]for i in z];al=[lv[i]for i in z]
 na=len(at)
 if na<15 or at[-1]-at[0]<14:return"insufficient_data",None
 gl=[bool(a and c and abs(al[i]-M(a))>.35 and abs(al[i]-M(c))>.35 and(i==0 or abs(al[i-1]-M(c))<=.35)and(i==na-1 or abs(al[i+1]-M(a))<=.35))for i in range(na)for a,c in[(al[max(0,i-3):i],al[i+1:i+4])]]
 ct=[at[i]for i in range(na)if not gl[i]];cl=[al[i]for i in range(na)if not gl[i]]
 if len(ct)<15:ct,cl=at,al
 df=[cl[i+1]-cl[i]for i in range(len(ct)-1)if 0<ct[i+1]-ct[i]<=3]
 sg=Z(df)/sqrt(2)if df else .05
 if sg<=0:sg=.05
 sp=ct[-1]-ct[0];st=max(2.,sp/400);T=[];Y=[];g=ct[0]
 while g<=ct[-1]+1e-9:
  lo=hi=None
  for hf in(14.,28.,42.):
   lo=L(ct,g-hf);hi=G(ct,g+hf)
   if hi-lo>=5:break
  if hi-lo>=5:
   w=cl[lo:hi]
   if len(w)>250:w=w[::(len(w)+249)//250]
   T.append(g);Y.append(M(w))
  g+=st
 if len(T)<3:return"no_change",None
 wb=Z([Y[i]-M(Y[max(0,i-5):i+6])for i in range(len(Y))])if len(Y)>=7 else 0.
 d=max(.055,1.6*sg,1.5*wb);b=P(Y,.05);dep=D(T,Y,ct,cl,at,b,d)
 if dep is not None:
  for lw,hw in((dep-14,dep-7),(dep-7,dep)):
   pr=[y for x,y in zip(T,Y)if max(ct[0],lw)<=x<=hw and y<=b+.5*d]
   if len(pr)>=2:nb=M(pr);nd=D(T,Y,ct,cl,at,nb,d);b,dep=(nb,nd)if nd is not None else((nb,None)if nb>b+.25*d else(b,dep));break
  lo=L(ct,dep-7)if dep is not None else 0;hi=G(ct,dep)if dep is not None else 0
  if dep is not None and hi-lo>=4:
   wn=cl[lo:hi];nb=M(wn);hf=len(wn)//2
   if hf>=2 and abs(M(wn[:hf])-M(wn[hf:]))<=.5*d and b<=nb<=b+1.5*d:nd=D(T,Y,ct,cl,at,nb,d);b,dep=(nb,nd)if nd is not None else(b,dep)
 th=b+d
 if dep is None:dep=U(ct,cl,at,T,Y,b,d)
 if dep is None:return("insufficient_data",None)if C(at,al,ct,cl,b,d,sg)else("no_change",None)
 sb=7.
 fe=None;si=L(ct,dep-sb)
 for i in range(si,len(ct)):
  if cl[i]>th and sum(1 for k in range(L(ct,ct[i]-21),i)if cl[k]>th and abs(cl[k]-cl[i])<=.03)<2:
   k=L(at,ct[i])
   if k<6 or at[k-1]-at[0]<10:continue
   if not(nx:=[cl[k]for k in range(i+1,min(len(ct),i+4))])or M(nx)>b+.85*d:fe=i;break
 if fe is None:return"no_change",None
 pi=next((k for k in range(fe-1,-1,-1)if cl[k]<=b+1.5*d),-1)
 on=.5*(ct[pi]+ct[fe])if pi>=0 else ct[fe]
 on=min(max(on,t[0]),t[-1])
 if L(at,on)<na and at[-1]-at[L(at,on)]<14 and C(at,al,ct,cl,b,d,sg):return"insufficient_data",None
 pc=[(x,y)for x,y in zip(T,Y)if x>=dep]
 if not pc:return"step_stable",round(on,4)
 pk=max(y for _,y in pc)
 lo=L(ct,dep-14);hi=G(ct,dep+14)
 rp=P(cl[lo:hi],.9)if hi-lo>=5 else max(cl[lo:hi])if hi>lo else None
 olo=L(ct,on-1);ohi=G(ct,on+10)
 co=sorted((cl[k]for k in range(olo,ohi)),reverse=True)
 if len(co)>=2 and(rp is None or co[1]>rp):rp=co[1]
 if rp is not None and rp>pk:pk=rp
 tn=max(3,len(pc)//5);en=M([y for _,y in pc[-tn:]])
 rm=T[-1]-dep
 mm=[y for x,y in pc if dep+.3*rm<=x<=dep+.7*rm]
 ml=M(mm)if mm else en
 if pk-b>=max(.12,2*d) and en-b<.45*(pk-b):return"spike_recovery",round(on,4)
 if en-ml>.06:
  ft=[x for x in ct if dep<=x<=dep+.75*rm];fy=[cl[k]for k,x in enumerate(ct)if dep<=x<=dep+.75*rm]
  cp=[(x,y)for x,y in zip(ft,fy)if y<=b+.35]
  if len(cp)>=6:ft=[x for x,_ in cp];fy=[y for _,y in cp]
  elif len(ft)<6:fp=[(x,y)for x,y in zip(T,Y)if dep<=x<=dep+.75*rm];fp=[(x,y)for x,y in zip(T,Y)if x>=dep]if len(fp)<6 else fp;ft=[x for x,_ in fp];fy=[y for _,y in fp]
  et=[x for x in ft if x<=dep+15];ey=[fy[k]for k,x in enumerate(ft)if x<=dep+15]
  if len(et)>=6:ft, fy = et, ey
  n=len(ft)
  if n>=6:
   q=.5*(ft[0]+ft[-1]);c=max(1.,.5*(ft[-1]-ft[0]));x=[(t-q)/c for t in ft]
   sx=sum(x);sy=sum(fy);sxx=sum(v*v for v in x);sxy=sum(a*b for a,b in zip(x,fy));de=n*sxx-sx*sx;tc=None
   if abs(de)>=1e-12:
    bl=(n*sxy-sx*sy)/de;al=(sy-bl*sx)/n;u=q+(b+.02-al)/bl*c if bl>0 else 0
    tc=u if bl>0 and max(ct[0],on-18,dep-20)<=u<=on and bl/c>.003 else None
  else:tc=None
  if tc is not None:on=tc
  return"sustained_rise",round(on,4)
 return"step_stable",round(on,4)
def main():
 a=os.environ.get("MAKEFUN_INPUT_DIR","/input");o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
 os.makedirs(o,exist_ok=True)
 for f in sorted(x for x in os.listdir(a)if x.endswith(".in")):d=json.load(open(os.path.join(a,f)));l,oo=F([float(x)for x in d["timestamps"]],[float(x)for x in d["values"]]);open(os.path.join(o,f[:-2]+"out"),"w").write(json.dumps({"label":l,"onset_time":oo})+"\n")
if __name__=="__main__":main()
