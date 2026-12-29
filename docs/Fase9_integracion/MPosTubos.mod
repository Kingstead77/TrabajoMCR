MODULE MPosTubos
  ! Posiciones de trabajo, fase 9 (29/12/2026). Coordenadas respecto a la base del robot (wobj0).
  ! Todas las posturas son de frente (codo arriba). pXxxApr = aproximacion; jXxx = punto de paso.
  ! Generado por docs/Fase4_RAPID/calculo/gen4.py; salida de la estanteria, docs/Fase9_integracion/calculo/gen11.py
  PERS tooldata tGarraTubo:=[TRUE,[[26.8,0,128],[1,0,0,0]],[1,[0,0,60],[1,0,0,0],0,0,0]];
  PERS tooldata tGarraVarilla:=[TRUE,[[30.2,0,131.4],[1,0,0,0]],[1,[0,0,60],[1,0,0,0],0,0,0]];
  CONST jointtarget jHomeTubos:=[[25,-15,15,0,90,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pPickTuboApr:=[[645.61,-683.87,575.02],[0.654803,0.266895,0.654803,-0.266895],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pPickTubo:=[[752.87,-788.72,575.02],[0.654803,0.266895,0.654803,-0.266895],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pPickTuboSube:=[[752.87,-788.72,670.02],[0.654803,0.266895,0.654803,-0.266895],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pPickTuboSale:=[[609.85,-648.91,670.02],[0.654803,0.266895,0.654803,-0.266895],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pPickVarillaApr:=[[643.07,-687.28,344.21],[0.654803,0.266895,0.654803,-0.266895],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pPickVarilla:=[[750.33,-792.14,344.21],[0.654803,0.266895,0.654803,-0.266895],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pPickVarillaSube:=[[750.33,-792.14,439.21],[0.654803,0.266895,0.654803,-0.266895],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pPickVarillaSale:=[[593.02,-638.35,439.21],[0.654803,0.266895,0.654803,-0.266895],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot1Apr:=[[-90.26,854.98,239.1],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot1:=[[-90.26,854.98,89.1],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot2Apr:=[[-90.44,892.48,239.1],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot2:=[[-90.44,892.48,89.1],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot3Apr:=[[-90.61,929.98,239.1],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot3:=[[-90.61,929.98,89.1],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot4Apr:=[[-90.79,967.48,239.1],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot4:=[[-90.79,967.48,89.1],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot5Apr:=[[-90.96,1004.98,239.1],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot5:=[[-90.96,1004.98,89.1],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot6Apr:=[[-91.12,1038.98,235.7],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot6:=[[-91.12,1038.98,85.7],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot7Apr:=[[-91.27,1069.48,235.7],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot7:=[[-91.27,1069.48,85.7],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot8Apr:=[[-91.41,1099.98,235.7],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pSlot8:=[[-91.41,1099.98,85.7],[0,0.708766,-0.705444,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoTubo:=[[15,15,45,0,30,4],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoVarilla:=[[10,0,60,0,30,3],[9E9,9E9,9E9,9E9,9E9,9E9]];
ENDMODULE
