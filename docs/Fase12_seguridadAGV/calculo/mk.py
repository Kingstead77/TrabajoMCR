import sys,zipfile
from xml.sax.saxutils import escape
base,out,rows,tipo=sys.argv[1],sys.argv[2],[l.strip().split(',') for l in open(sys.argv[3],encoding='utf8') if l.strip()],sys.argv[4]
hdr=['Objeto de origen','Señal de origen' if tipo=='c' else 'Propiedad de origen','Objeto de destino','Señal o propiedad de destino','Permitir conexión cíclica']
x='<?xml version="1.0" encoding="utf-8"?><x:worksheet xmlns:x="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><x:sheetData>'
for i,r in enumerate([hdr]+rows,1):
    if len(r)==4:r=r+['false']
    x+=f'<x:row r="{i}">'+''.join(f'<x:c r="{"ABCDE"[j]}{i}" t="str"><x:v>{escape(v)}</x:v></x:c>' for j,v in enumerate(r))+'</x:row>'
x+='</x:sheetData></x:worksheet>'
zi=zipfile.ZipFile(base);zo=zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED)
for n in zi.namelist(): zo.writestr(n, x if n.endswith('sheet1.xml') else zi.read(n))
zo.close()
