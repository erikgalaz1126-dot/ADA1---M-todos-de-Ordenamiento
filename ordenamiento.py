import random

# ============================================================
#   BURBUJA FULL STEPS
# ============================================================

def bubble_sort_full_steps(lista):
    arr = lista.copy()
    n = len(arr)
    steps = []

    steps.append(f"Inicio: {arr}")

    for i in range(n):
        for j in range(0, n - i - 1):

            steps.append(f"Comparando arr[{j}]={arr[j]} con arr[{j+1}]={arr[j+1]}")

            if arr[j] > arr[j + 1]:
                steps.append(f"Intercambio: {arr[j]} ↔ {arr[j+1]}")
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                steps.append(f"Estado: {arr}")
            else:
                steps.append("No hay intercambio")

        steps.append(f"Después del pase {i+1}: {arr}")

    steps.append(f"Final: {arr}")
    return arr, steps


# ============================================================
#   INSERCIÓN FULL STEPS
# ============================================================

def insertion_sort_full_steps(lista):
    arr = lista.copy()
    steps = []

    steps.append(f"Inicio: {arr}")

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        steps.append(f"\n--- Insertando arr[{i}] = {key} ---")
        steps.append(f"Sublista ordenada actual: {arr[:i]}")

        while j >= 0:
            steps.append(f"Comparando key={key} con arr[{j}]={arr[j]}")

            if arr[j] > key:
                steps.append(f"Desplazar arr[{j}]={arr[j]} a arr[{j+1}]")
                arr[j + 1] = arr[j]
                steps.append(f"Estado: {arr}")
                j -= 1
            else:
                steps.append("No se necesita más desplazamiento")
                break

        arr[j + 1] = key
        steps.append(f"Insertar key={key} en posición {j+1}")
        steps.append(f"Estado después de insertar: {arr}")

    steps.append(f"\nFinal: {arr}")
    return arr, steps


# ============================================================
#   SELECCIÓN FULL STEPS
# ============================================================

def selection_sort_full_steps(lista):
    arr = lista.copy()
    n = len(arr)
    steps = []

    steps.append(f"Inicio: {arr}\n")

    for i in range(n):
        min_idx = i
        steps.append(f"--- Pase {i+1} ---")
        steps.append(f"Buscar mínimo en arr[{i}..{n-1}] -> {arr[i:]}\n")

        for j in range(i + 1, n):
            steps.append(
                f"Comparando arr[{j}]={arr[j]} con arr[{min_idx}] (actual mínimo)={arr[min_idx]}"
            )

            if arr[j] < arr[min_idx]:
                min_idx = j
                steps.append(f" -> Nuevo mínimo encontrado: arr[{min_idx}]={arr[min_idx]}")
            else:
                steps.append(" -> No cambia el mínimo")

        if min_idx != i:
            steps.append(
                f"\nIntercambiar arr[{i}]={arr[i]} con arr[{min_idx}]={arr[min_idx]}"
            )
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            steps.append(f"Estado después del intercambio: {arr}\n")
        else:
            steps.append(f"\nNo se necesita intercambio para la posición {i}\n")

    steps.append(f"Final: {arr}")
    return arr, steps


# ============================================================
# GENERAR LISTA DE 1000 NÚMEROS Y CORRER LOS 3 MÉTODOS
# ============================================================

lista_aleatoria = [random.randint(1, 10000) for _ in range(1000)]

print("Lista inicial (primeros 20):")
print(lista_aleatoria[:20])


# ---------------- BURBUJA ----------------
resultado_b, pasos_b = bubble_sort_full_steps(lista_aleatoria)
with open("pasos_burbuja_1000.txt", "w") as f:
    for linea in pasos_b:
        f.write(linea + "\n")
print("Archivo pasos_burbuja_1000.txt generado.")


# ---------------- INSERCIÓN ----------------
resultado_i, pasos_i = insertion_sort_full_steps(lista_aleatoria)
with open("pasos_insercion_1000.txt", "w") as f:
    for linea in pasos_i:
        f.write(linea + "\n")
print("Archivo pasos_insercion_1000.txt generado.")


# ---------------- SELECCIÓN ----------------
resultado_s, pasos_s = selection_sort_full_steps(lista_aleatoria)
with open("pasos_seleccion_1000.txt", "w") as f:
    for linea in pasos_s:
        f.write(linea + "\n")
print("Archivo pasos_seleccion_1000.txt generado.")


# Mostrar resultados finales
print("\nPrimeros 20 números ordenados por cada método:\n")
print("Burbuja:   ", resultado_b[:20])
print("Inserción: ", resultado_i[:20])
print("Selección: ", resultado_s[:20])
