import math
import pandas as pd

# Disponibilidade individual do servidor
p = 0.5

# Disponibilidades alvo
targets = [0.90, 0.99, 0.9999, 0.99999]

resultados = []

for A in targets:
    # Fórmula invertida para encontrar N mínimo tal que:
    # 1 - (1 - p)^N >= A
    N = math.ceil(math.log(1 - A) / math.log(1 - p))

    resultados.append({
        "Disponibilidade alvo": A,
        "Servidores necessários (N)": N
    })

df = pd.DataFrame(resultados)

print(df)