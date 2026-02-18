numero_alvo = 32
tentativa = 1
numero_usuario = 0

while tentativa <= 3:
    numero_usuario = int(input("Tente adivinhar o número alvo (entre 0 e 50) e digite aqui seu palpite: "))

    if numero_alvo != numero_usuario:
        print("Palpite incorreto, tente novamente.")
    else:
        print("Parabéns! Seu palpite está correto!")
        break

    tentativa += 1
else:
    print("Máximo de 3 tentativas atingido, mas não se preocupe, você sempre poderá voltar para tentar novamente.")