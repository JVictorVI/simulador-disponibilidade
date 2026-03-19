import math
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def disponibilidade(n, k, p):
    soma = 0
    # Soma das probabilidades de ter pelo menos k servidores ativos
    for i in range(k, n + 1):
        # Combinação: número de formas de escolher i servidores ativos
        soma += math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i))
    return soma

valores_n = [5, 10, 20]
p_values = np.arange(0, 1.01, 0.2)  # Varia p de 0 até 1 em passos de 0.2

resultados = []

for n in valores_n:
    k_meio = math.ceil(n / 2)  # Maioria simples
    k_values = [1, k_meio, n]  # Cenários: mínimo, maioria e total

    for k in k_values:
        for p in p_values:
            # Calcula a disponibilidade para cada combinação de parâmetros
            resultados.append({
                "n": n,
                "k": k,
                "p": round(p, 4),
                "Disponibilidade": disponibilidade(n, k, p)
            })

df = pd.DataFrame(resultados)
df.to_csv("disponibilidade_servico.csv", index=False)  # Exporta resultados

print(df)

for n in valores_n:
    subset = df[df["n"] == n]
    plt.figure(figsize=(8, 5))

    k_meio = math.ceil(n / 2)
    # Geração dos gráficos para cada valor de n
    for k in [1, k_meio, n]:
        dados_k = subset[subset["k"] == k]
        # Cada curva representa um valor diferente de k
        plt.plot(dados_k["p"], dados_k["Disponibilidade"], label=f"k={k}")

    plt.title(f"Disponibilidade do Serviço (n={n})")
    plt.xlabel("Disponibilidade individual do servidor (p)")
    plt.ylabel("Disponibilidade do serviço")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(f"grafico_disponibilidade_n{n}.png")
    plt.show()