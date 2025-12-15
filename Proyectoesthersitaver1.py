'''
TEMA: Proyecto final
EQUIPO: 02   FECHA:05/12/2025
PROGRAMA: Diseño de una calculadora que realice
problemas relacionados a la materia de "Mecánica
Newtoniana"
'''
from math import *
import time
import os
from cryptography.fernet import Fernet

class Menu:
    def __init__(self):
        self.opc=0.0
        self.continuar=""
        
    def Ej(self):
        print(''' Calculadora de mecanica Newtoniana, elija una opción:
    [1]Movimiento rectilineo uniforme
    [2]Movimiento uniformemente acelerado
    [3]Tiro vertical
    [4]Tiro parabolico
    [?]newcontra
    [5]Salir ''')
        while True:
            if self.opc == 5:
                break
            try:
                self.opc=int(input('Porfavor seleccione su opción:'))
                match self.opc:
                    case 1:
                        MRU()
                    case 2:
                        MRUA()
                    case 3:
                        TiroVertical()
                    case 4:
                        print('''Bienvenido a la opción "Tiro parabolico"
        porfavor introduzca los datos necesarios''')
                    case 5:
                        print('Saliendo del programa')
                        break
                    case 6:
                        Newcontra()
                    case _:
                        print('Opción no valida, porfavor introduzca una opción valida')
            except ValueError:
                print('Porfavor introduzca un número entero')
            if self.continuar=="no" or self.continuar=="No" or self.continuar=="NO":
                break

class Contraseña(Menu):
    def __init__(self,):
        super().__init__()
        self.Check
        self.contra="holapapu"
        self.contra2=""
        self.op=""
        self.ruta="contraseña.txt"
        self.keyruta="key.key"
        self.contra3=""

    def Check(self):
        while True:
            print("ingrese la contraseña para poder continuar")
            self.contra2=input("")
            if os.path.exists(self.ruta) and os.path.exists(self.keyruta):
                with open(self.keyruta, "rb") as k:
                    key = k.read()
                with open(self.ruta, "rb") as f:
                    contra_cifrada = f.read()
                cif = Fernet(key)
                contra_real = cif.decrypt(contra_cifrada).decode()
                if self.contra2 == contra_real:
                    print("contraseña correcta")
                    super().Ej()
                    break
                else:
                    print("contraseña incorrecta")
                
            elif self.contra2 == self.contra:
                print("contraseña correcta")
                super().Ej()
                break
            else:
                print("contraseña incorrecta")
            while True:
                try:
                    print("Desea intentar denuevo? Si No (se terminara el programa si elige que no)")
                    self.op=input("")
                    if self.op == "si" or self.op == "Si" or self.op == "SI" or self.op == "sI":
                        break
                    elif self.op == "no" or self.op == "No" or self.op == "NO" or self.op == "nO":
                        break
                    else:
                        print("opcion no valida")
                except ValueError:
                    print("opcion no valida")
            if self.op == self.op == "no" or self.op == "No" or self.op == "NO" or self.op == "nO":
                break

class Newcontra(Menu):
    def __init__(self):
        super().__init__()
        self.newcontra = b""
        self.newnew()

    def newnew(self):
        print("ingrese la nueva contraseña")
        self.newcontra = input("").encode()
        key = Fernet.generate_key()
        with open("key.key", "wb") as f:
            f.write(key)
        cif = Fernet(key)
        contracif = cif.encrypt(self.newcontra)
        with open("contraseña.txt", "wb") as adios:
            adios.write(contracif)
        print("contraseña actualizada")
        super().Ej()
                
class Portada(Contraseña):
    def __init__(self):
        super().__init__()
        self.Dp()
        self.Bp()
        self.hola=""
        self.pol = "Presentada por:    Morales Gonzalez Juan Pablo"

    def Dp(self):
        texto_portada = """
             INSTITUTO POLITECNICO NACIONAL
    Escuela Superior de Ingenieria Mecanica y Electrica
      Unidad de aprendizaje: Fundamentos de programación
        Integrantes: Morales Gonzalez Juan Pablo
              Molina Delgado Samuel Alejandro
              Presione enter para continuar
        """

        for caracter in texto_portada:
            print(caracter, end="")
            time.sleep(0.005)

    def Bp(self):
        self.hola=input("")
        for i in range(0,50):
            print("\n")
        super().Check()

