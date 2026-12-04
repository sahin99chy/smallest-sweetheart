import os,json,re
M=dict(happy='yay',sad='sorry',tired='rest',anxious='breathe',angry='vent',excited='thrilling',lonely='company',bored='game')
W=re.compile(r'\w+').findall
N=lambda w:[x for x in w if x!='I'and x[0].isupper()]
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f,'rb'))
g=W(d['message'])
m={w.lower()for w in g if w[2:]}
r=[n for h in d['history']if h[0]=='u'and(w:=W(h[6:]))and set(map(str.lower,w))&m for n in N(w)]
s=N(g)
p=' '.join([d['name']+',',M[d['mood']]+'!',*r,'that sounds lovely.'])
open(f'/output/{f[:-3]}.out','w').write(json.dumps({'reply':p,'remember':[' '.join(s)]*(s>[])})+'\n')
