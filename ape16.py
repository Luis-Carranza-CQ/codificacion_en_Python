def completar_matrices(matriz1, matriz2):
    print("\n === Ingrese la primera matriz === ")
    for i in range(2):
        fila = []
        for j in range(3):
            val = int(input(f"Ingrese el valor de la posicion [{i}][{j}]: "))
            fila.append(val)
        matriz1.append(fila)

    print("\n === Ingrese la segunda matriz === ")
    for i in range(2):
        fila = []
        for j in range(3):
            val = int(input(f"Ingrese el valor de la posicion [{i}][{j}]: "))
            fila.append(val)
        matriz2.append(fila)


def sumar_matrices(matriz1, matriz2):
    resultado = []
    for i in range(2):
        fila = []
        for j in range(3):
            fila.append(matriz1[i][j] + matriz2[i][j])
        resultado.append(fila)
    return resultado


def resta_matrices(matriz1, matriz2):
    resultado = []
    for i in range(2):
        fila = []
        for j in range(3):
            fila.append(matriz1[i][j] - matriz2[i][j])
        resultado.append(fila)
    return resultado


def multiplicacion_matrices(matriz1, matriz2):
    resultado = []
    for i in range(2):
        fila = []
        for j in range(3):
            fila.append(matriz1[i][j] * matriz2[i][j])
        resultado.append(fila)
    return resultado


def mostrar_resultado(matriz):
    for i in range(2):
        for j in range(3):
            print(f"[{matriz[i][j]}]\t", end="")
        print()


def main():
    matriz1 = []
    matriz2 = []

    completar_matrices(matriz1, matriz2)

    print("\n Suma de Matriz ")
    resultado_suma = sumar_matrices(matriz1, matriz2)
    mostrar_resultado(resultado_suma)

    print("\n Resta de Matriz ")
    resultado_resta = resta_matrices(matriz1, matriz2)
    mostrar_resultado(resultado_resta)

    print("\n Multiplicacion de Matriz ")
    resultado_mult = multiplicacion_matrices(matriz1, matriz2)
    mostrar_resultado(resultado_mult)


if __name__ == "__main__":
    main()