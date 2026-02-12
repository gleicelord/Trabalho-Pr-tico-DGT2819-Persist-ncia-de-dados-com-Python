# ======================================
# Escrita de Arquivo Externo em Python
# ======================================

# Abrindo (ou criando) o arquivo texto.txt no modo escrita
arquivo = open("texto.txt", "w")

# Criando uma lista vazia
texto = list()

# Adicionando frases à lista
texto.append("Persistência de dados com Python.\n")
texto.append("Aprendendo a escrever em arquivos externos.\n")
texto.append("Manipulação de arquivos.\n")
texto.append("Microatividade 5.\n")
texto.append("É Carnaval!!!")

# conteúdo da lista no arquivo
arquivo.writelines(texto)

# Fechando 
arquivo.close()

print("Arquivo texto.txt criado com sucesso!")
