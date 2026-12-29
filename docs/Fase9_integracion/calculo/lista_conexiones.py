import zipfile,sys,xml.etree.ElementTree as ET
r=ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('PIM.xml'))
t=lambda e:e.tag.split('}')[-1]
nm={};O={}
for o in r.iter():
    c={t(x):x for x in o}
    if o.get('ID') and 'Name' in c: nm[o.get('ID')]=c['Name'].get('Value');O[o.get('ID')]=o
out={}
for i,o in O.items():
    c={t(x):x for x in o}
    for q in ('Bindings','IOConnections'):
        if q in c:
            for e in c[q]:
                d={t(x):(x.get('Value') or nm.get(x.get('ID')) or x.get('ID')) for x in e}
                out.setdefault((nm[i] or t(o)+i,q),[]).append(' '.join(f'{d.get(z)}' for z in('SourceObject','SourceProperty','SourceSignal','TargetObject','TargetProperty','TargetSignal') if d.get(z)))
F=sys.argv[2:]
for k,v in out.items():
    for l in v:
        if not F or any(f in (k[0]+' '+l) for f in F): print(k[0],k[1][:3],'|',l)
