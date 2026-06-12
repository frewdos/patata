"""El complejo educacional “Chile 2030”, desea realizar una
aplicación computacional que le permita registrar en sus
establecimientos los alumnos a sus cursos.
2
Por tal razón le ha solicitado que cree un programa que le permita
a coordinación estudiantil registrar los alumnos que pertenezcan a
un curso en particular.
Como prototipo, usted desarrolla un algoritmo que permite
almacenar un número variable de alumnos a un curso, pero con
un máximo de 30 por curso.
Construya el código que responda a los siguientes resultados: """

while True:
    try:
        calum=int(input("Ingrese la cantidad de alumnos a registrar: "))
        if calum>0 and calum<=30:
            break
        raise ValueError
    except:
        print("La cantidad no puede ser superior a 30 y debe ser un num entero positivo")

lialum=[]

for i in range(calum):
    print("----Datos del alumno nro ",i+1,"----")
    alumno={}
    alumno["Nombre"]=input("Ingrese el nombre del alumno: ")
    alumno["Dirección"]=input("Ingrese la direccion del alumno: ")
    alumno["Telefono"]=input("Ingrese el telefono del alumno: ")
    lialum.append(alumno)

print(lialum)
