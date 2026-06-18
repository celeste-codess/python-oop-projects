#Orintada a objetos, se hace el plano de la casa luego se ejecuta la parte que quiero y
#  las funciones que ocupo en cambio de que las modfifique

class Areas:

    def __init__(self, datos_recibidos):
        self.datos  = datos_recibidos

    def contar(self):
        if len(self.datos)== 1:
            radio = float(self.datos[0])
            resultado = 3.1416 * (radio * radio)
            print("El áreal del circulo es:", resultado)
            return resultado
        elif len(self.datos) == 2:#debe de ingresarlos separado x espacio
            base = float(self.datos[0])
            altura = float(self.datos[1])
            resultado = base * altura
            print("El área del rectángulo es:", resultado)
            return resultado
        else:
            print("Dato no valido:")
