#Agendo la cita, leo la cita, y cancelo la cita, numero, mes y año y hora
#creo clase, declaro objeto aparte

citas = []

dia=input("Ingresa el día:")
mes=input("Ingresa el mes:")
anio=input("Ingresa el año:")
doctor=input("Ingresa el nombre de tu doctor:")
nombre=input("Ingresa tu nombre:")


class Cita:
    def __init__(self, dia, mes, anio, doctor,nombre):
        self.dia = dia
        self.mes = mes
        self.anio = anio
        self.doctor = doctor
        self.nombre = nombre

    
    def agendar(self):
        print(f" Hola {self.nombre} ya agende  tu cita el dia {self.dia}/{self.mes}/{self.anio}  con el Dr. {self.doctor}")

    def cambiar(self):
        print("Cambia los datos de tu cita:")
        self.dia = input("Nuevo día: ")
        self.mes = input("Nuevo mes: ")
        self.anio = input("Nuevo año: ")
        self.doctor = input("Nuevo doctor: ")

        
    def agregar(self):
        dia=input("Ingresa el día:")
        mes=input("Ingresa el mes:")
        anio=input("Ingresa el año:")
        doctor=input("Ingresa el nombre de tu doctor:")
        nombre=input("Ingresa tu nombre:")

        nueva = Cita(dia, mes, anio, doctor, nombre)
        citas.append(nueva)



    def eliminar(self):
        print(f"elimina tu cita")
        self.dia = ""
        self.mes = ""
        self.anio = ""
        self.doctor = ""
        self.nombre = ""

    def mostrar_todas(self):
        for c in citas:
            print(f" hola {c.nombre} tu cita es el {c.dia}/{c.mes}/{c.anio}  con el Dr. {c.doctor}")

    


# Crear objeto
mi_cita_check = Cita(dia, mes, anio, doctor, nombre)

mi_cita_check = Cita(dia, mes, anio, doctor, nombre)
citas.append(mi_cita_check)




def Que_deseas_hacer():
    opcion= input("que deseas hacer, selecciona la letra A, de agendar, la C de cambiar, la E de eliminar, la M de mostrar, la AGRE para agregar una cita o S de salir ")

    if opcion == "A":
            mi_cita_check.agendar()

    if opcion == "C":
            mi_cita_check.cambiar()

    if opcion == "E":
            mi_cita_check.eliminar()

    if opcion == "M":
           mi_cita_check.mostrar_todas()

    if opcion == "AGRE":
            mi_cita_check.agregar()
    
    return opcion


while True:
    opcion = Que_deseas_hacer()
    
    if opcion == "S":
            print("saliendo...")
            break

