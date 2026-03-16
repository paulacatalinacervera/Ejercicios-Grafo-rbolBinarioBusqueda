#Establecemos la variable que contiene las paginas que el usuario ha recorrido
#Es un arreglo/listado y lo llamamos historial 
historial = [ "google.com", "uniminuto.edu", "Error 404", "Campus Virtual", "github.com", "stackoverflow.com" ]
print (historial)
#definimos la función retroceder
def retroceder(historial, pasos):
    #establecemos 2 de los casos base según el ejercicio
    #caso base 1-> cuando no hay más pasos 
    #caso base 2-> cuando el historial está vacio
    if pasos == 0 or len(historial) == 0 :
        return historial
    #Inicializamos la variable que nos va a permitir recorrer de adelante para atrás el historial
    pagina = historial[-1]
    #Hacemos el tercer caso base que cuando encuentre el error detenga el ejercicio
    if pagina == "Error 404":
        print("Retroceso detenido debido a que se encontré error 404")
        return historial
    #pop() elimina el último elemento de la lista y devuelve ese mismo valor
    eliminar = historial.pop()
    #imprime la página que se eliminó
    print(f"Retrocediendo desde la página: {eliminar}")
    #llamamos la función a sí misma pero con una página menos y se va retrocediendo de a 1 
    #de acuerdo con cada salto o paso que se da
    return retroceder(historial, pasos - 1)
#A manera de ejemplo creamos la variable ejemplo y llamamos la función y fijamos los pasos los pasos
#que debe dar en el historial, en este caso 4 que es donde se encuentra el error para ver el funcionamiento
ejemplo = retroceder(historial, 4)
#se implime el ejemplo en la terminal
print (ejemplo)



    