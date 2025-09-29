import heapq
import time
import random

inicio = round(random.uniform(0, 20), 2)
objetivo = round(random.uniform(0, 20), 2)
paso = 0.1

def heuristica(pos):
    return abs(pos - objetivo)

def busqueda_heuristica(inicio, objetivo, paso):
    frontera = [(heuristica(inicio), inicio, [inicio])]
    visitados = set()
    while frontera:
        costo, actual, camino = heapq.heappop(frontera)
        if abs(actual - objetivo) < 1e-2:
            return camino
        if actual in visitados:
            continue
        visitados.add(actual)
        for movimiento in [-paso, paso]:
            nuevo = round(actual + movimiento, 2)
            if 0 <= nuevo <= 20 and nuevo not in visitados:
                nuevo_camino = camino + [nuevo]
                costo_total = len(nuevo_camino) + heuristica(nuevo)
                heapq.heappush(frontera, (costo_total, nuevo, nuevo_camino))
    return None

inicio_tiempo = time.perf_counter_ns()
camino = busqueda_heuristica(inicio, objetivo, paso)
tiempo_ejecucion = time.perf_counter_ns() - inicio_tiempo

print("\n>>> Resultados búsqueda heurística (A*)")
print(f"Posición inicial: {inicio}")
print(f"Posición objetivo: {objetivo}")
if camino:
    print(f"Camino encontrado ({len(camino)-1} pasos):")
    print(" -> ".join(str(p) for p in camino))
else:
    print("No se encontró un camino.")
print("\nInformación de rendimiento:")
print(f"- Tiempo de ejecución: {tiempo_ejecucion} nanosegundos")
