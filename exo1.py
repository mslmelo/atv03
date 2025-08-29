# Contagem regressiva de números ímpares

# Entrada do usuário
numero = int(input("Digite um número inteiro positivo: "))

print("\n--- Contagem Regressiva de Ímpares ---")

# Laço for regressivo
for i in range(numero, 0, -1):  # começa no número e vai até 1 (decrescendo)
    if i % 2 != 0:  # verifica se o número é ímpar
        print(i)