MODULE MPosTubos
  ! Puntos de trabajo, cada uno respecto al objeto de trabajo de su puesto.
  ! pXxxApr: aproximacion. jPasoXxx: punto de paso.

  ! Herramientas
  PERS tooldata tGarraTubo:=[TRUE,[[26.8,0,128],[1,0,0,0]],[1,[0,0,60],[1,0,0,0],0,0,0]];
  PERS tooldata tGarraVarilla:=[TRUE,[[30.2,0,131.4],[1,0,0,0]],[1,[0,0,60],[1,0,0,0],0,0,0]];

  ! Objetos de trabajo
  PERS wobjdata wobjEstanteria:=[FALSE,TRUE,"",[[752.87,-788.72,575.02],[0.377447,0,0,0.926031]],[[0,0,0],[1,0,0,0]]]; ! tubo de delante; X hacia el robot
  PERS wobjdata wobjBandeja:=[FALSE,TRUE,"",[[-90.26,854.98,69.1],[0.999997,0,0,0.002349]],[[0,0,0],[1,0,0,0]]]; ! primer hueco, sobre la cinta; Y avanza por los huecos

  ! Home y puntos de paso
  CONST jointtarget jHome:=[[25,-15,15,0,90,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoTubo:=[[15,15,45,0,30,4],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoVarilla:=[[10,0,60,0,30,3],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! wobjEstanteria
  CONST robtarget pCogerTuboApr:=[[150,0,0],[0,0.707107,0,-0.707107],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerTubo:=[[0,0,0],[0,0.707107,0,-0.707107],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerTuboSube:=[[0,0,95],[0,0.707107,0,-0.707107],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerTuboSale:=[[200,0,95],[0,0.707107,0,-0.707107],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerVarillaApr:=[[149.4,4.2,-230.8],[0,0.707107,0,-0.707107],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerVarilla:=[[-0.6,4.2,-230.8],[0,0.707107,0,-0.707107],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerVarillaSube:=[[-0.6,4.2,-135.8],[0,0.707107,0,-0.707107],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerVarillaSale:=[[219.4,4.2,-135.8],[0,0.707107,0,-0.707107],[-1,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! wobjBandeja
  CONST robtarget pDejarTuboApr:=[[0,0,170],[0,0.707107,-0.707107,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarTubo:=[[0,0,20],[0,0.707107,-0.707107,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarVarillaApr:=[[0,184,166.6],[0,0.707107,-0.707107,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarVarilla:=[[0,184,16.6],[0,0.707107,-0.707107,0],[1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
ENDMODULE
