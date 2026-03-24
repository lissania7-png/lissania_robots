from clases.herencia1.robotIndustrial import RobotIndustrial
class RobotSoldador(RobotIndustrial):
    def __init__(self,nombre,codigo,numeroEjes,estado, tipo_soldadura):
        super().__init__(nombre,codigo,numeroEjes,estado)
        self.tipo_soldadura = tipo_soldadura 
    
    def Tipo_soldadura(self):
        self.Tipo_soldadura = "MIG"
        print("self.Tipo_soldadura" , "MIG")
        
    def Tipo_soldadura(self):
        self.tipo_soldadura = "TIG"
        print("self.Tipo_soldadura" , "TIG")
        
    def Tipo_soldadura(self):
        self.Tipo_soldadura = "punto"
        print("self.Tipo_soldadura" , "Punto")
        
    def sold(self):
        print(f"El robot esta realizandosoldadura [self.tipo_soldadura]")
         