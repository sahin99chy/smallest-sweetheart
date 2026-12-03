import glob,json,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s) if w!='I' and w[0].isupper()]
f=glob.glob('/input/*.in')[0]
d=json.load(open(f,encoding='utf-8'))
m={w.lower() for w in W(d['message']) if len(w)>=3}
r=[]
for h in d['history']:
 if h[:6]=='user: ':
  t=h[6:]
  if any(w.lower() in m for w in W(t)):r+=N(t)
s=N(d['message'])
p=d['name']+', '+M[d['mood']]+'! '+(' '.join(r)+' ' if r else '')+'that sounds lovely.'
open('/output/'+f[7:-3]+'.out','w').write(json.dumps({'reply':p,'remember':[' '.join(s)] if s else []})+'\n')
