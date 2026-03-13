import math
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def disponibilidade(n, k, p):
    soma = 0
    for i in range(k, n + 1):
        soma += math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i))
    return soma

valores_n = [5, 10, 20]
p_values = np.linspace(0.8, 0.999, 20)

resultados = []

for n in valores_n:
    k_meio = math.ceil(n / 2)  # trata corretamente o caso n ímpar
    k_values = [1, k_meio, n]

    for k in k_values:
        for p in p_values:
            resultados.append({
                "n": n,
                "k": k,
                "p": round(p, 4),
                "Disponibilidade": disponibilidade(n, k, p)
            })

df = pd.DataFrame(resultados)
df.to_csv("disponibilidade_servico.csv", index=False)

print(df.head())

for n in valores_n:
    subset = df[df["n"] == n]
    plt.figure(figsize=(8, 5))

    k_meio = math.ceil(n / 2)
    for k in [1, k_meio, n]:
        dados_k = subset[subset["k"] == k]
        plt.plot(dados_k["p"], dados_k["Disponibilidade"], label=f"k={k}")

    plt.title(f"Disponibilidade do Serviço (n={n})")
    plt.xlabel("Disponibilidade individual do servidor (p)")
    plt.ylabel("Disponibilidade do serviço")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(f"grafico_disponibilidade_n{n}.png")
    plt.show()