import zipfile,xml.etree.ElementTree as ET,os
t=lambda e:e.tag.split('}')[-1]
def L(f):
    r=ET.fromstring(zipfile.ZipFile(f).read('PIM.xml'));D={}
    for o in r.iter():
        c={t(x):x for x in o}
        if o.get('ID') and 'Name' in c and 'Parent' in c and 'Transform' in c:
            T={t(x):[float(y.get('Value')) for y in x][:3] for x in c['Transform']}
            D[o.get('ID')]=(c['Name'].get('Value'),c['Parent'].get('ID'),T['RowT']+T['RowX'])
    return D
b=os.path.expanduser("~/mnt/Trabajo/")
A=L(b+"backups/20261228_fase8b_curva/proyectoAbastecimiento_F8b_curva.rsstn");B=L(b+(__import__("sys").argv[1] if len(__import__("sys").argv)>1 else "proyectoAbastecimiento_F7_ensayo.rsstn"))
n=0
for k in A:
    if k not in B: print('FALTA',A[k][:2])
    else:
        d=max(abs(x-y) for x,y in zip(A[k][2],B[k][2]))
        if d>1e-9: print('DIF',A[k][0],A[k][1],d); 
print('comparados',len(A),'nuevos',[B[k][0] for k in B if k not in A and B[k][1]=='2506'])
for k in ('7847','7864','2526','7829'):
    print(k,B[k][0],B[k][1],[round(x,6) for x in B[k][2]])
