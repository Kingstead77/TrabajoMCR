MODULE MPosMontaje
  ! Posiciones de trabajo, fase 9 (29/12/2026). Coordenadas respecto a la base del robot (wobj0).
  ! Bandeja parada con el centro en x=2518 de la estacion: se deja por el lado del cambiador, sin cruzar los 180 grados.
  ! Todas las posturas son de frente (codo arriba). pXxxApr = aproximacion; jXxx = punto de paso.
  ! Generado por docs/Fase9_integracion/calculo/gen10.py
  PERS tooldata tVentosa:=[TRUE,[[0,0,148],[1,0,0,0]],[1,[0,0,60],[1,0,0,0],0,0,0]];
  PERS tooldata tGarraRep:=[TRUE,[[20.1,0,127.5],[1,0,0,0]],[1,[0,0,60],[1,0,0,0],0,0,0]];
  CONST jointtarget jHomeMontaje:=[[-60,-15,15,0,90,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pPlanchaApr:=[[678.29,-629.49,383.66],[0.292808,0.216813,0.928754,-0.068355],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pPlancha:=[[755.43,-667.58,260.78],[0.292808,0.216813,0.928754,-0.068355],[-1,1,-2,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCojin5Apr:=[[1011.05,-35.9,702.21],[0,0.002059,0.999998,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCojin5:=[[1011.05,-35.9,384.07],[0,0.002059,0.999998,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDepPlanchaApr:=[[-1198.97,-124.2,243.21],[0,0.999998,-0.002059,0],[-2,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDepPlancha:=[[-1198.97,-124.2,93.21],[0,0.999998,-0.002059,0],[-2,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDepCojinApr:=[[-1197.05,343.3,283.21],[0,0.999998,-0.002059,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDepCojin:=[[-1197.05,343.3,133.21],[0,0.999998,-0.002059,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pReposaApr:=[[719.66,560.53,277.87],[-0.065682,0.934271,0.252591,0.242942],[0,-2,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pReposa:=[[753.32,580.16,208],[-0.065682,0.934271,0.252591,0.242942],[0,-2,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  ! Salida del soporte: algo inclinada para no rozar el tope
  CONST robtarget pReposaSale:=[[740.57,572.73,239.85],[-0.065682,0.934271,0.252591,0.242942],[0,-2,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDepRep1Apr:=[[-822.97,119.26,235.71],[0,0.999998,-0.002059,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDepRep1:=[[-822.97,119.26,85.71],[0,0.999998,-0.002059,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDepRep2Apr:=[[-911.97,119.62,235.71],[0,0.999998,-0.002059,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pDepRep2:=[[-911.97,119.62,85.71],[0,0.999998,-0.002059,0],[1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCajaApr:=[[-1099.38,-222.61,463.21],[0,0.999998,-0.002059,0],[-2,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCaja:=[[-1099.38,-222.61,313.21],[0,0.999998,-0.002059,0],[-2,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pAGV1Apr:=[[-9.89,-1078.1,358.21],[0,0.708561,0.705649,0],[-2,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pAGV1:=[[-9.89,-1078.1,258.21],[0,0.708561,0.705649,0],[-2,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pAGV2Apr:=[[-9.89,-1078.1,608.21],[0,0.708561,0.705649,0],[-2,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pAGV2:=[[-9.89,-1078.1,508.21],[0,0.708561,0.705649,0],[-2,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pAGV3Apr:=[[-9.89,-1078.1,858.21],[0,0.708561,0.705649,0],[-2,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pAGV3:=[[-9.89,-1078.1,758.21],[0,0.708561,0.705649,0],[-2,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  ! Cambiador: Sube = encima del puesto, Atras = brida retirada sin herramienta
  CONST robtarget pCambVentSube:=[[-139.41,907.95,763.71],[0.501028,-0.498969,0.501028,0.498969],[1,0,-1,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCambVent:=[[-139.41,907.95,593.71],[0.501028,-0.498969,0.501028,0.498969],[1,0,-1,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCambVentAtras:=[[-139.91,787.95,593.71],[0.501028,-0.498969,0.501028,0.498969],[1,0,-1,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCambGarraSube:=[[410.23,893.19,763.71],[0.501028,-0.498969,0.501028,0.498969],[0,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCambGarra:=[[410.23,893.19,593.71],[0.501028,-0.498969,0.501028,0.498969],[0,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST robtarget pCambGarraAtras:=[[409.74,773.19,593.71],[0.501028,-0.498969,0.501028,0.498969],[0,-1,0,1],[9E9,9E9,9E9,9E9,9E9,9E9]];
  ! Puntos de paso
  CONST jointtarget jPlancha_DepA:=[[-58,15,0,0,75,-72],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jPlancha_DepB:=[[-122,15,0,0,75,-28],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jDep_Cojin:=[[-113,15,0,0,75,4],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jCojin_Dep:=[[98,0,0,0,90,-10],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jDep_CambVent:=[[150,0,0,0,90,-15],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jCamb_Rep:=[[44,0,15,0,75,-48],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jRep_Dep:=[[86,-15,0,0,105,-47],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jDep_Rep:=[[106,-15,30,0,75,-38],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jDep_CambGarra:=[[135,0,0,0,90,8],[9E9,9E9,9E9,9E9,9E9,9E9]];
  CONST jointtarget jCaja_AGV:=[[-129.5,0,0,0,90,5.7],[9E9,9E9,9E9,9E9,9E9,9E9]];
ENDMODULE
