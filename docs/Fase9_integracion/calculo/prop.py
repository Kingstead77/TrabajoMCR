import zipfile,re,sys,xml.etree.ElementTree as ET
t=lambda e:e.tag.split('}')[-1]
r=ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('PIM.xml'));O={}
for o in r.iter():
    c={t(x):x for x in o}
    if o.get('ID') and 'Name' in c and 'Parent' in c: O[o.get('ID')]=(c['Name'].get('Value'),c['Parent'].get('ID'),c)
for i,(n,p,c) in O.items():
    if p in O and O[p][0] in sys.argv[2].split(',') and re.match(sys.argv[3],n) and 'Attributes' in c:
        a={}
        for x in c['Attributes']:
            kk=[y.get('Value') for y in x if t(y)=='Key'][0].split('>')[-1];a[kk]=[(z.get('Value') or O.get(z.get('ID'),['?'])[0]) for y in x if t(y)=='Value' for z in y]
        print(O[p][0],n,{q:v for q,v in a.items() if not q.startswith('Designer')})
