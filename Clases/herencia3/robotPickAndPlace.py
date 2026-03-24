class RobotPickAndPlace(RobotIndustrial):
    def __init__(self,nombre,codigo,numeroEjes,estado, capacidad_carga):
        super().__init__(nombre,codigo,numeroEjes,estado)
        self.capacidad_carga = capacidad_carga
    
    def moverObjeto(self):
        print("El robot está moviendo un objeto")
        