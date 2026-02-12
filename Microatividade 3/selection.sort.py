# =========================================
# Ordenação - Selection Sort
# =========================================

# Array com 15 números inteiros não ordenados
array = [75, 9, 12, 22, 11, 60, 41, 7, 77, 18, 46, 29, 6, 8, 4]

print("Array original:")
print(array)

# Primeiro laço: percorre todo o array
for i in range(len(array)):
    
    # Variável que armazena a posição do menor elemento
    indice_menor = i
    
    # Segundo laço: procura o menor valor no restante do array
    for j in range(i + 1, len(array)):
        
        # Verifica se encontrou um valor menor
        if array[indice_menor] > array[j]:
            indice_menor = j
    
    # Troca os valores
    temp = array[i]
    array[i] = array[indice_menor]
    array[indice_menor] = temp

print("\nArray ordenado com Selection Sort:")
print(array)
