#calcular imc (Índice de massa corporal.)
# formula do IMC peso(altura*altura) ao quadrado

peso = int(60)
altura = float(1.75)
i_massa_c = peso/(altura*altura)
nome= 'Thiago'

linha = f'{nome} tem {altura} de altura e pesa {peso} kilos, seu IMC: {i_massa_c:.2f} '
print(linha)
