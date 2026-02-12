# ======================================
# Leitura de Arquivo Externo em Python
# ======================================

# Abrindo o arquivo com open()
arquivo = open("Microatividade 4/loremipsum.txt.txt", "r")

# Lendo todo o conteúdo do arquivo
conteudo = arquivo.read()

print("Conteúdo completo do arquivo:\n")
print(conteudo)

# Voltando o cursor para o início do arquivo
arquivo.seek(0)

# Imprimindo apenas a primeira linha
primeira_linha = arquivo.readline()
print("\nPrimeira linha do arquivo:\n")
print(primeira_linha)

# Voltando o cursor novamente
arquivo.seek(0)

# Imprimindo os 3 primeiros caracteres
tres_caracteres = arquivo.read(3)
print("\nPrimeiros 3 caracteres do arquivo:\n")
print(tres_caracteres)

# Fechando o arquivo
arquivo.close()


# ======================================
# Utilizando a instrução WITH
# ======================================

print("\nLeitura utilizando WITH:\n")

with open("Microatividade 4/loremipsum.txt.txt", "r") as arquivo2:
    conteudo_with = arquivo2.read()
    print(conteudo_with)
