#Ejercicio_python_5
def pedir_dato():
    print("Digite un numero del 1 al 12")
    numero=int(input())
    return numero

def proceso(numero):
    match numero:
        case 1:
            mes="Enero"
        case 2:
            mes="Febrero"
        case 3:
            mes="Marzo"
        case 4:
            mes="Abril"
        case 5:
            mes="Mayo"
        case 6:
            mes="Junio"
        case 7:
            mes="Julio"
        case 8:
            mes="Agosto"
        case 9:
            mes="Septiembre"
        case 10:
            mes="Octubre"
        case 11:
            mes="Noviembre"
        case 12:
            mes="Diciembre"
        case _:
            print("Numero invalido")
    return mes

def final(mes):
    print("El mes que corresponde a ese numero es: " + mes)

numero=pedir_dato()
mes=proceso(numero)
hola=final(mes)
#------------------------------
numero
mes
hola