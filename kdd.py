# ==========================================
# KDD - Manipulação e Ordenação de Palavras
# ==========================================

import time

# -----------------------------
# Função Bubble Sort
# -----------------------------
def bubble_sort(array):
    arr = array.copy()
    for i in range(len(arr)):
        for j in range(0, len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp
    return arr


# -----------------------------
# Função Selection Sort
# -----------------------------
def selection_sort(array):
    arr = array.copy()
    for i in range(len(arr)):
        indice_menor = i
        for j in range(i + 1, len(arr)):
            if arr[indice_menor] > arr[j]:
                indice_menor = j
        temp = arr[i]
        arr[i] = arr[indice_menor]
        arr[indice_menor] = temp
    return arr


# -----------------------------
# Leitura do arquivo
# -----------------------------
palavras = list()

with open("loremipsum.txt.txt", "r") as arquivo:
    for linha in arquivo:
        palavras_linha = linha.split()
        for palavra in palavras_linha:
            palavras.append(palavra)

print(f"\nTotal de palavras lidas: {len(palavras)}")


# ==========================================
# Comparação de Performance
# ==========================================

# Bubble Sort
inicio = time.time()
resultado_bubble = bubble_sort(palavras)
fim = time.time()
tempo_bubble = fim - inicio

print("\nResultado Bubble Sort:")
print(resultado_bubble)
print(f"Tempo Bubble Sort: {tempo_bubble:.6f} segundos")


# Selection Sort
inicio = time.time()
resultado_selection = selection_sort(palavras)
fim = time.time()
tempo_selection = fim - inicio

print("\nResultado Selection Sort:")
print(resultado_selection)
print(f"Tempo Selection Sort: {tempo_selection:.6f} segundos")


# Sort nativo do Python
inicio = time.time()
resultado_sort = sorted(palavras)
fim = time.time()
tempo_sort = fim - inicio

print("\nResultado Sort nativo:")
print(resultado_sort)
print(f"Tempo Sort nativo: {tempo_sort:.6f} segundos")


# ==========================================
# Escolhendo o melhor método (geralmente o nativo)
# ==========================================

melhor_resultado = resultado_sort

# Criando novo arquivo com palavras ordenadas
with open("palavras_ordenadas.txt", "w") as novo_arquivo:
    for palavra in melhor_resultado:
        novo_arquivo.write(palavra + "\n")

print("\nArquivo 'palavras_ordenadas.txt' criado com sucesso!")
