# Solo lectura: comprueba que al agrupar y renombrar se conservan identificadores, posiciones, visibilidad, conexiones y referencias
# uso: python3 comparar_arbol.py ANTES.rsstn DESPUES.rsstn
import sys,zipfile,xml.etree.ElementTree as ET,collections,re
import numpy as np
t=lambda e:e.tag.split('}')[-1]
TIPOS=('ComponentInstance','SmartComponentInstance','MechanismInstance','AssemblyInstance')
def L(f):
    r=ET.fromstring(zipfile.ZipFile(f).read('PIM.xml'));ob=[e for e in r.iter() if t(e)=='Objects'][0];O={e.get('ID'):e for e in ob}
    nm={};pa={};T={};at={}
    for i,e in O.items():
        for c in e:
            k=t(c)
            if k=='Name': nm[i]=c.get('Value')
            elif k=='Parent': pa[i]=c.get('ID')
            elif k=='Transform':
                v=[float(y.get('Value')) for x in c for y in x if y.get('Value')]
                T[i]=v
            elif k in('UniqueId','Definition','Visible','Detectable'): at[i,k]=c.get('Value') or c.get('ID')
    ref=collections.Counter()
    for i,e in O.items():
        if t(e) not in('SmartComponentInstance','Attachment','Station') : continue
        for x in e.iter():
            j=x.get('ID')
            if x is not e and j in O and t(x) not in('Parent','Instances','Definitions'): ref[i,t(x),j]+=1
    return O,nm,pa,T,at,ref
a,b=L(sys.argv[1]),L(sys.argv[2])
root=next(i for i,e in a[0].items() if t(e)=='AssemblyRoot')
I=[i for i,e in a[0].items() if t(e) in TIPOS and a[2].get(i)==root]
falta=[a[1][i] for i in I if i not in b[0]];print('elementos de primer nivel antes',len(I),'faltan',falta)
print('elementos de primer nivel ahora',sum(1 for i,e in b[0].items() if t(e) in TIPOS+('Assembly','AssemblyGroup') and b[2].get(i)==root))
nuevos=[(t(e),b[1].get(i)) for i,e in b[0].items() if i not in a[0]];print('nuevos',nuevos[:30],len(nuevos))
mal=[]
for i in I:
    if i not in b[0]: continue
    if i in a[3] and i in b[3] and (len(a[3][i])!=len(b[3][i]) or max([abs(x-y) for x,y in zip(a[3][i],b[3][i])] or [0])>1e-6) and not a[1][i].startswith('IRB'): mal.append(('mueve',a[1][i]))
    for k in('UniqueId','Definition','Visible'):
        if a[4].get((i,k))!=b[4].get((i,k)): mal.append((k,a[1][i],a[4].get((i,k)),b[4].get((i,k))))
print('cambios de posicion/visibilidad/identidad',mal)
d1=a[5]-b[5];d2=b[5]-a[5];n=lambda c,N:[(N.get(x[0]),x[1],N.get(x[2])) for x in c]
print('referencias perdidas',n(d1,a[1])[:20],len(d1));print('referencias nuevas',n(d2,b[1])[:20],len(d2))
g=collections.defaultdict(list)
for i in I:
    if i in b[0] and b[2].get(i)!=root: g[b[1].get(b[2][i])].append(b[1][i]+('' if a[1][i]==b[1][i] else f' (antes {a[1][i]})'))
for k in sorted(g): print(f'[{k}] {len(g[k])}:',', '.join(sorted(g[k])))
print('en la raiz:',', '.join(sorted(b[1][i] for i in I if i in b[0] and b[2].get(i)==root)))
print('renombrados:',', '.join(f'{a[1][i]} -> {b[1][i]}' for i in I if i in b[0] and a[1][i]!=b[1][i]) or 'ninguno')
ca=collections.Counter(t(e) for e in a[0].values() if 'ttach' in t(e));cb=collections.Counter(t(e) for e in b[0].values() if 'ttach' in t(e));print('attachments',dict(ca),dict(cb))
