MODULE MPosMontaje
  ! Puntos de trabajo, cada uno respecto al objeto de trabajo de su puesto.

  ! Herramientas
  PERS tooldata tVentosa:=[TRUE,[[0,0,148],[1,0,0,0]],[1,[0,0,60],[1,0,0,0],0,0,0]];
  PERS tooldata tGarraRep:=[TRUE,[[20.1,0,127.5],[1,0,0,0]],[1,[0,0,60],[1,0,0,0],0,0,0]];

  ! Objetos de trabajo
  PERS wobjdata wobjPlanchas:=[FALSE,TRUE,"",[[755.43,-667.58,260.78],[0.216813,-0.292808,0.068355,0.928754]],[[0,0,0],[1,0,0,0]]]; ! plancha de arriba; Z sale de la rampa
  PERS wobjdata wobjCojines:=[FALSE,TRUE,"",[[1011.05,-35.9,384.07],[0.708561,0,0,0.705649]],[[0,0,0],[1,0,0,0]]]; ! cojin mas alto de la pila
  PERS wobjdata wobjReposabrazos:=[FALSE,TRUE,"",[[753.32,580.16,208],[0.934271,0.065682,-0.242942,0.252591]],[[0,0,0],[1,0,0,0]]]; ! reposabrazos de arriba; Z sale del soporte
  PERS wobjdata wobjBandeja:=[FALSE,TRUE,"",[[-1197.96,120.8,63.21],[0.708561,0,0,0.705649]],[[0,0,0],[1,0,0,0]]]; ! centro de la bandeja, sobre la cinta
  PERS wobjdata wobjAGV:=[FALSE,TRUE,"",[[-9.89,-1078.1,8.21],[0.708561,0,0,0.705649]],[[0,0,0],[1,0,0,0]]]; ! centro de la plataforma
  PERS wobjdata wobjCambiador:=[FALSE,TRUE,"",[[-139.41,907.95,593.71],[0.708561,0,0,0.705649]],[[0,0,0],[1,0,0,0]]]; ! posicion de la ventosa colgada

  ! Home y puntos de paso
  CONST jointtarget jHome:=[[-60,-15,15,0,90,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoPlancha1:=[[-58,15,0,0,75,-72],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoPlancha2:=[[-122,15,0,0,75,-28],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoACojines:=[[-113,15,0,0,75,4],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoCojin:=[[98,0,0,0,90,-10],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoACambiador1:=[[150,0,0,0,90,-15],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoAReposa1:=[[44,0,15,0,75,-48],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoReposa:=[[86,-15,0,0,105,-47],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoAReposa2:=[[106,-15,30,0,75,-38],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoACambiador2:=[[135,0,0,0,90,8],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPasoCaja:=[[-129.5,0,0,0,90,5.7],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! wobjPlanchas
  CONST robtarget pCogerPlanchaApr:=[[0,0,150],[0,1,0,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerPlancha:=[[0,0,0],[0,1,0,0],[-1,1,-2,0],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! wobjCojines
  CONST robtarget pCogerCojinApr:=[[0,0,318.1],[0,0.707107,0.707107,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerCojin:=[[0,0,0],[0,0.707107,0.707107,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! wobjReposabrazos
  CONST robtarget pCogerReposaApr:=[[0,0,80],[0,1,0,0],[0,-2,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerReposa:=[[0,0,0],[0,1,0,0],[0,-2,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerReposaSale:=[[2.6,0,35],[0,1,0,0],[0,-2,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! wobjBandeja
  CONST robtarget pDejarPlanchaApr:=[[-245,0,180],[0,0.707107,-0.707107,0],[-2,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarPlancha:=[[-245,0,30],[0,0.707107,-0.707107,0],[-2,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarCojinApr:=[[222.5,0,220],[0,0.707107,-0.707107,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarCojin:=[[222.5,0,70],[0,0.707107,-0.707107,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarReposa1Apr:=[[0,-375,172.5],[0,0.707107,-0.707107,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarReposa1:=[[0,-375,22.5],[0,0.707107,-0.707107,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarReposa2Apr:=[[0,-286,172.5],[0,0.707107,-0.707107,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarReposa2:=[[0,-286,22.5],[0,0.707107,-0.707107,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerCajaApr:=[[-343,-100,400],[0,0.707107,-0.707107,0],[-2,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCogerCaja:=[[-343,-100,250],[0,0.707107,-0.707107,0],[-2,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! wobjAGV
  CONST robtarget pDejarCajaApr:=[[0,0,350],[0,1,0,0],[-2,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDejarCaja:=[[0,0,250],[0,1,0,0],[-2,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! wobjCambiador
  CONST robtarget pVentosaSube:=[[0,0,170],[0.707107,0,0.707107,0],[1,0,-1,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pVentosa:=[[0,0,0],[0.707107,0,0.707107,0],[1,0,-1,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pVentosaAtras:=[[-120,0,0],[0.707107,0,0.707107,0],[1,0,-1,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pGarraSube:=[[-12.5,-549.7,170],[0.707107,0,0.707107,0],[0,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pGarra:=[[-12.5,-549.7,0],[0.707107,0,0.707107,0],[0,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pGarraAtras:=[[-132.5,-549.7,0],[0.707107,0,0.707107,0],[0,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
ENDMODULE
