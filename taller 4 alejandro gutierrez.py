#1. listas de numero 
"Numeros=(10,22,30,40,50,60,70,80,90,100)"
#2 imprimir 
#print("primer numero", Numeros[0])
#print("ultimo numero", Numeros[-1])
#rint("numero en la posicion 5", Numeros[5])
#print("mostrar lista en orden inverso",Numeros[::-1])


#ejericio numero 2 operaciones con lista
#Lista=["Manzana","pera","uva","banano"]
#Lista.append("mango")
#Lista.insert(1,"fresa")
#Lista.remove("banano")
#print("lista final",Lista)

#ejercicio 3 
'''numeros=list(range(1,21))
suma_total=sum(numeros)
N_mayor=max(numeros)
N_menor=min(numeros)
promedio=suma_total/len(numeros)'''

'''print("lista",numeros)
print("suma total", suma_total)
print("mayor",N_mayor)
print("menor",N_menor)
print("promedio",promedio)

#ejericcio 4
paises=("colombia","mexico","argentina","peru","chile")
print("tupla  original", paises)
try:
  paises[1]="peru"
except TypeError as e: print("error al intentar modificar tupla",e)'''

'''#ejericio 5
Numeros=[1,2,2,3,4,4,4,5,6,6,6,6]
for n in set(Numeros):
    print(f"el numero{n}aparece {Numeros.count(n)}veces")'''

'''#ejericio 6
persona={"nombre":"ana", "edad":25,"profesion":"ingieneria"}
persona["ciudad"]="bogota"
persona["edad"]= 26
del persona["profesion"]
print(persona)'''

'''#ejercicio 7 
agenda={"ana":"304380152","carlos":"3125876985","maria":"3116589856"}
print("el numero de ana es")
agenda["ana"]
agenda["carlos"]=3015479654
del agenda["maria"]
print("agenda actualizada",agenda)'''

'''#ejercicio 8
# Lista de estudiantes (cada uno es un diccionario)
estudiantes = [
    {"nombre": "Ana", "edad": 20, "nota": 4.5},
    {"nombre": "Emilio", "edad": 27, "nota": 5.0},
    {"nombre": "Camilo", "edad": 29, "nota": 3.0}
]

# Mostrar los nombres de los estudiantes
print("Nombres de los estudiantes:")
for estudiante in estudiantes:
 print("-", estudiante["nombre"])

# Calcular la mejor nota
mejor_nota = max(e["nota"] for e in estudiantes)

# Encontrar el estudiante con la nota más alta
estudiante_top = max(estudiantes, key=lambda e: e["nota"])

# Calcular el promedio de las notas
suma_notas = sum(e["nota"] for e in estudiantes)
cantidad_estudiantes = len(estudiantes)
promedio = suma_notas / cantidad_estudiantes

# Mostrar resultados
print("\nLa mejor nota es:", mejor_nota)
print("Estudiante con la mejor nota:", estudiante_top["nombre"])
print("Promedio de las notas:", round(promedio, 2))  # Redondeado a 2 decimales'''

#ejercicio 9

'''# Diccionario con productos y sus precios
productos = {"Pan": 1500, "huevos": 2000, "miel": 5000, "queso": 6000}

# Pedimos al usuario que ingrese el producto que quiere buscar
busqueda = input("Ingrese un producto: ").lower()  # Convertimos a minúsculas para hacer la búsqueda sin importar mayúsculas

# Creamos un diccionario para guardar los productos que coincidan con la búsqueda
resultados = {}

# Recorremos todos los productos y precios
for producto, precio in productos.items():
    # Convertimos el nombre del producto a minúsculas para comparar
    if busqueda in producto.lower():
        resultados[producto] = precio  # Guardamos el producto si coincide con la búsqueda

# Verificamos si encontramos algún producto que coincida
if resultados:
    print("Productos encontrados:")
    for producto, precio in resultados.items():
        print(f"- {producto}: {precio} pesos")
else:
    print("El producto no está en la lista")

# Calculamos el precio total de todos los productos
total = sum(productos.values())
print(f"\nEl precio total de todos los productos es {total} pesos")

# Buscamos el producto más caro y el más barato
mas_caro = max(productos, key=productos.get)
mas_barato = min(productos, key=productos.get)

print(f"El producto más caro es {mas_caro} con {productos[mas_caro]} pesos")
print(f"El producto más barato es {mas_barato} con {productos[mas_barato]} pesos")'''

#ejericio 10 

'''matriz=[[1,2,3],[4,5,6][7,8,9]]
print("matriz 3x3")
for fila in matriz:
    print(fila)

suma_diagonal=0
for i in range(3):
    suma_diagonal +=matriz[i][i]
    print(suma_diagonal)

    suma_columna=0
for i in range(3):
  suma_columna+=matriz[i][i]
print(suma_columna)'''