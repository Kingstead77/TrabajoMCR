import json,numpy as np,math
from scipy.spatial.transform import Rotation as Ro
from model import *
R_=json.load(open('res.json'))
TO={'Tubo':(26.8,0,128),'Var':(30.2,0,131.4),'Vent':(0,0,120.5),'Rep':(20.1,0,127.5),'0':(0,0,0)}
def tool(nm):
    if 'Camb' in nm: return '0'
    if 'Tubo' in nm: return 'Tubo'
    if 'Varilla' in nm: return 'Var'
    if 'Slot' in nm: return 'Tubo' if int(nm[5])<=5 else 'Var'
    if 'Rep' in nm: return 'Rep'
    return 'Vent'
TN={'Tubo':'tGarraTubo','Var':'tGarraVarilla','Vent':'tVentosa','Rep':'tGarraRep','0':'tool0'}
def conf(q):
    cf=[int(math.floor(q[i]/90)) for i in (0,3,5)]
    qr=np.radians(q);_,p2,p3,pw=fk(qr,True)
    r=pw[0]*math.cos(qr[0])+pw[1]*math.sin(qr[0]); back=r<0
    beh=(q[2]+90-math.degrees(math.atan2(A3,L4)))<0
    return cf+[4*back+2*beh+(q[4]<0)]
