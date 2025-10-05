import random
from geopy.distance import geodesic

def calcular_rota_aco(pontos, num_formigas=20, num_iteracoes=50, alfa=1, beta=2, evaporacao=0.5):
    n = len(pontos)
    distancias = [[0.0 for _ in range(n)] for _ in range(n)]
    feromonios = [[1.0 for _ in range(n)] for _ in range(n)]

    # Calcula matriz de distâncias geográficas
    for i in range(n):
        for j in range(n):
            if i != j:
                distancias[i][j] = geodesic(pontos[i]["coordenadas"], pontos[j]["coordenadas"]).km

    melhor_rota = None
    menor_distancia = float("inf")

    for _ in range(num_iteracoes):
        rotas = []
        for _ in range(num_formigas):
            visitados = [0]
            nao_visitados = list(range(1, n))

            while nao_visitados:
                atual = visitados[-1]
                probabilidades = []
                for j in nao_visitados:
                    tau = feromonios[atual][j] ** alfa
                    eta = (1.0 / distancias[atual][j]) ** beta if distancias[atual][j] > 0 else 0
                    probabilidades.append(tau * eta)

                soma = sum(probabilidades)
                if soma == 0:
                    proximo = random.choice(nao_visitados)
                else:
                    probabilidades = [p / soma for p in probabilidades]
                    proximo = random.choices(nao_visitados, weights=probabilidades, k=1)[0]

                visitados.append(proximo)
                nao_visitados.remove(proximo)

            rotas.append(visitados)

        # Atualiza feromônios
        for i in range(n):
            for j in range(n):
                feromonios[i][j] *= (1 - evaporacao)

        for rota in rotas:
            distancia_total = sum(distancias[rota[i]][rota[i + 1]] for i in range(n - 1))
            for i in range(n - 1):
                a, b = rota[i], rota[i + 1]
                feromonios[a][b] += 1.0 / distancia_total
                feromonios[b][a] += 1.0 / distancia_total

            if distancia_total < menor_distancia:
                menor_distancia = distancia_total
                melhor_rota = rota

    return [pontos[i] for i in melhor_rota]
