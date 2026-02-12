# Criação de um array com 15 números inteiros aleatórios não ordenados
numeros = [4, 2, 90, 3, 36, 18, 23, 75, 1, 100, 20, 18, 29, 25, 5]

print("Array original:")
print(numeros)

# Ordem crescente
numeros.sort() # Organiza automaticamente do menor para o maior
print("\nArray ordenado de forma crescente:")
print(numeros)

# Ordem decrescente
numeros.sort(key=None, reverse=True)
print("\nArray ordenado de forma decrescente:")
print(numeros)

# Array de strings
dados = ["nome", "dataNascimento", "cpf", "rg"]

print("\nArray original de strings:")
print(dados)

# Ordem alfabética crescente
dados.sort()
print("\nArray de strings ordenado de forma crescente:")
print(dados)

# Ordem alfabética decrescente
dados.sort(key=None, reverse=True)
print("\nArray de strings ordenado de forma decrescente:")
print(dados)
