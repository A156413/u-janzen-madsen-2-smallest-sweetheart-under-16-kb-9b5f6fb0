import json,os,re,sys
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'together','bored':'game'}
W=re.compile(r'[^\W_]+').findall
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
def R(c):
 n=c.get('name')or'friend';m=M.get(c.get('mood'),'yay');h=c.get('history')or[];g=c.get('message')or''
 w={x.lower() for x in W(g)if len(x)>=3};u=[x[6:]for x in h if x.startswith('user: ')];p=[x[11:]for x in h if x.startswith('companion: ')]
 r=[]
 for l in u:
  if any(len(x)>=3 and x.lower() in w for x in W(l)):
   for y in N(l):
    if y not in r:r.append(y)
 s='%s, %s! I remember %s.'%(n,m,', '.join(r))if r else'%s, %s! I am here, tell me more.'%(n,m)
 if p and' '.join(x.lower()for x in W(s))==' '.join(x.lower()for x in W(p[-1])):s=s[:-1]+' again.'
 e=[]
 for y in N(g):
  if y not in e:e.append(y)
 return{'reply':s,'remember':e}
try:f=sorted(os.listdir('/input'))
except:f=[]
if f:
 q=f[0]
 try:c=json.load(open('/input/'+q,encoding='utf-8'))
 except:c={}
 o='/output/'+(q[:-3]if q.endswith('.in')else q)+'.out'
else:
 try:c=json.load(sys.stdin)
 except:c={}
 o=None
try:a=R(c)
except:
 try:n=c.get('name')or'friend';m=M.get(c.get('mood'),'yay')
 except:n='friend';m='yay'
 a={'reply':'%s, %s! I am here.'%(n,m),'remember':[]}
t=json.dumps(a,ensure_ascii=False)
if o:os.makedirs('/output',exist_ok=True);open(o,'w',encoding='utf-8').write(t+'\n')
else:sys.stdout.write(t+'\n')