class MRU(Menu):
    def __init__(self):
        super().__init__()
        self.ExplicacionMru()
        self.Defvar()
        self.n=0
        self.desc=""
        self.v=0.0
        self.t=0.0
        self.d=0.0

    def ExplicacionMru(self):
        for i in range(0,50):
            print("\n")
        print("El movimiento rectilíneo uniforme (MRU) es el movimiento de un objeto en línea recta con velocidad constante")
        print("y sin aceleración. Esto significa que el objeto recorre distancias iguales en intervalos de tiempo iguales")
        print("formula v=d/t")
    

    def Defvar(self):
        print("Que variable desea encontrar (v, d, t)")
        try:
            self.desc=input("")
            if self.desc == "v":
                self.Calcv()
            elif self.desc == "d":
                self.Calcd()
            elif self.desc == "t":
                self.Calct()
        except ValueError:
            print("opcion invalida")
        self.Volvermenumru()    

    def Calcv(self):
        try:
            print("Formula v=d/t")
            print("Ingrese la distancia (m)")
            self.d=float(input(""))
            print("Ingrese el tiempo (s)")
            self.t=float(input(""))
            self.v= (self.d)/(self.t)
            print(f"El resultado es: {self.v}")
            print("Desea almacenar los datos de su calculo en un archivo?")
            desc1 = input("")
            if desc1 == "si" or desc1 == "Si" or desc1 == "sI" or desc1 == "SI":
                print("En que tipo de archivo desea que se almacene?")
                print(" (1) .txt (2) .csv")
                while True:
                    desc2 = int(input(""))
                    if desc2 == 2:
                        with open("roldecanelaconbetun1.csv", "w", newline="") as objhola:
                                objhola.write(str(self.d) + ", " + str(self.t) + "\n")
                                objhola.write(str(self.v) + "\n")
                                objhola.close()
                                break
                    elif desc2 == 1:
                        with open("roldecanelaconbetun1.txt", "w") as objhola:
                                objhola.write(str(self.d) + ", " + str(self.t) + "\n")
                                objhola.write(str(self.v) + "\n")
                                objhola.close()
                                break
                    else:
                        print("porfavor seleccione una opcion valida")
                        
        except ValueError:
            print("ingrese datos correctos porfavor")
                    

    def Calcd(self):
        try:
            print("Formula d=t*v")
            print("Ingrese la velocidad (v)")
            self.v = float(input(""))
            print("Ingrese el tiempo (t)")
            self.t = float(input(""))
            self.d = self.v * self.t
            print(f"El resultado es: {self.d}")

            print("Desea almacenar los datos de su calculo en un archivo?")
            desc1 = input("")
            if desc1 == "si" or desc1 == "Si" or desc1 == "sI" or desc1 == "SI":
                print("En que tipo de archivo desea que se almacene?")
                print(" (1) .txt (2) .csv")
                while True:
                    desc2 = int(input(""))
                    if desc2 == 2:
                        with open("roldecanelaconbetun2.csv", "w", newline="") as objhola:
                            objhola.write(str(self.t) + ", " + str(self.v) + "\n")
                            objhola.write(str(self.d) + "\n")
                        break
                    elif desc2 == 1:
                        with open("roldecanelaconbetun2.txt", "w") as objhola:
                            objhola.write(str(self.t) + ", " + str(self.v) + "\n")
                            objhola.write(str(self.d) + "\n")
                        break
                    else:
                        print("Por favor seleccione una opcion valida")

        except ValueError:
            print("Ingrese datos correctos por favor")


    def Calct(self):
        try:
            print("Formula t=d/v")
            print("Ingrese la distancia (m)")
            self.d = float(input(""))
            print("Ingrese la velocidad (v)")
            self.v = float(input(""))
            self.t = self.d / self.v
            print(f"El resultado es: {self.t}")

            print("Desea almacenar los datos de su calculo en un archivo?")
            desc1 = input("")
            if desc1 == "si" or desc1 == "Si" or desc1 == "sI" or desc1 == "SI":
                print("En que tipo de archivo desea que se almacene?")
                print(" (1) .txt (2) .csv")
                while True:
                    desc2 = int(input(""))
                    if desc2 == 2:
                        with open("roldecanelaconbetun3.csv", "w", newline="") as objhola:
                            objhola.write(str(self.d) + ", " + str(self.v) + "\n")
                            objhola.write(str(self.t) + "\n")
                        break
                    elif desc2 == 1:
                        with open("roldecanelaconbetun3.txt", "w") as objhola:
                            objhola.write(str(self.d) + ", " + str(self.v) + "\n")
                            objhola.write(str(self.t) + "\n")
                        break
                    else:
                        print("Por favor seleccione una opcion valida")

        except ValueError:
            print("Ingrese datos correctos por favor")
        except ZeroDivisionError:
            print("La velocidad no puede ser cero")

    def Volvermenumru(self):
        while True:
            try:
                print("¿Desea realizar otro calculo? Si No")
                op = input("")
                if op == "si" or op == "Si" or op == "SI" or op == "sI":
                    MRU()
                    break
                elif op == "no" or op == "No" or op == "NO" or op == "nO":
                    super().Ej()  
                    break
                else:
                    print("Opción inválida.")
            except ValueError:
                print("opcion invalida")

