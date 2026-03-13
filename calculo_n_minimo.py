import math
import pandas as pd

# disponibilidade individual do servidor
p = 0.5

# disponibilidades alvo
targets = [0.90, 0.99, 0.9999, 0.99999]

resultados = []

for A in targets:
    N = math.ceil(math.log(1 - A) / math.log(1 - p))

    resultados.append({
        "Disponibilidade alvo": A,
        "Servidores necessários (N)": N
    })

df = pd.DataFrame(resultados)

print(df)