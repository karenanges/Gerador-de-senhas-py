import random 

print('Bem-vindo ao Gerador de senhas')

chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz123456789#$%@&*!.,'


number = input('Número de senhas a gerar')
number = int(number)
length = input('Introduza o comprimento da sua senha')
length = int(length)

print('Senha gerada com sucesso')
for pwd in range(number):
    senhas = '' 
    for c in range(length):
        senhas += random.choice(chars)
print(senhas)

  



