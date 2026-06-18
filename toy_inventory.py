class Juguete:
    def __init__(self, nombre, origen, costo, marca, clasificacion) :
        self.nombre = nombre                
        self.origen = origen
        self.cambiar_costo(costo)
        self.marca = marca
        self.clasificacion = clasificacion

    def cambiar_nombre(self, nuevo_nombre):
        self.nombre = nuevo_nombre
    
    def cambiar_origen(self, nuevo_origen):
        self.origen = nuevo_origen

    def obtener_costo(self):
        return self.__costo
    def cambiar_costo(self, nuevo_costo):
        if nuevo_costo <= 0:
            print("Error, costo no puede ser negativo ni de 0, ingresa un costo nuevo")
        else:
            self.__costo = nuevo_costo

    def cambiar_marca(self, nueva_marca):
        self.marca = nueva_marca

    def obtener_clasificacion(self, clasificacion_seleccionada):
        self.clasificacion = clasificacion_seleccionada

    def describir_producto(self):
        print(f"Producto: {self.nombre} | Marca: {self.marca} | Precio: ${self.obtener_costo()} | Clasificacion: {self.clasificacion} |")



class Peluche(Juguete):
    def __init__(self, nombre, origen, costo, marca, clasificacion, material):
        super().__init__(nombre, origen, costo, marca, clasificacion)
        self.material = material
        # Corrección 3: A 'super().__init__' solo le pasamos los parámetros que pide el Padre
    
    def describir_producto(self):
        print(f"Peluche: {self.nombre} | Material: {self.material} | Precio: ${self.obtener_costo()}")

carrito = Juguete("Coche a escala", "japon", 150, "Hot Wheels", "Niños 3+")
Senor_Osito = Peluche("Señor Osito", "Mexico", 500, "Mattel", "Bebés", "Afelpado")      
   
carrito.describir_producto()
Senor_Osito.describir_producto()

