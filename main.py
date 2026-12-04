import os,json as j,re
F=re.compile(r'\w+').findall
N=lambda s:[x for x in F(s)if x[0].isupper()]
W='yay hug nap calm vent hype alone game'.split()
d,e=map(os.getenv,('MAKEFUN_INPUT_DIR','MAKEFUN_OUTPUT_DIR'))
f=os.listdir(d)[0];n,u,h,m=j.load(open(d+'/'+f)).values()
g={x.lower()for x in F(m)if x[2:]}
R=set()
for l in h:
 if l[0]=='u':
  t=l[6:]
  if{*map(str.lower,F(t))}&g:R|={*N(t)}
w=W['apadirnxngxconor'.find(u[1:3])//2]
r=' '.join(('oh',n,w,*R,w))
j.dump({'reply':r,'remember':N(m)[:10]},open(e+'/'+f[:-3]+'.out','w'))