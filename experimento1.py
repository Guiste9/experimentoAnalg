import random
import time
import numpy as np
import matplotlib.pyplot as plt
from tqdm import tqdm

# ---------- Algoritmos ----------
# Método ingênuo O(n²)
def verifica_soma_ingenua(vetor, x):
    for i in range(len(vetor)):
        for j in range(i + 1, len(vetor)):
            if vetor[i] + vetor[j] == x:
                return True
    return False

# Busca binária auxiliar
def busca_binaria(vetor_ordenado, valor, inicio):
    """Busca binária em vetor_ordenado a partir do índice 'inicio'"""
    esq, dir = inicio, len(vetor_ordenado) - 1
    
    while esq <= dir:
        meio = (esq + dir) // 2
        if vetor_ordenado[meio] == valor:
            return True
        elif vetor_ordenado[meio] < valor:
            esq = meio + 1
        else:
            dir = meio - 1
    
    return False

# Método eficiente O(n log n) com ordenação + busca binária (divisão e conquista)
def verifica_soma_eficiente(vetor, x):
    vetor_ordenado = sorted(vetor)  # O(n log n)
    
    for i in range(len(vetor_ordenado)):  # O(n)
        complemento = x - vetor_ordenado[i]
        # Busca binária O(log n) - Divisão e Conquista
        if busca_binaria(vetor_ordenado, complemento, i + 1):
            return True
    
    return False

# ---------- Configuração do experimento ----------

tamanhos = np.linspace(1_000, 30_000, 12, dtype=int)
num_execucoes = 3  
x = 1500.0

tempos_ingenuo = []
tempos_eficiente = []

for n in tqdm(tamanhos, desc="Executando experimentos"):
    tempos_i = []
    tempos_e = []
    
    for _ in range(num_execucoes):
        vetor = [random.uniform(0, 1000) for _ in range(n)]
        
        # --- Algoritmo Ingênuo ---
        inicio = time.perf_counter()
        r1 = verifica_soma_ingenua(vetor, x)
        fim = time.perf_counter()
        tempos_i.append(fim - inicio)
        
        # --- Algoritmo Eficiente ---
        inicio = time.perf_counter()
        r2 = verifica_soma_eficiente(vetor, x)
        fim = time.perf_counter()
        tempos_e.append(fim - inicio)
        
        assert r1 == r2, f"Resultados diferentes para n={n}"
    
    tempos_ingenuo.append(np.mean(tempos_i))
    tempos_eficiente.append(np.mean(tempos_e))

# ---------- Gráfico com dois eixos Y ----------
fig, ax1 = plt.subplots(figsize=(12, 7))

# Eixo principal (esquerda) - Algoritmo Ingênuo
color_ingenuo = 'tab:blue'
ax1.set_xlabel('Tamanho da entrada (n) — Número de produtos', fontsize=11)
ax1.set_ylabel('Tempo Ingênuo O(n²) (s)', color=color_ingenuo, fontsize=11)
ax1.plot(tamanhos, tempos_ingenuo, '-o', color=color_ingenuo, label='Verificação Ingênua O(n²)', linewidth=2)
ax1.tick_params(axis='y', labelcolor=color_ingenuo)
ax1.grid(True, alpha=0.3)

# Eixo secundário (direita) - Algoritmo Eficiente
ax2 = ax1.twinx()
color_eficiente = 'tab:orange'
ax2.set_ylabel('Tempo Ordenação O(n log n) (s)', color=color_eficiente, fontsize=11)
ax2.plot(tamanhos, tempos_eficiente, '-s', color=color_eficiente, label='Ordenação + Busca Binária O(n log n)', linewidth=2)
ax2.tick_params(axis='y', labelcolor=color_eficiente)

# Título e legendas
plt.title('Comparação Experimental — Soma de Preços (Cupom)', fontsize=13, fontweight='bold')
fig.legend(loc='upper left', bbox_to_anchor=(0.12, 0.88), fontsize=10)

plt.tight_layout()
plt.savefig("comparacao_algoritmos_cupom.png", dpi=300)
plt.show()

# ---------- Estatísticas finais ----------
print("\n" + "="*60)
print("RESULTADOS FINAIS")
print("="*60)
print(f"\nPara n = {tamanhos[-1]:,}:")
print(f"  • Tempo Ingênuo:    {tempos_ingenuo[-1]:.4f}s")
print(f"  • Tempo Ordenação:  {tempos_eficiente[-1]:.6f}s")
print(f"  • Speedup:          {tempos_ingenuo[-1]/tempos_eficiente[-1]:.1f}x mais rápido")
print(f"\nO algoritmo eficiente é {tempos_ingenuo[-1]/tempos_eficiente[-1]:.0f}x mais rápido!")
print("="*60)