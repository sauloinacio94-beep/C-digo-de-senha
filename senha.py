# Exercício para fins de treino d elógica com python.
# Defina a senha a ser usada na variável senha_correta:
senha_correta= '4321'
tentativa = 3

while tentativa > 0:
    chute = input(f'Digite a senha ({tentativa} restantes): ')
    if chute == senha_correta:
        print('Acesso liberado')
        break
    else:
        tentativa -= 1
        print(f'Senha incorreta.')

if tentativa == 0:
    print('Usuário bloqueado.')