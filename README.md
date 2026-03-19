
# Exercícios de Disponibilidade de Serviço — Computação Distribuída

Este projeto contém implementações em Python relacionadas ao estudo de **disponibilidade de serviços em sistemas distribuídos**.  
Os códigos analisam como a disponibilidade de um sistema depende da disponibilidade individual dos servidores e da quantidade mínima de servidores necessários para manter o serviço ativo.

Além das implementações, o projeto também conta com um **relatório completo**, no qual são descritos os procedimentos adotados, os resultados obtidos e uma análise detalhada do comportamento do sistema para diferentes configurações de parâmetros.

O projeto está dividido em **três partes principais**.

---

# 1. Cálculo Analítico da Disponibilidade

Arquivo: disponibilidade_servidores.py

Este script calcula a **disponibilidade do serviço de forma analítica**, considerando:

- `n`: número total de servidores
- `k`: número mínimo de servidores ativos para o sistema continuar funcionando
- `p`: probabilidade de um servidor estar disponível

O código executa testes variando:

- diferentes valores de `n` (5, 10 e 20 servidores)
- diferentes valores de `p`
- três cenários de operação:
  - `k = 1`
  - `k = n/2`
  - `k = n`

Os resultados são organizados em uma **tabela** e também são gerados **gráficos 2D** que mostram como a disponibilidade do serviço muda conforme a disponibilidade individual dos servidores.

---

# 2. Simulação Estocástica

Arquivo: simulador_estocastico.py

Este script implementa uma **simulação probabilística** para estimar a disponibilidade do serviço.

Em cada execução da simulação:

1. Cada servidor é considerado ativo ou inativo com base em um sorteio aleatório.
2. O programa conta quantos servidores ficaram ativos.
3. O serviço é considerado disponível se o número de servidores ativos for maior ou igual a `k`.

O processo é repetido muitas vezes para estimar a disponibilidade real do sistema.

O objetivo da simulação é:

- validar os resultados obtidos pelo cálculo analítico
- observar o comportamento probabilístico do sistema
- comparar resultados teóricos e experimentais

---

# 3. Cálculo do Número Mínimo de Servidores

Arquivo sugerido: calculo_n_minimo

Este script calcula **quantos servidores são necessários** para atingir determinados níveis de disponibilidade do serviço.

Neste caso específico, considera-se que:

- cada servidor tem disponibilidade de 50%
- o sistema funciona se **pelo menos um servidor estiver ativo**

O código calcula automaticamente o **número mínimo de servidores necessários** para atingir metas de disponibilidade como:

- 90%
- 99%
- 99.99%
- 99.999%

Os resultados são exibidos em forma de **tabela no terminal**.

---

# 4. Relatório

O projeto inclui um relatório acadêmico que apresenta:

- a dedução da fórmula de disponibilidade
- a implementação computacional do modelo
- os resultados obtidos para diferentes cenários
- a comparação entre abordagem analítica e simulação
- a análise dos gráficos e comportamento do sistema
- a discussão sobre o impacto dos parâmetros `n`, `k` e `p`

---

# Requisitos

O projeto foi desenvolvido em **Python 3** e utiliza algumas bibliotecas comuns para manipulação de dados e geração de gráficos.

Bibliotecas utilizadas:

- pandas
- numpy
- matplotlib

---

# Instalação das dependências

Execute o comando abaixo para instalar as bibliotecas necessárias:

```bash
pip install pandas numpy matplotlib