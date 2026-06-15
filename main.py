import csv
import heapq
from collections import deque


class Grafo:

    def __init__(self):
        self.grafo = {}

    def adicionar_aresta(self, origem, destino, peso):

        self.grafo.setdefault(origem, []).append(
            (destino, peso)
        )

        self.grafo.setdefault(destino, []).append(
            (origem, peso)
        )

    def carregar_csv(self, arquivo):

        with open(arquivo, encoding="utf-8") as f:

            leitor = csv.DictReader(f)

            for linha in leitor:

                self.adicionar_aresta(
                    linha["origem"],
                    linha["destino"],
                    int(linha["distancia"])
                )

    def bfs(self, inicio):

        visitados = set()

        fila = deque([inicio])

        while fila:

            atual = fila.popleft()

            if atual not in visitados:

                visitados.add(atual)

                for vizinho, peso in self.grafo[atual]:

                    if vizinho not in visitados:

                        fila.append(vizinho)

        return visitados

    def dijkstra(self, origem):

        distancias = {
            cidade: float("inf")
            for cidade in self.grafo
        }

        distancias[origem] = 0

        fila = [(0, origem)]

        while fila:

            distancia_atual, atual = heapq.heappop(fila)

            for vizinho, peso in self.grafo[atual]:

                nova_distancia = distancia_atual + peso

                if nova_distancia < distancias[vizinho]:

                    distancias[vizinho] = nova_distancia

                    heapq.heappush(
                        fila,
                        (nova_distancia, vizinho)
                    )

        return distancias


g = Grafo()

g.carregar_csv("dados.csv")

print("=== GRAFO ===")
print(g.grafo)

print("\n=== BFS ===")
print(g.bfs("Jundiai"))

print("\n=== DIJKSTRA ===")
print(g.dijkstra("Jundiai"))