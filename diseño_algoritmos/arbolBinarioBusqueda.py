#Creamos la clase Nodo que representa cada nodo en el árbol binario de búsqueda con su valor 
#puede tener hijo izquiero y derecho
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

#Creamos la clase BST que representa el árbol binario de busqueda ya formado.
class BST:
    def __init__(self):
        #Se crea el atributo taiz como None indicando que el árbol inicialmente está vacio.
        self.raiz = None
        
    #Definimos el método público insertar que recibe un valor.
    def insertar(self, valor):
        #Se llama el método privado _insertar pasando la raiz del árbol y su valor 
        #para comenzar a insertar el valor en el lugar correcto del árbol.
        self.raiz = self._insertar(self.raiz, valor)

    #Definimos el método privado _insertar que recibe un nodo y un valor.
    def _insertar(self, nodo, valor):
        if nodo is None:
            #Si el nodo es none crea un nuevo nodo en el árbol con su valor y lo retorna.
            return Nodo(valor)
        #Si el valor a insertar es menor que el valor del nodo actual, se llama recursivamente
        #el método _insertar para insertar el valor en el lado izquierdo del nodo actual.
        if valor < nodo.valor:
            nodo.izquierda = self._insertar(nodo.izquierda, valor)
        #Si el valor del nodo a insertar es mayor al nodo actual, se llama recursivamente
        #el método _insertar para insertar el valor en el lado derecho del nodo actual.
        elif valor > nodo.valor:
            nodo.derecha = self._insertar(nodo.derecha, valor)
        #Se retorna el nodo actual para mantener la estructura del árbol.
        return nodo
    #Definimos el método minimo para encontrar el valor minimo en el árbol.
    def minimo(self):
        #Se inicializa la variable nodo con la raiz del árbol.
        nodo = self.raiz
        #Si el nodo es None, significa que el árbol está vacío y retorna None.
        if nodo is None:
            return None
        #Mientras el tenga un hijo izquierdo, se actualiza el nodo y toma el valor del hijo
        #hizquierdo hasta llega a lo más profundo, esto significa que encontramos el nodo 
        #más pequeño del árbol.
        while nodo.izquierda:
            nodo = nodo.izquierda
        #Retorna el valor del nodo más pequeño.
        return nodo.valor

    #Definimos el método maximo para encontrar el valor más grande en el árbol.
    def maximo(self):
        #Se inicializa la variable nodo con la raiz del árbol.
        nodo = self.raiz
        #Si el nodo es None, significa que el árbol está vacío y retorna None.
        if nodo is None:
            return None
        #Mientras el nodo tenga un hijo derecho.
        while nodo.derecha:
            #Se actualiza el nodo y toma el valor del hijo derecho hasta llegar a lo más profundo,
            #esto significa que encontramos el nodo más grande del árbol.
            nodo = nodo.derecha
        #Retorna el valor del nodo más grande.
        return nodo.valor

    #Definimos el método top_n para encontrar los n jugadores con mayor puntaucióne n el árbol.
    def top_n(self, n):
        #Inicializamos una variable llamada resultado como un arreglo vacío con el fin de almacenar
        #los valores de los n jugadores con mayor puntuación.
        resultado = []
        #Definimos una función interna reverse_inoder que recibe un nodo.
        def reverse_inorder(nodo):
            #Si el nodo es none o si el tamaño de la variable resultado tiene
            #un tamaño mayor igual a n retorna sin hacer nada.
            if nodo is None or len(resultado) >= n:
                return
            #Se llama recursivamente la función reverse_inoder que contiene
            #el hijo de la derecha del nodo actual para explorar primero los valores
            #más grandes del árbol.
            reverse_inorder(nodo.derecha)
            #Si la longitud de resultado es menor a n significa que hemos encontrado un nuevo
            #jugador con mayor puntuación.
            if len(resultado) < n:
                #Agregamos el valor encontrado a la lista resultado.
                resultado.append(nodo.valor)
            #Se llama recursivamente la función reverse_inoder que contiene el hijo izquierdo del nodo
            #actual para seguir explorando el árbol en orden descendente.
            reverse_inorder(nodo.izquierda)
        #Cuando llegamos a la raíz del árbol llamamos la función reverse_inoder para iniciar
        #el proceso de busqueda de los n jugadores con mayor puntuación.
        reverse_inorder(self.raiz)
        #Finalmente retorna la lista resultado con lo n jugadores ya encontrados.
        return resultado

#Se crea un sintancia de la clase BST llamada torneo.
torneo = BST()
#Se define una lista de puntos que representa los valores de los jugadores obtenidos en el torneo.
puntos = [3200, 4100, 1800, 5000, 2700, 3900, 4600]
#Se itera sobre los puntos de cada jugador y se llama el método público insertar de la 
#instancia torneo para insertar cada uno de los valores en su lugar correcto del árbol.
for p in puntos:
    torneo.insertar(p)

#Finalmente se llama el método minimo, máximo y topn de la instancia torneo para obtener
#los valores.
print("Mínimo:", torneo.minimo())
print("Máximo:", torneo.maximo())
print("Top 3:", torneo.top_n(3))

#Como resultado obtenemos esto en la terminal:
# Mínimo: 1800
# Máximo: 5000
# Top 3: [5000, 4600, 4100]