class MRUA(Menu):
    def __init__(self):
        super().__init__()
        self.ExplicacionMrua()
        self.Defvar()
        self.vf = 0.0
        self.vo = 0.0
        self.a = 0.0
        self.t = 0.0
        self.x = 0.0
        self.desc = ""

    def ExplicacionMrua(self):
        for i in range(0,50):
            print("\n")
        print("El movimiento rectilíneo uniformemente acelerado (MRUA) es un movimiento en el que un objeto")
        print("se desplaza en línea recta con una aceleración constante")
        print("Formulas:")
        print("Vf^2=Vo^2+2ax")
        print("Vf=Vo+at")
        print("x=((Vf+Vo)/2)*t")
        print("x=Vot+((at^2)/2)")

    def Defvar(self):
        print("Que variable desea encontrar (Vf, Vo, a, x, t)")
        try:
            self.desc=input("")
            if self.desc == "Vf" or self.desc == "vf":
                self.Calcvf()
            elif self.desc == "Vo" or self.desc == "vo":
                self.Calcvo()
            elif self.desc == "t":
                self.Calct()
            elif self.desc == "x":
                self.Calcx()
            elif self.desc == "a":
                self.Calca()
        except ValueError:
            print("opcion invalida")
        self.Volvermenumru()
        
    def Calcvf(self):
        try:
            print("Para calcular Vf puedes usar:")
            print("1) Vf = Vo + a·t")
            print("2) Vf = √(Vo² + 2·a·x)")
            opc = int(input("Elige la fórmula a usar (1 o 2): "))

            if opc == 1:
                print("Ingrese Vo:")
                self.vo = float(input(""))
                print("Ingrese a:")
                self.a = float(input(""))
                print("Ingrese t:")
                self.t = float(input(""))
                self.vf = self.vo + self.a * self.t
                datos = f"{self.vo}, {self.a}, {self.t}"

            elif opc == 2:
                print("Ingrese Vo:")
                self.vo = float(input(""))
                print("Ingrese a:")
                self.a = float(input(""))
                print("Ingrese x:")
                self.x = float(input(""))
                self.vf = sqrt(self.vo**2 + 2 * self.a * self.x)
                datos = f"{self.vo}, {self.a}, {self.x}"

            else:
                print("Opción inválida")
                return

            print(f"Resultado Vf = {self.vf}")

            print("Desea almacenar los datos de su calculo en un archivo?")
            if input("") in ["si", "Si", "SI", "sI"]:
                print("(1) .txt (2) .csv")
                while True:
                    op = int(input(""))
                    if op == 1:
                        with open("roldecanelaconbetun4.txt", "w") as f:
                            f.write(datos + "\n" + str(self.vf))
                        break
                    elif op == 2:
                        with open("roldecanelaconbetun4.csv", "w", newline="") as f:
                            f.write(datos + "\n" + str(self.vf))
                        break
                    else:
                        print("Opción inválida")

        except ValueError:
            print("Ingrese datos correctos")
        except ZeroDivisionError:
            print("No se puede dividir entre cero")

    def Calcvo(self):
        try:
            print("Formulas posibles para Vo:")
            print("1) Vo = Vf - a·t")
            print("2) Vo = √(Vf² - 2·a·x)")
            opc = int(input("Elige fórmula (1 o 2): "))

            if opc == 1:
                print("Ingrese Vf:")
                self.vf = float(input(""))
                print("Ingrese a:")
                self.a = float(input(""))
                print("Ingrese t:")
                self.t = float(input(""))
                self.vo = self.vf - self.a * self.t
                datos = f"{self.vf}, {self.a}, {self.t}"

            elif opc == 2:
                print("Ingrese Vf:")
                self.vf = float(input(""))
                print("Ingrese a:")
                self.a = float(input(""))
                print("Ingrese x:")
                self.x = float(input(""))
                self.vo = sqrt(self.vf**2 - 2 * self.a * self.x)
                datos = f"{self.vf}, {self.a}, {self.x}"

            else:
                print("Opción inválida")
                return

            print(f"Resultado Vo = {self.vo}")

            print("Desea guardar el cálculo?")
            if input("") in ["si", "Si", "SI", "sI"]:
                print("(1) .txt (2) .csv")
                while True:
                    op = int(input(""))
                    if op == 1:
                        with open("roldecanelaconbetun5.txt", "w") as f:
                            f.write(datos + "\n" + str(self.vo))
                        break
                    elif op == 2:
                        with open("roldecanelaconbetun5.csv", "w", newline="") as f:
                            f.write(datos + "\n" + str(self.vo))
                        break
                    else:
                        print("Opción inválida")

        except ValueError:
            print("Ingrese datos correctos")
        except ZeroDivisionError:
            print("No se puede dividir entre cero")

    def Calca(self):
        try:
            print("Formulas posibles para a:")
            print("1) a = (Vf - Vo) / t")
            print("2) a = (Vf² - Vo²) / (2·x)")
            opc = int(input("Elige fórmula (1 o 2): "))

            if opc == 1:
                self.vf = float(input("Ingrese Vf: "))
                self.vo = float(input("Ingrese Vo: "))
                self.t = float(input("Ingrese t: "))
                self.a = (self.vf - self.vo) / self.t
                datos = f"{self.vf}, {self.vo}, {self.t}"

            elif opc == 2:
                self.vf = float(input("Ingrese Vf: "))
                self.vo = float(input("Ingrese Vo: "))
                self.x = float(input("Ingrese x: "))
                self.a = (self.vf**2 - self.vo**2) / (2 * self.x)
                datos = f"{self.vf}, {self.vo}, {self.x}"

            else:
                print("Opción inválida")
                return

            print(f"Resultado a = {self.a}")

            print("Desea guardar el cálculo?")
            if input("") in ["si", "Si", "SI", "sI"]:
                print("(1) .txt (2) .csv")
                while True:
                    op = int(input(""))
                    if op == 1:
                        with open("roldecanelaconbetun6.txt", "w") as f:
                            f.write(datos + "\n" + str(self.a))
                        break
                    elif op == 2:
                        with open("roldecanelaconbetun6.csv", "w", newline="") as f:
                            f.write(datos + "\n" + str(self.a))
                        break
                    else:
                        print("Opción inválida")

        except ValueError:
            print("Ingrese datos correctos")
        except ZeroDivisionError:
            print("No se puede dividir entre cero")


    def Calcx(self):
        try:
            print("Formulas posibles para x:")
            print("1) x = ((Vf + Vo)/2)·t")
            print("2) x = Vo·t + (1/2)·a·t²")
            opc = int(input("Elige fórmula (1 o 2): "))

            if opc == 1:
                print("Ingrese Vf:")
                self.vf = float(input(""))
                print("Ingrese Vo:")
                self.vo = float(input(""))
                print("Ingrese t:")
                self.t = float(input(""))
                self.x = ((self.vf + self.vo) / 2) * self.t
                datos = f"{self.vf}, {self.vo}, {self.t}"

            elif opc == 2:
                print("Ingrese Vo:")
                self.vo = float(input(""))
                print("Ingrese a:")
                self.a = float(input(""))
                print("Ingrese t:")
                self.t = float(input(""))
                self.x = self.vo * self.t + 0.5 * self.a * self.t**2
                datos = f"{self.vo}, {self.a}, {self.t}"

            else:
                print("Opción inválida")
                return

            print(f"Resultado x = {self.x}")

            print("Desea almacenar los datos de su calculo en un archivo?")
            if input("") in ["si", "Si", "SI", "sI"]:
                print("(1) .txt (2) .csv")
                while True:
                    op = int(input(""))
                    if op == 1:
                        with open("roldecanelaconbetun7.txt", "w") as f:
                            f.write(datos + "\n" + str(self.x))
                        break
                    elif op == 2:
                        with open("roldecanelaconbetun7.csv", "w", newline="") as f:
                            f.write(datos + "\n" + str(self.x))
                        break
                    else:
                        print("Opción inválida")

        except ValueError:
            print("Ingrese datos correctos")
        except ZeroDivisionError:
            print("No se puede dividir entre cero")

    def Calct(self):
        try:
            print("Formulas posibles para t:")
            print("1) t = (Vf - Vo) / a")
            print("2) Ecuación cuadrática de x = Vo·t + (1/2)·a·t²")
            opc = int(input("Elige fórmula (1 o 2): "))

            if opc == 1:
                print("Ingrese Vf:")
                self.vf = float(input(""))
                print("Ingrese Vo:")
                self.vo = float(input(""))
                print("Ingrese a:")
                self.a = float(input(""))
                self.t = (self.vf - self.vo) / self.a
                datos = f"{self.vf}, {self.vo}, {self.a}"
                resultado = self.t

            elif opc == 2:
                print("Ingrese x:")
                self.x = float(input(""))
                print("Ingrese Vo:")
                self.vo = float(input(""))
                print("Ingrese a:")
                self.a = float(input(""))

                A = 0.5 * self.a
                B = self.vo
                C = -self.x
                disc = B**2 - 4*A*C

                if disc < 0:
                    print("No hay solución real")
                    return

                t1 = (-B + sqrt(disc)) / (2*A)
                t2 = (-B - sqrt(disc)) / (2*A)
                print(f"Soluciones: t1 = {t1}, t2 = {t2}")
                datos = f"{self.x}, {self.vo}, {self.a}"
                resultado = f"{t1}, {t2}"

            else:
                print("Opción inválida")
                return

            print("Desea almacenar los datos de su calculo en un archivo?")
            if input("") in ["si", "Si", "SI", "sI"]:
                print("(1) .txt (2) .csv")
                while True:
                    op = int(input(""))
                    if op == 1:
                        with open("roldecanelaconbetun8.txt", "w") as f:
                            f.write(datos + "\n" + str(resultado))
                        break
                    elif op == 2:
                        with open("roldecanelaconbetun8.csv", "w", newline="") as f:
                            f.write(datos + "\n" + str(resultado))
                        break
                    else:
                        print("Opción inválida")

        except ValueError:
            print("Ingrese datos correctos")
        except ZeroDivisionError:
            print("No se puede dividir entre cero")

        
    def Volvermenumru(self):
        while True:
            try:
                print("¿Desea realizar otro calculo? Si No")
                op = input("")
                if op == "si" or op == "Si" or op == "SI" or op == "sI":
                    MRUA() 
                    break
                elif op == "no" or op == "No" or op == "NO" or op == "nO":
                    super().Ej()  
                    break
                else:
                    print("Opción inválida.")
            except ValueError:
                print("opcion invalida")

