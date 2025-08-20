import numpy as np
import matplotlib.pyplot as plt 

# Gerar dadaos de uma distribuição normal
dados = np.random.normal(loc=0, scale=1, size=1000) #media=0, desvio padrão=1

#Plotar histograma 
plt.hist(dados, bins=6, color="green", edgecolor="pink", alpha=0.7)
plt.title("Histograma - Distribuição Normal")
plt.xlabel("Valores")
plt.ylabel("Frequência ")
plt.show()