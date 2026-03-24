def main():
    robot1 = robotSoldador("soldador industrial","R001",6,"ACTIVO","MIG")
    Robot2 = RobotPinckAndPlace("Pinck And Place", "R002",4,"Activar",10)
    
    robot1.mostrarinformacion()
    print("tipo_soldadura:[robot1.Tipodesoldadura]")
    robot1.soldador() 
    
    print("\n---------\n")
    robot2.mostrarinformacion()
    print("capacidad de carga:(robot.capacidad_carga)kg")
if __name__=="main__":
    main()