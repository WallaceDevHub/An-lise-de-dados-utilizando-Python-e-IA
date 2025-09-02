import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Dados de entrada: número de pessoas por hora em UM DIA
dados_por_hora = [1, 3, 3, 4, 5, 2, 6]  # exemplo

# Simular uma semana (7 dias) com pequenas variações
np.random.seed(42)  # Para resultados reproduzíveis
semana = []
for dia in range(7):
    variacao = np.random.randint(-1, 2, size=len(dados_por_hora))  # variação -1, 0 ou +1
    dia_dados = np.clip(np.array(dados_por_hora) + variacao, 0, None)  # evitar números negativos
    semana.append(dia_dados)

# Criar DataFrame
horas = [f"{i+1}ª hora" for i in range(len(dados_por_hora))]
dias = [f"Dia {i+1}" for i in range(7)]
df = pd.DataFrame(semana, columns=horas, index=dias)

print("=== Dados da Semana ===")
print(df)

# Calcular a média de público na semana
media_publico = df.values.mean()
print(f"\nMédia de público por hora na semana: {media_publico:.2f}")

# Encontrar o dia e horário de maior e menor público
max_idx = np.unravel_index(df.values.argmax(), df.shape)
min_idx = np.unravel_index(df.values.argmin(), df.shape)

print(f"\nMaior público: {df.iloc[max_idx]} pessoas no {df.index[max_idx[0]]}, {df.columns[max_idx[1]]}")
print(f"Menor público: {df.iloc[min_idx]} pessoas no {df.index[min_idx[0]]}, {df.columns[min_idx[1]]}")

# Gráfico de calor (heatmap simples)
plt.figure(figsize=(10,6))
plt.imshow(df, cmap='Blues', aspect='auto')
plt.colorbar(label="Quantidade de Pessoas")
plt.xticks(ticks=range(len(horas)), labels=horas)
plt.yticks(ticks=range(len(dias)), labels=dias)
plt.title("Entrada de Pessoas na Loja por Hora e Dia")
plt.xlabel("Horas do Dia")
plt.ylabel("Dias da Semana")

# Mostrar os valores nas células
for i in range(len(dias)):
    for j in range(len(horas)):
        plt.text(j, i, df.iloc[i, j], ha='center', va='center', color='black')

plt.tight_layout()
plt.show()
