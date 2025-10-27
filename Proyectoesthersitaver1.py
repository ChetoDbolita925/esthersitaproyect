"""
Agenda que lleve
-Altas
-Bajas
-Cambios
Hasta ahora eso... creo jsakdja
"""
usuarioglob=[]
contraseñaglob=[]
correoglob=[]

class CrearSesion:
    def __init__(self):
        self.usuario=""
        self.contraseña=""
        self.correo=""

    def Datos(self):
        while 1:
            print("Ingrese su usuario")
            self.usuario=input("")
            if len(usuarioglob)!=0:
                for i in usuarioglob:
                    if i == self.usuario:
                        print("usuario ya existente, intentelo de nuevo o inicie sesión")
                        break
            else:
                usuarioglob.append(self.usuario)
                break
        while 1:
            print("Ingrese su contraseña")
            self.contraseña=input("")
            print("confirme su contraseña")
            self.contraseña2=input("")
            if self.contraseña==self.contraseña2:
                contraseñaglob.append(self.contraseña)
                break
            else:
                while 1:
                    print("Las contraseñas no coinciden desea intentar denuevo?")
                    decision=input("")
                    if decision=="no" or decision=="No" or decision=="NO" or decision=="nO":
                        return
                    elif decision=="si" or decision=="Si" or decision=="SI" or decision=="sI":
                        break
                    else:
                        print("eliga una opcion valida (si/no)")
        while 1:
            print("Ingrese su correo")
            self.correo=input("")
            if len(correoglob)!=0:
                for i in correoglob:
                    if i==self.correo:
                        print("correo ya usado en otra cuenta, intentelo de nuevo o inicie sesión")
            else:
                correoglob.append(self.correo)
                break

hola=CrearSesion()
hola.Datos()
polla=len(usuarioglob)
for i in range (polla):
    print(usuarioglob[i])
    print(contraseñaglob[i])
    print(correoglob[i])
        
