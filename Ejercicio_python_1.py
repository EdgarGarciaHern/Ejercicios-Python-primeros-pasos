def hola(): #funcion menu
    while True:
        print("Digite la letra 'A' para Actualizar Sistema")
        print("Digite la letra 'E' para Eliminar Catalogo")
        print("Digite la letra 'C' para Crear Productos")
        print("Digite la letra 'S' para salir del programa")
        letra=str(input())
        if letra=='S' or letra=='s':
            print("Finalizo con exito \n")
            break
            despedida()
        else:
            print("Sigue dentro del proceso del Do while \n")

def despedida(): #funcion de mensaje final
    print("El Do while a finalizado \n")

def main(): #funcion pricipal
    hola()

holaa = hola()
proceso = despedida()

#------------------------------------------

main