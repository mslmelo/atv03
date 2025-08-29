# Atividade 4 - Cadastro e Análise de Idades

idades = []  # lista para armazenar as idades

print("Digite as idades das pessoas. Para encerrar, digite -1.\n")

while True:
    idade = int(input("Digite a idade: "))
    if idade == -1:  # condição de parada
        break
    idades.append(idade)  # adiciona cada idade à lista

# Analisando as idades
maiores_idade = 0
for idade in idades:
    if idade >= 18:
        maiores_idade += 1

print("\n📋 Relatório Final:")
print("Idades cadastradas:", idades)
print("Total de pessoas:", len(idades))
print("Maiores de idade:", maiores_idade)
print("Menores de idade:", len(idades) - maiores_idade)