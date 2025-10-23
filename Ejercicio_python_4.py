#Ejercicio_python_4
def cantidad_datos():
    print("Digite la cantidad de numero que desea sumar")
    cantidad=int(input())
    return cantidad

def proceso(cantidad):
    suma=0
    for i in range(cantidad):
        print("Digite el numero que va sumar")
        numero=int(input())
        suma=suma+numero
    
    return suma

def final(suma):
    print("La suma total es: " + str(suma))


#---------------------------------------
cantidad=cantidad_datos()
suma=proceso(cantidad)
final(suma)