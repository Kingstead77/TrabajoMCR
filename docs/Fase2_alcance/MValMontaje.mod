MODULE MValMontaje
  ! Rutina de validacion de alcance (fase 2). No forma parte del ciclo de produccion.
  VAR iodev fic;
  PERS num nValOK:=0;
  PERS num nValMal:=0;
  PERS num margenMin:=999;

  PROC ValidarAlcance()
    nValOK:=0; nValMal:=0; margenMin:=999;
    Open "HOME:"\File:="alcance_Montaje.txt",fic\Write;
    Write fic,"punto;err_mm;err_deg;x;y;z;j1;j2;j3;j4;j5;j6;cf1;cf4;cf6;cfx;margen_deg";
    ! Brida en Home segun el modelo 3D de la estacion: 923.5, 0, 1159
    MoveAbsJ [[0,0,0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]]\NoEOffs,v1000,fine,tool0;
    Medir "BridaHome",[[923.5,0,1159],[0.707107,0,0.707107,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]],tool0;
    Probar "pPlancha",pPlanchaApr,pPlancha,tVentosa;
    Probar "pCojin5",pCojin5Apr,pCojin5,tVentosa;
    Probar "pCojin1",pCojin1Apr,pCojin1,tVentosa;
    Probar "pReposa",pReposaApr,pReposa,tGarraRep;
    Probar "pDepPlancha",pDepPlanchaApr,pDepPlancha,tVentosa;
    Probar "pDepCojin",pDepCojinApr,pDepCojin,tVentosa;
    Probar "pDepRep1",pDepRep1Apr,pDepRep1,tGarraRep;
    Probar "pDepRep2",pDepRep2Apr,pDepRep2,tGarraRep;
    Probar "pCaja",pCajaApr,pCaja,tVentosa;
    Probar "pAGV1",pAGV1Apr,pAGV1,tVentosa;
    Probar "pAGV2",pAGV2Apr,pAGV2,tVentosa;
    Probar "pAGV3",pAGV3Apr,pAGV3,tVentosa;
    Probar "pCambVent",pCambVentApr,pCambVent,tool0;
    Probar "pCambGarra",pCambGarraApr,pCambGarra,tool0;
    Close fic;
    MoveAbsJ [[0,0,0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]]\NoEOffs,v1000,fine,tool0;
    TPWrite "ALCANCE OK="\Num:=nValOK;
    TPWrite "ALCANCE MAL="\Num:=nValMal;
    TPWrite "MARGEN MIN="\Num:=margenMin;
    ErrWrite\I,"ALCANCE Montaje terminado","OK="+NumToStr(nValOK,0)+" MAL="+NumToStr(nValMal,0)\RL2:="Margen minimo de eje (grados)="+NumToStr(margenMin,1);
  ERROR
    Close fic;
    ErrWrite "ALCANCE con error","ERRNO="+NumToStr(ERRNO,0);
    RAISE;
  ENDPROC

  ! Va a la aproximacion con MoveJ, baja en linea recta al punto y vuelve
  PROC Probar(string n,robtarget pa,robtarget p,PERS tooldata t)
    MoveAbsJ [[0,0,0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]]\NoEOffs,v5000,z50,tool0;
    MoveJ pa,v5000,fine,t;
    Medir n+"Apr",pa,t;
    MoveL p,v500,fine,t;
    Medir n,p,t;
    IF StrMatch(n,1,"pPick")=1 RETURN;
    MoveL pa,v500,fine,t;
  ENDPROC

  PROC ProbarL(string n,robtarget p,PERS tooldata t)
    MoveL p,v500,fine,t;
    Medir n,p,t;
  ENDPROC

  PROC Medir(string n,robtarget p,PERS tooldata t)
    VAR robtarget r;
    VAR jointtarget j;
    VAR num d;
    VAR num a;
    VAR num m;
    VAR num c;
    WaitRob\InPos;
    r:=CRobT(\Tool:=t\WObj:=wobj0);
    j:=CJointT();
    d:=Distance(r.trans,p.trans);
    c:=Abs(r.rot.q1*p.rot.q1+r.rot.q2*p.rot.q2+r.rot.q3*p.rot.q3+r.rot.q4*p.rot.q4);
    IF c>1 c:=1;
    a:=2*ACos(c);
    m:=Min6(180-Abs(j.robax.rax_1),Menor(155-j.robax.rax_2,j.robax.rax_2+95),Menor(65-j.robax.rax_3,j.robax.rax_3+210),230-Abs(j.robax.rax_4),130-Abs(j.robax.rax_5),400-Abs(j.robax.rax_6));
    IF m<margenMin margenMin:=m;
    IF d<0.5 AND a<0.5 THEN
      nValOK:=nValOK+1;
    ELSE
      nValMal:=nValMal+1;
    ENDIF
    Write fic,n+";"+NumToStr(d,3)+";"+NumToStr(a,3)+";"\NoNewLine;
    Write fic,NumToStr(r.trans.x,1)+";"+NumToStr(r.trans.y,1)+";"+NumToStr(r.trans.z,1)+";"\NoNewLine;
    Write fic,NumToStr(j.robax.rax_1,1)+";"+NumToStr(j.robax.rax_2,1)+";"+NumToStr(j.robax.rax_3,1)+";"\NoNewLine;
    Write fic,NumToStr(j.robax.rax_4,1)+";"+NumToStr(j.robax.rax_5,1)+";"+NumToStr(j.robax.rax_6,1)+";"\NoNewLine;
    Write fic,NumToStr(r.robconf.cf1,0)+";"+NumToStr(r.robconf.cf4,0)+";"+NumToStr(r.robconf.cf6,0)+";"+NumToStr(r.robconf.cfx,0)+";"+NumToStr(m,1);
  ENDPROC

  FUNC num Menor(num a,num b)
    IF a<b RETURN a;
    RETURN b;
  ENDFUNC

  FUNC num Min6(num a,num b,num c,num d,num e,num f)
    RETURN Menor(Menor(Menor(a,b),Menor(c,d)),Menor(e,f));
  ENDFUNC
ENDMODULE