f=lambda v,d=3:','.join(f'{x:.{d}f}'.rstrip('0').rstrip('.') if abs(x)>.5*10**-d else '0' for x in v)
def mk(key,rob,titulo):
    L=[];P=[];names=[]
    for nm,M,q,hit in R_[key]:
        M=np.array(M);t=tool(nm);p=M[:3,:3]@np.array(TO[t])+M[:3,3]*1000
        x,y,z,w=Ro.from_matrix(M[:3,:3]).as_quat()
        L.append(f'  CONST robtarget {nm}:=[[{f(p,2)}],[{f([w,x,y,z],6)}],[{",".join(map(str,conf(q)))}],[9E9,9E9,9E9,9E9,9E9,9E9]];')
        P.append(f'  CONST jointtarget j{nm[1:]}:=[[{f(q,3)}],[9E9,9E9,9E9,9E9,9E9,9E9]];'); names.append((nm,t))
    used=[k for k in TO if k!='0' and any(t==k for _,t in names)]
    pos=[f'MODULE MPos{rob}',f'  ! {titulo}. Fase 2, 28/12/2026.','  ! Coordenadas respecto a la base del robot (wobj0). Generadas a partir de la geometria de la estacion.']
    pos+=[f'  PERS tooldata {TN[k]}:=[TRUE,[[{f(TO[k],1)}],[1,0,0,0]],[1,[0,0,60],[1,0,0,0],0,0,0]];' for k in used]
    pos+=L+['ENDMODULE']
    v=[f'MODULE MVal{rob}','  ! Rutina de validacion de alcance (fase 2). No forma parte del ciclo de produccion.']+[
'  VAR iodev fic;','  PERS num nValOK:=0;','  PERS num nValMal:=0;','  PERS num margenMin:=999;','',
'  PROC ValidarAlcance()','    nValOK:=0; nValMal:=0; margenMin:=999;',f'    Open "HOME:"\\File:="alcance_{rob}.txt",fic\\Write;',
'    Write fic,"punto;err_mm;err_deg;x;y;z;j1;j2;j3;j4;j5;j6;cf1;cf4;cf6;cfx;margen_deg";','    ! Brida en Home segun el modelo 3D de la estacion: 923.5, 0, 1159','    MoveAbsJ [[0,0,0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]]\\NoEOffs,v1000,fine,tool0;','    Medir "BridaHome",[[923.5,0,1159],[0.707107,0,0.707107,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]],tool0;']
    i=0
    while i<len(names):
        nm,t=names[i]
        if nm.endswith('Apr'):
            tgt=nm[:-3]; v.append(f'    Probar "{tgt}",{nm},{tgt},{TN[t]};'); i+=2
            if i<len(names) and names[i][0].endswith('Sube'): v.append(f'    ProbarL "{names[i][0]}",{names[i][0]},{TN[t]};'); i+=1
        else: raise SystemExit(nm)
    v+=['    Close fic;','    MoveAbsJ [[0,0,0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]]\\NoEOffs,v1000,fine,tool0;','    TPWrite "ALCANCE OK="\\Num:=nValOK;','    TPWrite "ALCANCE MAL="\\Num:=nValMal;','    TPWrite "MARGEN MIN="\\Num:=margenMin;',
f'    ErrWrite\\I,"ALCANCE {rob} terminado","OK="+NumToStr(nValOK,0)+" MAL="+NumToStr(nValMal,0)\\RL2:="Margen minimo de eje (grados)="+NumToStr(margenMin,1);','  ERROR','    Close fic;','    ErrWrite "ALCANCE con error","ERRNO="+NumToStr(ERRNO,0);','    RAISE;','  ENDPROC','',
'  ! Va a la aproximacion con MoveJ, baja en linea recta al punto y vuelve','  PROC Probar(string n,robtarget pa,robtarget p,PERS tooldata t)','    MoveAbsJ [[0,0,0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]]\\NoEOffs,v5000,z50,tool0;','    MoveJ pa,v5000,fine,t;','    Medir n+"Apr",pa,t;','    MoveL p,v500,fine,t;','    Medir n,p,t;','    IF StrMatch(n,1,"pPick")=1 RETURN;','    MoveL pa,v500,fine,t;','  ENDPROC','',
'  PROC ProbarL(string n,robtarget p,PERS tooldata t)','    MoveL p,v500,fine,t;','    Medir n,p,t;','  ENDPROC','',
'  PROC Medir(string n,robtarget p,PERS tooldata t)','    VAR robtarget r;','    VAR jointtarget j;','    VAR num d;','    VAR num a;','    VAR num m;','    VAR num c;','    WaitRob\\InPos;','    r:=CRobT(\\Tool:=t\\WObj:=wobj0);','    j:=CJointT();','    d:=Distance(r.trans,p.trans);',
'    c:=Abs(r.rot.q1*p.rot.q1+r.rot.q2*p.rot.q2+r.rot.q3*p.rot.q3+r.rot.q4*p.rot.q4);','    IF c>1 c:=1;','    a:=2*ACos(c);',
'    m:=Min6(180-Abs(j.robax.rax_1),Menor(155-j.robax.rax_2,j.robax.rax_2+95),Menor(65-j.robax.rax_3,j.robax.rax_3+210),230-Abs(j.robax.rax_4),130-Abs(j.robax.rax_5),400-Abs(j.robax.rax_6));','    IF m<margenMin margenMin:=m;','    IF d<0.5 AND a<0.5 THEN','      nValOK:=nValOK+1;','    ELSE','      nValMal:=nValMal+1;','    ENDIF',
'    Write fic,n+";"+NumToStr(d,3)+";"+NumToStr(a,3)+";"\\NoNewLine;','    Write fic,NumToStr(r.trans.x,1)+";"+NumToStr(r.trans.y,1)+";"+NumToStr(r.trans.z,1)+";"\\NoNewLine;','    Write fic,NumToStr(j.robax.rax_1,1)+";"+NumToStr(j.robax.rax_2,1)+";"+NumToStr(j.robax.rax_3,1)+";"\\NoNewLine;','    Write fic,NumToStr(j.robax.rax_4,1)+";"+NumToStr(j.robax.rax_5,1)+";"+NumToStr(j.robax.rax_6,1)+";"\\NoNewLine;','    Write fic,NumToStr(r.robconf.cf1,0)+";"+NumToStr(r.robconf.cf4,0)+";"+NumToStr(r.robconf.cf6,0)+";"+NumToStr(r.robconf.cfx,0)+";"+NumToStr(m,1);','  ENDPROC','',
'  FUNC num Menor(num a,num b)','    IF a<b RETURN a;','    RETURN b;','  ENDFUNC','','  FUNC num Min6(num a,num b,num c,num d,num e,num f)','    RETURN Menor(Menor(Menor(a,b),Menor(c,d)),Menor(e,f));','  ENDFUNC','ENDMODULE']
    for n,b in ((f'MPos{rob}',pos),(f'MVal{rob}',v)): open(n+'.mod','w',newline='').write('\r\n'.join(b)+'\r\n')
    print(rob,len(names),max(len(x) for x in v))
mk('T','Tubos','Robot de tubos');mk('M','Montaje','Robot de montaje')
