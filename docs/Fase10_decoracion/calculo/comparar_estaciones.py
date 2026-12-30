# Solo lectura: compara conexiones, enlaces, attachments y posiciones de dos estaciones (.rsstn)
# uso: python3 comparar_estaciones.py ANTES.rsstn DESPUES.rsstn [lista_conexiones.txt]
import sys,zipfile,collections,xml.etree.ElementTree as ET
t=lambda e:e.tag.split('}')[-1]
def L(f):
    r=ET.fromstring(zipfile.ZipFile(f).read('PIM.xml'));C=collections.Counter();P={};A=0
    for e in r.iter():
        ty=e.get('type') or ''
        if ty=='TIOConnection' or 'Binding' in ty:
            d={t(c):c.get('Value') for c in e}
            C[tuple(d.get(k) or '' for k in ('SourceObjectName','SourceSignal','SourceProperty','TargetObjectName','TargetSignal','TargetProperty'))]+=1
        c={t(x):x for x in e}
        if e.get('ID') and 'Name' in c and 'Parent' in c and 'Transform' in c:
            T=[float(y.get('Value')) for x in c['Transform'] for y in x]
            P[e.get('ID')]=(c['Name'].get('Value'),c['Parent'].get('ID'),T)
        if 'ttachment' in t(e) and e.get('ID'): A+=1
    return C,P,A
a,b=L(sys.argv[1]),L(sys.argv[2])
print('conexiones',sum(a[0].values()),'->',sum(b[0].values()),' attachments',a[2],'->',b[2])
print('quitadas',[k for k in (a[0]-b[0])]);n=collections.Counter(k[3] if k[0]!=k[3] else k[0] for k in (b[0]-a[0]).elements());print('nuevas',sum((b[0]-a[0]).values()))
for k in sorted((b[0]-a[0]).elements()): print('  ',' '.join(x for x in k[:3] if x),'->',' '.join(x for x in k[3:] if x))
f=[v[0] for i,v in a[1].items() if i not in b[1]];m=[(v[0],max(abs(x-y) for x,y in zip(v[2],b[1][i][2]))) for i,v in a[1].items() if i in b[1] and max(abs(x-y) for x,y in zip(v[2],b[1][i][2]))>1e-6]
print('objetos',len(a[1]),'->',len(b[1]),'faltan',f);print('movidos',m)
print('nuevos',[v[0] for i,v in b[1].items() if i not in a[1]])
if len(sys.argv)>3:
    with open(sys.argv[3],'w',encoding='utf8') as o:
        for k in sorted(b[0].elements()): o.write(' '.join(x for x in k[:3] if x)+' -> '+' '.join(x for x in k[3:] if x)+'\n')
