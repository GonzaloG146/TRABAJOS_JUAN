class padre:
    def __init__(self, mensaje, color_ojos, tipo_sangre):
        self.mensaje = mensaje
        self.color_ojos = color_ojos
        self.tipo_sangre = tipo_sangre
class Hijo(padre):
    def __init__(self, mensaje, color_ojos, tipo_sangre, nombre, genero, estatura):
        super().__init__(mensaje, color_ojos, tipo_sangre)
        self.nombre = nombre 
        self.genero = genero 
        self.estatura = estatura
         
def main():
    obj = Hijo("Hola desde la clase padre", "Verdes", "O+", "Luis", "Femenino", 1.67)
    print(f"{obj.mensaje}, {obj.nombre} \n")
    print(obj.mensaje)
    print(obj.nombre)
    
if __name__ == "__main__":
    
    main()
    
        
        