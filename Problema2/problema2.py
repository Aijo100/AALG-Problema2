def suma_recursiva(lista, pi, pf):
    if pi > pf:
        return 0
    return lista[pi] + suma_recursiva(lista, pi + 1, pf)


# principal
n = int(input("Ingrese tamaño de la lista: "))

lista = []
for i in range(n):
    num = int(input(f"Ingrese número {i+1}: "))
    lista.append(num)

print("Lista:", lista)

pi = int(input("Ingrese posición inicial: ")) - 1
pf = int(input("Ingrese posición final: ")) - 1

resultado = suma_recursiva(lista, pi, pf)

print("Suma:", resultado)