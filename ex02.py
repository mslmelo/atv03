

# Número secreto definido no código
numero_secreto = 42  

print("🎯 Bem-vindo ao jogo da adivinhação!")
print("Tente adivinhar o número secreto!\n")

palpite = -1  # valor inicial diferente do número secreto

# Enquanto o usuário não acertar, o laço continua
while palpite != numero_secreto:
    palpite = int(input("Digite seu palpite: "))

    if palpite < numero_secreto:
        print("Muito baixo! Tente novamente.\n")
    elif palpite > numero_secreto:
        print("Muito alto! Tente novamente.\n")
    else:
        print("🎉 Parabéns! Você acertou o número secreto! 🎉")