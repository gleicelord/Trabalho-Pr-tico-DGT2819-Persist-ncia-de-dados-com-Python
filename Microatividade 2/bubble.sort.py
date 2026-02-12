# ======================================
# Ordenação - Bubble Sort
# ======================================

def bubbleSort(array):
    # Primeiro laço: controla o número de passagens
    for i in range(len(array)):
        
        # Segundo laço: percorre os elementos adjacentes
        for j in range(0, len(array) - i - 1):
            
            # Verifica se o elemento atual é maior que o próximo
            if array[j] > array[j + 1]:
                
                # Troca os valores
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp


numeros = [30, 4, 21, 90, 22, 11, 96, 88, 73, 15, 3, 19, 27, 50, 6]

print("Array original:")
print(numeros)

# Bubble Sort
bubbleSort(numeros)

print("\nArray ordenado com Bubble Sort:")
print(numeros)
