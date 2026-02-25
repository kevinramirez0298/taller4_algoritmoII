import time

def obtener_elemento(lista):
    return lista [0]

def algoritmo_2(n):
    for i in range (n):
        print(i)

def algoritmo_3(n):
    for i in range(n):
        for j in range(n):
            print(i,j)

#medicion algoritmo1
lista = (range(30))

inicio = time.time()
obtener_elemento(lista)
t1 = time.time()
print("Tiempo Algoritmo1: ",t1-inicio)

#medicion algoritmo2
n=20

inicio = time.time()
algoritmo_2(n)
t2 = time.time()
print("Tiempo Algoritmo2: ",t2-inicio)

#medicion algorimo3
n=10

inicio = time.time()
algoritmo_3(n)
t3 = time.time()
print("Tiempo de algoritmo3: ",t3-inicio)








#Ejecuten el programa.
# Aumenten progresivamente los valores de n.
# Tomen captura de la gráfica.
# Respondan:

# ¿Cuál curva crece más rápido?
#R// la curva que crece mas rapido es la O(n^2) cuadratica ya que con solo 10 datos se empieza a aumentar el rendimiento.

# ¿Cuál casi no cambia?
#R// O(n) lineal y O(long n) logaritmica son muy constantes en el rendimiento al procesar los datos

# ¿Por qué O(n²) se vuelve inviable rápidamente?
#R// se vuelve inviable rapidamenta porque tiene muchos algoritmos con muchos ciclos repetitivos y disminuye la capacidad de procesar los datos.