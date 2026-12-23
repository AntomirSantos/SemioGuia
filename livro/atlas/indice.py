import os,re,json
O='../3d/obj'; d={}
for f in sorted(os.listdir(O)):
    t=open(os.path.join(O,f),encoding='latin-1').read(900)
    n=re.search(r'English name : (.*)',t); b=re.search(r'Bounds\(mm\): \((.*?)\)-\((.*?)\)',t); v=re.search(r'Volume\(cm3\): ([\d.]+)',t)
    d[f[:-4]]=dict(n=n.group(1).strip() if n else '?',a=[float(x) for x in b.group(1).split(',')],b=[float(x) for x in b.group(2).split(',')],v=float(v.group(1)) if v else 0)
json.dump(d,open('indice.json','w'))
print(len(d))
