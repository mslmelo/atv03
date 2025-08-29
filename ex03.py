# Lista de notas
notas = [8.5, 9.0, 6.5, 10.0, 7.5]

# Variável para acumular a soma
soma = 0

# Laço for para somar as notas
for nota in notas:
    soma += nota

# Calculando a média
media = soma / len(notas)

# Exibindo resultados no terminal
print("Soma total das notas:", soma)
print("Média da turma:", round(media, 2))