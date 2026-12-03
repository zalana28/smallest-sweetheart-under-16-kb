import json as j,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
I=os.listdir('/input')[0]
d=j.load(open('/input/'+I))
n,m,h,g=d['name'],d['mood'],d['history'],d['message']
U=[x[6:] for x in h if x[:6]=='user: ']
S={w.lower() for w in W(g) if len(w)>2}
N=lambda s:[w for w in W(s) if w!='I' and w[0].isupper()]
R=[]
for u in U:
 w=W(u)
 if any(x.lower() in S for x in w if len(x)>2):
  R+=[x for x in w if x!='I' and x[0].isupper() and x not in R]
r=f"Oh {n}, {M[m]}!"
if R:r+=f" I remember {' '.join(R)}."
C=[x[11:] for x in h if x[:11]=='companion: ']
if C and [w.lower() for w in W(r)]==[w.lower() for w in W(C[-1])]:r+=' again'
open('/output/'+I[:-3]+'.out','w').write(j.dumps({'reply':r,'remember':N(g)})+'\n')
