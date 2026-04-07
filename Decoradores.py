class Libro:
    def __init__(self, titulo, precio):
        self.__titulo = titulo
        self.__precio = precio

    @property
    def precio(self):
        return self.__precio

    @property
    def titulo(self):
        return self.__titulo

    @precio.setter
    def precio(self, nuevo_precio):
        if isinstance(nuevo_precio, (int, float)) and nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("Debe ingresar un numero valido en el precio")

    @titulo.setter
    def titulo(self, nuevo_titulo):
        if isinstance(nuevo_titulo, str):
            self.__titulo = nuevo_titulo
        else:
            print("Debe ingresar un texto valido en el titulo")

    def mostrar_info(self):
        print(f"\nEl Titulo del libro es: {self.__titulo}")
        print(f"El precio del libro es: {self.__precio}\n")
        print(f"\nEl titulo del libro es: {self.__titulo}, El precio del libro es: {self.__precio}\n")

def main():
    print("===== Creacion de objetos en POO =====")
    libro1 = Libro("El principito", 67676)
    libro2 = Libro("El quijote de la mancha", 450000)
    
    print(f"El nombre del libro 1 es: {libro1.titulo}")
    print(libro1.titulo)
    print(f"el precio del libro es:  {libro1.precio}")

    print(f"el nombre del libro 1 es : {libro1.titulo}  el precio del libro 1 es: {libro1.precio}")
    libro1.mostrar_info

    print("Actualizaciones el titulio\n")
    libro1.titulo = input ("Ingrese el nuevo titulo: == ")
    print(f"Titulo actualizado, ahora el nombre del libro 1 es: {libro1.titulo} ")

    print("El precio del libro es: ", libro1.precio ,"Actualizaremos el precui\n")
    libro1.precio = int(input ("Ingrese el nuevo precio: "))
    print(f"precio actualizado, ahora el precio del libro 1 es: {libro1.precio} ")

    print("los nuevos datos son")
    libro1.mostrar_info ()
    print(f"El nombre del libro 2 es: {libro2.titulo}")
    print(libro2.titulo)
    print(f"el precio del libro 2 es:  {libro2.precio}")

    print(f"el nombre del libro 1 es : {libro2.titulo}  el precio del libro 1 es: {libro2.precio}")
    libro2.mostrar_info()



if __name__ == "__main__":
    main()



    
