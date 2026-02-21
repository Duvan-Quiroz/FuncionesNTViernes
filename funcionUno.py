"""def crear_lista_de_estudiantes(cantidadEstudiantes):

    estudiantes=[]
    for i in range(cantidadEstudiantes):
        estudiante={}
        estudiante["id"]=input("id:")
        estudiante["nombre"]=input("nombre:")
        estudiante["Documento"]=input("Documento:")
        estudiante["correo"]=input("correo:")
        estudiante["telefono"]=input("telefono:")
        estudiante["promedio"]=input("promedio:")
        estudiante["semestre"]=input("semestre:")
        estudiante["esBecado"]=input("tienes Beca?:")
        estudiantes.append(estudiante)
    return estudiantes

        
#Invocando la funcion
resultado=crear_lista_de_estudiantes(2)
print(resultado)""" 

#crear una lista de 20 notas
import random
def crear_lista_de_notas(cantidadNotas):
    notas=[]
    for _ in range(cantidadNotas):
        nota=random.randint(1,5)
        notas.append(nota)  
    return notas