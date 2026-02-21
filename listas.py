#Necesito crear un programa que almacene una lista de 200 notas
import random
notas = []
for i in range(5):
    
    notaSimulada=random.randint(1,5)
    notas.append(notaSimulada)
    


    #Metodos para tranformar, modificar, o administrar las listas
notas.insert(0,80)
notas.remove(80)      # Remove the first occurrence of value 1
notas.pop(0)         # Remove the item at index 0
notas.sort(reverse=True)  # Sort the list in descending order
notas.clear()          # Remove all items from the list
print(notas)