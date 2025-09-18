#comparar o numero1 com o numero2
#ver qual o maior numero
#colocar o maior numero na frente do menor

numero1 = input("Digite o numero1: ")
numero2 = input("Digite o numero2: ")

if numero1 > numero2:  
    print(numero1, 'maior que', numero2)
elif numero1 < numero2:
    print (numero2, 'maior que', numero1)
elif numero1 == numero2:
    print('Sao iguais:')
