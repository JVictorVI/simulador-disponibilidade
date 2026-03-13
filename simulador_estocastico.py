import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.special import comb

# ----------------------------
# Exercício 1.2 (cont.)
# ----------------------------

def calculate_availability(n, k, p):
    availability = 0
    for i in range(k, n + 1):
        availability += comb(n, i) * (p ** i) * ((1 - p) ** (n - i))
    return availability

def run_simulation(n, k, p, num_rounds=10000):
    servers_up = np.random.rand(num_rounds, n) <= p
    count_up = np.sum(servers_up, axis=1)
    service_up = count_up >= k
    return np.mean(service_up)


n_values = [5, 10, 20]     # Variação de n
p_values = np.linspace(0, 1, 11)
num_rounds = 10000

for n in n_values:

    k_values = [1, n//2, n]
    results = []

    for p in p_values:
        row = {'p': round(p, 2)}

        for k in k_values:
            row[f'k={k} (Analítico)'] = round(calculate_availability(n, k, p), 4)
            row[f'k={k} (Simulado)'] = round(run_simulation(n, k, p, num_rounds), 4)

        results.append(row)

    df = pd.DataFrame(results)

    # ----------------------------
    # 4. Gráfico para cada n
    # ----------------------------

    plt.figure(figsize=(10,6))

    for k in k_values:
        plt.plot(df['p'], df[f'k={k} (Analítico)'], linestyle='-',
                 label=f'Teoria (k={k})')
        plt.scatter(df['p'], df[f'k={k} (Simulado)'],
                    marker='x',
                    label=f'Simulação (k={k})')

    plt.title(f'Disponibilidade do Serviço (n={n})')
    plt.xlabel('Probabilidade individual (p)')
    plt.ylabel('Disponibilidade do Serviço')
    plt.legend()
    plt.grid(True)
    plt.savefig(f'simulador_estocastico_n_{n}.png')
    plt.close()

    df.to_csv(f'tabela_n_{n}.csv', index=False)

print("Execução finalizada para todos os valores de n.")