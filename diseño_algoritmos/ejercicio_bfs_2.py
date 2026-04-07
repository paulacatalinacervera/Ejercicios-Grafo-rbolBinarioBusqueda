#Cargamos la librería deque para implementar la cola en el algoritmo de búsqueda en anchura.
from collections import deque
#Definimos el diccionario que representa las estaciones del centro de bogotá y sus conexiones.
#Se carga en la memoría pera poder crear el grafo apartir de este.
metro2 = {
    "Portal Norte":   ["Toberín"],
    "Toberín":        ["Portal Norte", "Calle 142"],
    "Calle 142":      ["Toberín", "Calle 127"],
    "Calle 127":      ["Calle 142", "Pepe Sierra", "Alcalá"],
    "Pepe Sierra":    ["Calle 127", "Niza"],
    "Alcalá":         ["Calle 127", "Calle 100"],
    "Niza":           ["Pepe Sierra", "Calle 100"],
    "Calle 100":      ["Alcalá", "Niza", "Virrey"],
    "Virrey":         ["Calle 100", "Centro"],
    "Centro":         ["Virrey", "Portal Sur"],
    "Portal Sur":     ["Centro"],
}
#Definimos la clase Grafo para construir el grafo a partir de metro2
class Grafo:
    def __init__(self):
        self.lista_adyacencia = {}
    #Definimos el método agregar_nodo para agregar cada nodo al grafo.
    def agregar_nodo(self, nodo):
        if nodo not in self.lista_adyacencia:
            self.lista_adyacencia[nodo] = []
    #Definimos el método agregar_arista para agregar las conexiones entre nodos.
    def agregar_arista(self, origen, destino):
        #Nos aseguramos de que ambos nodos existan en la lista de adyacencia antes de
        #crear la conexion entre ellos, llamamos el método agregar_nodo.
        self.agregar_nodo(origen)
        self.agregar_nodo(destino)
        #Agregamos la conexión entre los nodos en ambas direcciones, ya que el grafo que contruimos
        #es un grafo no dirigido.
        self.lista_adyacencia[origen].append(destino)
        self.lista_adyacencia[destino].append(origen)
    #Definimos el método mostrar para imprimir la lista de adyacencia del grafo.
    def mostrar(self):
        for nodo, vecinos in self.lista_adyacencia.items():
            #Unimos los vecinos en una cadena de texto y los guardamos en la variable conexión.
            conexiones = ', '.join(vecinos)
            #se imprime el nodo y sus conexiones en el formato descrito.
            print(f"{nodo} → [{conexiones}]")
#Creamos una instancia de la clase Grafo en una variable llamada metro.
metro = Grafo()
#Creamos un conjunto llamado visitados para llevar un registro de las conexiones ya agregadas
#al grafo, esto con el fin de no agregar conexiones duplicadas, ya que es un grafo no dirigido y
#cada conexión se representa en ambas direcciones.
visitadas = set()
#Iteramos sobre el diccionario metro2.
for nodo in metro2:
    #Iteramos sobre las conexiones de cada nodo.
    for estacion in metro2[nodo]:
        #Verificamos si la conexion entre nodo y estación ya ha sido agregada al grafo,
        #verificando si la tupla (nodo, estacion) o (estacion, nodo) no se encuentra en el conjunto
        #visitados.
        if (nodo, estacion) not in visitadas and (estacion, nodo) not in visitadas:
            #si no se encuentra, agregamos la conexión al grafo utilizando el método agregar_arista.
            metro.agregar_arista(nodo, estacion)
            #Agregamos ambas tuplas al conjunto visitados para marcar la conexion como agregada
            #y evitar agregarla nuevamente en la iteración.
            visitadas.add((nodo, estacion))
#Finalmente mostramos la lista de adyacencia del grafo llamando el método mostrar desde
#la instancia de la clase Grafo.
metro.mostrar()

#Se nos imprime el grafo ya formado con sus nodos y conexiones como se ve acontinuación:
# Portal Norte → [Toberín]
# Toberín → [Portal Norte, Calle 142]
# Calle 142 → [Toberín, Calle 127]
# Calle 127 → [Calle 142, Pepe Sierra, Alcalá]
# Pepe Sierra → [Calle 127, Niza]
# Alcalá → [Calle 127, Calle 100]
# Niza → [Pepe Sierra, Calle 100]
# Calle 100 → [Alcalá, Niza, Virrey]
# Virrey → [Calle 100, Centro]
# Centro → [Virrey, Portal Sur]
# Portal Sur → [Centro]

#Definimos la función ruta_minima para encontrar la ruta más corta entre 2 nodos.
def ruta_minima(grafo, origen, destino):
    #Utilizamos una cola de la librería deque para almacenar los recorridos a medida que se 
    #van explorando en una variable llamada cola.
    cola = deque([[origen]])
    #Mientras que la cola no esté vacía.
    while cola:
        #Inicializamos una variable recorrido con el primer recorrido de la cola y
        #utilizando popleft para eliminarlo de la cola.
        recorrido = cola.popleft()
        #Obtenemos el último nodo agregado a la ruta actual y lo guardamos en la variable nodo.
        nodo = recorrido[-1]
        #Si el nodo es igual al destin, significa que hemos llegado al nodo destino.
        if nodo == destino:
            #Y retornamos el recorrido actual con la ruta más corta.
            return recorrido
        #Iteramos sobre los vecinos del nodo actual utilizando la lista de adyacencia del grafo.
        for vecino in grafo.lista_adyacencia[nodo]:
            #Si el vecino no ha sido visitado en el recorrido actual 
            #verificamos que el vecsino no esté marcado como visitado en la cola.
            if vecino not in recorrido:
                #Si el vecino no ha sido visitado se crea un nuevo recorrido agregando el vecino al recorrido
                #actual y se agrega a la cola para ser explorado.
                nuevo_recorrido = recorrido + [vecino]
                cola.append(nuevo_recorrido)
    #Si la cola se vacía sin encontrar el nodo destino, retorna None indicando que no hay
    #ruta disponible entre el nodo origen y destino.
    return None
#Finalmente llamamos la función ruta_minima con el grafo metro y elegimos el nodo 
#origen y destino.
print(ruta_minima(metro, "Portal Norte", "Centro"))
