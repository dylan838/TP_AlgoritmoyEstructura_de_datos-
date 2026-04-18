#eje 22:
#El problema de la mochila Jedi. Suponga que un Jedi (Luke Skywalker, Obi-Wan Kenobi, Rey u
#otro, el que más le guste) está atrapado, pero muy cerca está su mochila que contiene muchos
#objetos. Implementar una función recursiva llamada “usar la fuerza” que le permita al Jedi “con
#ayuda de la fuerza” realizar las siguientes actividades:

#a. sacar los objetos de la mochila de a uno a la vez hasta encontrar un sable de luz o que no
#queden más objetos en la mochila;

#b. determinar si la mochila contiene un sable de luz y cuantos objetos fueron necesarios sa-
#car para encontrarlo;

#c. Utilizar un vector para representar la mochila.

def usar_la_fuerza(mochila):
    if len(mochila) == 0:
       return (False, 0)

    if mochila [0] == 'sable':
       return (True, 0)

    else:
         encontrado, cantidad = usar_la_fuerza(mochila[1:])
         return (encontrado, cantidad + 1)  

mochila = ["comida", "mapa", "botella", "sable", "ropa"]

resultado = usar_la_fuerza(mochila)

print("¿Hay sable?:", resultado[0])
print("Objetos sacados:", resultado[1]) 