class TiroVertical(Menu):
    def __init__(self):
        super().__init__()
        self.ExplicacionTV()
        self.vo = 0.0
        self.vf = 0.0
        self.t = 0.0
        self.y = 0.0
        self.g = -9.81
        self.desc = ""
        self.Defvar()

    def ExplicacionTV(self):
        for i in range(0,50):
            print("\n")
        print("El tiro vertical es un movimiento rectilíneo uniformemente acelerado")
        print("donde un objeto se lanza verticalmente bajo la acción de la gravedad.")
        print("Se considera positiva la dirección hacia arriba.")
        print("Formulas:")
        print("Vf = Vo + g·t")
        print("y = Vo·t + (1/2)·g·t²")
        print("Vf² = Vo² + 2·g·y")

    def Defvar(self):
        print("Que variable desea encontrar (Vf, Vo, y, t)")
        try:
            self.desc = input("")
            if self.desc == "Vf" or self.desc == "vf":
                self.Calcvf()
            elif self.desc == "Vo" or self.desc == "vo":
                self.Calcvo()
            elif self.desc == "y":
                self.Calcy()
            elif self.desc == "t":
                self.Calct()
        except ValueError:
            print("Opcion invalida")
        self.VolvermenuTV()

    def Calcvf(self):
        try:
            print("Formulas posibles para Vf:")
            print("1) Vf = Vo + g·t")
            print("2) Vf = √(Vo² + 2·g·y)")
            opc = int(input("Elige fórmula (1 o 2): "))

            if opc == 1:
                self.vo = float(input("Ingrese Vo: "))
                self.t = float(input("Ingrese t: "))
                self.vf = self.vo + self.g * self.t
                datos = f"{self.vo}, {self.t}"

            elif opc == 2:
                self.vo = float(input("Ingrese Vo: "))
                self.y = float(input("Ingrese y: "))
                self.vf = sqrt(self.vo**2 + 2 * self.g * self.y)
                datos = f"{self.vo}, {self.y}"

            else:
                print("Opción inválida")
                return

            print(f"Resultado Vf = {self.vf}")

            print("Desea almacenar los datos de su calculo en un archivo?")
            if input("") in ["si","Si","SI","sI"]:
                print("(1) .txt (2) .csv")
                while True:
                    op = int(input(""))
                    if op == 1:
                        with open("tirovertical_vf.txt","w") as f:
                            f.write(datos + "\n" + str(self.vf))
                        break
                    elif op == 2:
                        with open("tirovertical_vf.csv","w",newline="") as f:
                            f.write(datos + "\n" + str(self.vf))
                        break
                    else:
                        print("Opción inválida")

        except ValueError:
            print("Ingrese datos correctos")


    def Calcvo(self):
        try:
            print("Formula usada:")
            print("Vo = Vf - g·t")

            self.vf = float(input("Ingrese Vf: "))
            self.t = float(input("Ingrese t: "))
            self.vo = self.vf - self.g * self.t
            datos = f"{self.vf}, {self.t}"

            print(f"Resultado Vo = {self.vo}")

            print("Desea guardar el cálculo?")
            if input("") in ["si","Si","SI","sI"]:
                print("(1) .txt (2) .csv")
                op = int(input(""))
                with open(f"tirovertical_vo.{ 'txt' if op==1 else 'csv'}","w") as f:
                    f.write(datos + "\n" + str(self.vo))

        except ValueError:
            print("Ingrese datos correctos")

    def Calcy(self):
        try:
            print("Formulas posibles para y:")
            print("1) y = Vo·t + (1/2)·g·t²")
            print("2) y = (Vf² - Vo²) / (2·g)")
            opc = int(input("Elige fórmula (1 o 2): "))

            if opc == 1:
                self.vo = float(input("Ingrese Vo: "))
                self.t = float(input("Ingrese t: "))
                self.y = self.vo * self.t + 0.5 * self.g * self.t**2
                datos = f"{self.vo}, {self.t}"

            elif opc == 2:
                self.vf = float(input("Ingrese Vf: "))
                self.vo = float(input("Ingrese Vo: "))
                self.y = (self.vf**2 - self.vo**2) / (2 * self.g)
                datos = f"{self.vf}, {self.vo}"

            else:
                print("Opción inválida")
                return

            print(f"Resultado y = {self.y}")

            print("Desea guardar el cálculo?")
            if input("") in ["si","Si","SI","sI"]:
                print("(1) .txt (2) .csv")
                op = int(input(""))
                with open(f"tirovertical_y.{ 'txt' if op==1 else 'csv'}","w") as f:
                    f.write(datos + "\n" + str(self.y))

        except ValueError:
            print("Ingrese datos correctos")

    def Calct(self):
        try:
            print("Formulas posibles para t:")
            print("1) t = (Vf - Vo) / g")
            print("2) Ecuación cuadrática (y = Vo·t + 1/2·g·t²)")
            opc = int(input("Elige fórmula (1 o 2): "))

            if opc == 1:
                self.vf = float(input("Ingrese Vf: "))
                self.vo = float(input("Ingrese Vo: "))
                self.t = (self.vf - self.vo) / self.g
                datos = f"{self.vf}, {self.vo}"
                resultado = self.t

            elif opc == 2:
                self.y = float(input("Ingrese y: "))
                self.vo = float(input("Ingrese Vo: "))

                A = 0.5 * self.g
                B = self.vo
                C = -self.y

                disc = B**2 - 4*A*C
                if disc < 0:
                    print("No hay solución real")
                    return

                t1 = (-B + sqrt(disc)) / (2*A)
                t2 = (-B - sqrt(disc)) / (2*A)
                resultado = f"{t1}, {t2}"
                datos = f"{self.y}, {self.vo}"

                print(f"Soluciones: t1 = {t1}, t2 = {t2}")

            else:
                print("Opción inválida")
                return

            print("Desea guardar el cálculo?")
            if input("") in ["si","Si","SI","sI"]:
                print("(1) .txt (2) .csv")
                op = int(input(""))
                with open(f"tirovertical_t.{ 'txt' if op==1 else 'csv'}","w") as f:
                    f.write(datos + "\n" + str(resultado))

        except ValueError:
            print("Ingrese datos correctos")
        except ZeroDivisionError:
            print("No se puede dividir entre cero")


    def VolvermenuTV(self):
        while True:
            print("¿Desea realizar otro calculo? Si No")
            op = input("")
            if op in ["si","Si","SI","sI"]:
                TiroVertical()
                break
            elif op in ["no","No","NO","nO"]:
                super().Ej()
                break
            else:
                print("Opción inválida")



hola = Portada()
